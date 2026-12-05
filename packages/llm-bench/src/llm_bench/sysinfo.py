"""Describe the machine and the servers so results are reproducible and comparable.

Deliberately excludes hostname, username and paths: result files are committed publicly.
"""

from __future__ import annotations

import asyncio
import contextlib
import ctypes
import os
import platform
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from types import TracebackType
from typing import Any, Self

import httpx
from pydantic import BaseModel

from llm_bench.config import Engine


@dataclass(frozen=True)
class GpuTelemetry:
    """Aggregate GPU metrics sampled from ``nvidia-smi`` across one benchmark level."""

    vram_peak_mib: int | None = None
    power_mean_w: float | None = None
    power_peak_w: float | None = None
    util_mean_pct: float | None = None


def system_info() -> dict[str, Any]:
    info: dict[str, Any] = {
        "os": platform.platform(terse=True),
        "machine": platform.machine(),
        "cpu": _cpu_name(),
        "memory_gb": _memory_gb(),
        "python": platform.python_version(),
    }
    if gpus := _gpus():
        info["gpus"] = gpus
        info["gpu"] = ", ".join(f"{g['name']} ({g['vram_gb']} GB)" for g in gpus)
    return info


def _cpu_name() -> str:
    if sys.platform == "darwin":
        try:
            out = subprocess.run(
                ["sysctl", "-n", "machdep.cpu.brand_string"],
                capture_output=True,
                text=True,
                check=True,
                timeout=5,
            )
            return out.stdout.strip()
        except (OSError, subprocess.SubprocessError):
            pass
    if sys.platform == "win32":
        import winreg

        try:
            with winreg.OpenKey(
                winreg.HKEY_LOCAL_MACHINE,
                r"HARDWARE\DESCRIPTION\System\CentralProcessor\0",
            ) as key:
                value, _ = winreg.QueryValueEx(key, "ProcessorNameString")
                if isinstance(value, str) and value.strip():
                    return value.strip()
        except OSError:
            pass
    cpuinfo = Path("/proc/cpuinfo")
    if cpuinfo.exists():
        for line in cpuinfo.read_text(encoding="utf-8").splitlines():
            if line.startswith("model name"):
                return line.split(":", 1)[1].strip()
    return platform.processor() or "unknown"


def _memory_gb() -> float | None:
    if sys.platform == "win32":

        class _MemoryStatusEx(ctypes.Structure):
            _fields_ = [
                ("dwLength", ctypes.c_ulong),
                ("dwMemoryLoad", ctypes.c_ulong),
                ("ullTotalPhys", ctypes.c_ulonglong),
                ("ullAvailPhys", ctypes.c_ulonglong),
                ("ullTotalPageFile", ctypes.c_ulonglong),
                ("ullAvailPageFile", ctypes.c_ulonglong),
                ("ullTotalVirtual", ctypes.c_ulonglong),
                ("ullAvailVirtual", ctypes.c_ulonglong),
                ("ullAvailExtendedVirtual", ctypes.c_ulonglong),
            ]

        stat = _MemoryStatusEx(dwLength=ctypes.sizeof(_MemoryStatusEx))
        if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(stat)):
            return round(int(stat.ullTotalPhys) / 1024**3, 1)
        return None
    else:
        try:
            return round(os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / 1024**3, 1)
        except (ValueError, OSError, AttributeError):
            return None


def _gpus() -> list[dict[str, Any]]:
    smi = shutil.which("nvidia-smi")
    if not smi:
        return []
    try:
        out = subprocess.run(
            [
                smi,
                "--query-gpu=name,memory.total,driver_version",
                "--format=csv,noheader,nounits",
            ],
            capture_output=True,
            text=True,
            check=True,
            timeout=5,
        )
    except (OSError, subprocess.SubprocessError):
        return []
    gpus: list[dict[str, Any]] = []
    for line in out.stdout.splitlines():
        parts = [part.strip() for part in line.split(",")]
        if len(parts) >= 3:
            with contextlib.suppress(ValueError):
                gpus.append(
                    {
                        "name": parts[0],
                        "vram_gb": round(float(parts[1]) / 1024, 1),
                        "driver": parts[2],
                    }
                )
    return gpus


def _parse_smi_sample(line: str) -> tuple[int, float | None, float | None] | None:
    parts = [part.strip() for part in line.split(",")]
    if len(parts) < 3:
        return None
    try:
        vram = int(float(parts[0]))
    except ValueError:
        return None
    power: float | None = None
    util: float | None = None
    with contextlib.suppress(ValueError):
        power = float(parts[1])
    with contextlib.suppress(ValueError):
        util = float(parts[2])
    return vram, power, util


class GpuMonitor:
    """Stream ``nvidia-smi`` samples in the background while a benchmark level runs."""

    def __init__(self, interval_ms: int = 250, *, enabled: bool = True) -> None:
        self.interval_ms = interval_ms
        self.enabled = enabled
        self._proc: asyncio.subprocess.Process | None = None
        self._task: asyncio.Task[None] | None = None
        self._vram: list[int] = []
        self._power: list[float] = []
        self._util: list[float] = []

    async def __aenter__(self) -> Self:
        smi = shutil.which("nvidia-smi") if self.enabled else None
        if not smi:
            return self
        with contextlib.suppress(OSError):
            self._proc = await asyncio.create_subprocess_exec(
                smi,
                "--query-gpu=memory.used,power.draw,utilization.gpu",
                "--format=csv,noheader,nounits",
                f"--loop-ms={self.interval_ms}",
                stdin=asyncio.subprocess.DEVNULL,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.DEVNULL,
            )
            self._task = asyncio.create_task(self._read_loop())
        return self

    async def _read_loop(self) -> None:
        assert self._proc is not None
        assert self._proc.stdout is not None
        while line := await self._proc.stdout.readline():
            parsed = _parse_smi_sample(line.decode(errors="replace"))
            if parsed is None:
                continue
            vram, power, util = parsed
            self._vram.append(vram)
            if power is not None:
                self._power.append(power)
            if util is not None:
                self._util.append(util)

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        if self._proc is not None:
            with contextlib.suppress(ProcessLookupError, PermissionError):
                self._proc.kill()
            await self._proc.wait()
        if self._task is not None:
            self._task.cancel()
            with contextlib.suppress(asyncio.CancelledError):
                await self._task

    def summary(self) -> GpuTelemetry | None:
        if not self._vram:
            return None
        return GpuTelemetry(
            vram_peak_mib=max(self._vram),
            power_mean_w=round(sum(self._power) / len(self._power), 1) if self._power else None,
            power_peak_w=round(max(self._power), 1) if self._power else None,
            util_mean_pct=round(sum(self._util) / len(self._util), 1) if self._util else None,
        )


class EngineProbe(BaseModel):
    available: bool
    models: list[str] = []
    server: str | None = None
    error: str | None = None


async def probe_engine(client: httpx.AsyncClient, engine: Engine) -> EngineProbe:
    """Check that the endpoint is up and try to identify the server build."""
    try:
        response = await client.get(f"{engine.base_url}/models", timeout=5)
        response.raise_for_status()
        models = [m.get("id", "?") for m in response.json().get("data", [])]
    except (httpx.HTTPError, ValueError) as exc:
        return EngineProbe(available=False, error=f"{type(exc).__name__}: {exc}")
    return EngineProbe(available=True, models=models, server=await _server_version(client, engine))


async def _server_version(client: httpx.AsyncClient, engine: Engine) -> str | None:
    root = engine.base_url.removesuffix("/v1")
    try:
        ollama = await client.get(f"{root}/api/version", timeout=3)
        if ollama.status_code == httpx.codes.OK and "version" in ollama.json():
            return f"ollama {ollama.json()['version']}"
        llamacpp = await client.get(f"{root}/props", timeout=3)
        if llamacpp.status_code == httpx.codes.OK and "build_info" in llamacpp.json():
            return f"llama.cpp {llamacpp.json()['build_info']}"
    except (httpx.HTTPError, ValueError):
        pass
    return None
