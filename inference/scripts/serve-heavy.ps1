# Start the dual-35B generational stack (92B total parameters) on 10 GB CUDA VRAM + 48 GB RAM + NVMe:
#   1. Qwen3.5-35B-A3B MoE IQ4_XS (--load-mode none, 32K unified KV) on :8083
#   2. Qwen4-35B-A3B MoE+Engram+MTP IQ4_XS (--load-mode none --lazy-mode on, 32K unified KV) on :8084
#   3. llm-gateway + Web UI on http://127.0.0.1:8000
param(
    [int]$GatewayPort = 8000,
    [int]$Ctx = 32768,
    [int]$MoeCacheMib = 1000
)

$ErrorActionPreference = "Stop"
$RepoRoot = Resolve-Path (Join-Path $PSScriptRoot "..\..")
Set-Location $RepoRoot

$ServerExe = if ($env:LLAMA_SERVER_BIN) {
    $env:LLAMA_SERVER_BIN
} elseif (Test-Path "$env:USERPROFILE\.local\llamacpp-cuda\llama-server.exe") {
    "$env:USERPROFILE\.local\llamacpp-cuda\llama-server.exe"
} else {
    "llama-server"
}

$Q35Model = if (Test-Path "models/Qwen3.5-35B-A3B-UD-IQ4_XS.gguf") {
    "models/Qwen3.5-35B-A3B-UD-IQ4_XS.gguf"
} else {
    "D:/llm-models/Qwen3.5-35B-A3B-UD-IQ4_XS.gguf"
}

Write-Host "Starting Qwen3.5-35B-A3B MoE ($Ctx unified KV) on http://127.0.0.1:8083 ..."
$p35 = Start-Process -FilePath $ServerExe -PassThru -NoNewWindow -ArgumentList @(
    "-m", $Q35Model,
    "--alias", "qwen3.5-35b-a3b",
    "--host", "127.0.0.1",
    "--port", "8083",
    "-ngl", "99",
    "--cpu-moe",
    "--moe-cache-mib", "$MoeCacheMib",
    "--load-mode", "none",
    "-t", "10",
    "-tb", "12",
    "-fa", "on",
    "-ctk", "q8_0",
    "-ctv", "q8_0",
    "-c", "$Ctx",
    "--parallel", "2",
    "--kv-unified",
    "--jinja",
    "--metrics"
)
Start-Sleep -Seconds 6

Write-Host "Starting Qwen4-35B-A3B MoE+Engram+MTP ($Ctx unified KV) on http://127.0.0.1:8084 ..."
$p4 = Start-Process -FilePath $ServerExe -PassThru -NoNewWindow -ArgumentList @(
    "-m", "models/Qwen4-35B-A3B-UD-IQ4_XS-00001-of-00002.gguf",
    "--alias", "qwen4-35b-a3b",
    "--host", "127.0.0.1",
    "--port", "8084",
    "-ngl", "99",
    "--cpu-moe",
    "--moe-cache-mib", "$MoeCacheMib",
    "--load-mode", "none",
    "--lazy-mode", "on",
    "-ot", "per_layer_token_embd=CPU",
    "-t", "10",
    "-tb", "12",
    "-fa", "on",
    "-ctk", "q8_0",
    "-ctv", "q8_0",
    "-c", "$Ctx",
    "--parallel", "2",
    "--kv-unified",
    "--jinja",
    "--metrics",
    "--spec-type", "draft-mtp",
    "--spec-draft-n-max", "1"
)

try {
    Write-Host "Starting llm-gateway on http://127.0.0.1:$GatewayPort ..."
    & ".venv\Scripts\llm-gateway.exe" -c configs/gateway-cuda.yaml --port $GatewayPort
} finally {
    foreach ($proc in @($p35, $p4)) {
        if ($proc -and -not $proc.HasExited) {
            Stop-Process -Id $proc.Id -Force -ErrorAction SilentlyContinue
        }
    }
}
