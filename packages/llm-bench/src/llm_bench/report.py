"""Render results as Markdown (for docs/PRs) or a Rich table (for the terminal)."""

from __future__ import annotations

from collections.abc import Callable

from rich.table import Table

from llm_bench.metrics import LevelSummary
from llm_bench.results import BenchReport, RunRecord


def _fmt(value: float | None, digits: int = 0) -> str:
    return "-" if value is None else f"{value:,.{digits}f}"


Column = tuple[str, Callable[[RunRecord], str]]


def _summary(
    getter: Callable[[LevelSummary], float | None], digits: int = 0
) -> Callable[[RunRecord], str]:
    return lambda run: _fmt(getter(run.summary), digits)


BASE_COLUMNS: list[Column] = [
    ("Engine", lambda r: r.label or r.engine),
    ("Scenario", lambda r: r.scenario),
    ("Users", lambda r: str(r.concurrency)),
    ("TTFT p50 ms", _summary(lambda s: s.ttft_ms_p50)),
    ("TTFT p95 ms", _summary(lambda s: s.ttft_ms_p95)),
    ("Decode tok/s/user", _summary(lambda s: s.decode_tps_p50, 1)),
    ("TPOT p50 ms", _summary(lambda s: s.tpot_ms_p50, 1)),
    ("ITL p99 ms", _summary(lambda s: s.itl_ms_p99, 1)),
    ("Prefill tok/s", _summary(lambda s: s.prefill_tps_p50)),
    ("Total tok/s", _summary(lambda s: s.output_tps, 1)),
]

GPU_COLUMNS: list[Column] = [
    ("VRAM MiB", _summary(lambda s: s.gpu_vram_peak_mib)),
    ("GPU W", _summary(lambda s: s.gpu_power_mean_w)),
]

ERRORS_COLUMN: Column = ("Errors", lambda r: f"{r.summary.errors}/{r.summary.requests}")

COLUMNS: list[Column] = [*BASE_COLUMNS, ERRORS_COLUMN]

_NUMERIC_FROM = 2  # columns from this index on are right-aligned


def _columns_for(report: BenchReport) -> list[Column]:
    has_gpu = any(r.summary.gpu_vram_peak_mib is not None for r in report.runs)
    return [*BASE_COLUMNS, *GPU_COLUMNS, ERRORS_COLUMN] if has_gpu else COLUMNS


def _hardware_line(system: dict[str, object]) -> str:
    parts = [
        f"{system.get('cpu')}",
        f"{system.get('memory_gb')} GB",
        *([str(gpu)] if (gpu := system.get("gpu")) else []),
        f"{system.get('os')}",
    ]
    return f"**Hardware:** {' · '.join(parts)}  "


def _sorted_runs(report: BenchReport) -> list[RunRecord]:
    return sorted(report.runs, key=lambda r: (r.scenario, r.engine, r.concurrency))


def to_markdown(report: BenchReport) -> str:
    columns = _columns_for(report)
    lines = [
        _hardware_line(report.system),
        f"**Date:** {report.created_at:%Y-%m-%d %H:%M} UTC · llm-bench {report.tool_version}",
        "",
        "| Engine | Model | Server |",
        "|---|---|---|",
    ]
    for name, info in report.engines.items():
        lines.append(
            f"| {info.get('label') or name} | `{info.get('model')}` | {info.get('server') or '-'} |"
        )
    lines += ["", "| " + " | ".join(title for title, _ in columns) + " |"]
    lines.append(
        "|" + "|".join("---" if i < _NUMERIC_FROM else "---:" for i in range(len(columns))) + "|"
    )
    for run in _sorted_runs(report):
        lines.append("| " + " | ".join(render(run) for _, render in columns) + " |")
    return "\n".join(lines) + "\n"


def to_rich_table(report: BenchReport) -> Table:
    columns = _columns_for(report)
    table = Table(title="llm-bench results", header_style="bold cyan")
    for i, (title, _) in enumerate(columns):
        table.add_column(title, justify="right" if i >= _NUMERIC_FROM else "left")
    for run in _sorted_runs(report):
        table.add_row(*(render(run) for _, render in columns))
    return table
