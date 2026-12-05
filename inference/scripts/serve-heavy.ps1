# Start the dual-heavyweight stack on 10 GB CUDA VRAM + 48 GB RAM:
#   1. Qwen3.5-9B Q4_K_M fully in VRAM (-ngl 99, ~102 tok/s) on :8082
#   2. Qwen3.5-35B-A3B MoE IQ4_XS across GPU attention/expert-cache + RAM (--load-mode none) on :8083
#   3. llm-gateway + Web UI on http://127.0.0.1:8000
param(
    [int]$GatewayPort = 8000,
    [int]$Ctx = 16384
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

Write-Host "Starting Qwen3.5-9B (-ngl 99, $Ctx unified KV) on http://127.0.0.1:8082 ..."
$p9b = Start-Process -FilePath $ServerExe -PassThru -NoNewWindow -ArgumentList @(
    "-m", "models/Qwen3.5-9B-Q4_K_M.gguf",
    "--alias", "qwen3.5-9b",
    "--host", "127.0.0.1",
    "--port", "8082",
    "-ngl", "99",
    "-t", "8",
    "-tb", "12",
    "-fa", "on",
    "-ctk", "q8_0",
    "-ctv", "q8_0",
    "-c", "$Ctx",
    "--parallel", "2",
    "--kv-unified",
    "--metrics"
)
Start-Sleep -Seconds 4

Write-Host "Starting Qwen3.5-35B-A3B MoE (--cpu-moe --load-mode none, $Ctx unified KV) on http://127.0.0.1:8083 ..."
$p35b = Start-Process -FilePath $ServerExe -PassThru -NoNewWindow -ArgumentList @(
    "-m", "models/Qwen3.5-35B-A3B-UD-IQ4_XS.gguf",
    "--alias", "qwen3.5-35b-a3b",
    "--host", "127.0.0.1",
    "--port", "8083",
    "-ngl", "99",
    "--cpu-moe",
    "--load-mode", "none",
    "-t", "10",
    "-tb", "12",
    "-fa", "on",
    "-ctk", "q8_0",
    "-ctv", "q8_0",
    "-c", "$Ctx",
    "--parallel", "2",
    "--kv-unified",
    "--metrics"
)

try {
    Write-Host "Starting llm-gateway on http://127.0.0.1:$GatewayPort ..."
    & ".venv\Scripts\llm-gateway.exe" -c configs/gateway-cuda.yaml --port $GatewayPort
} finally {
    foreach ($proc in @($p9b, $p35b)) {
        if ($proc -and -not $proc.HasExited) {
            Stop-Process -Id $proc.Id -Force -ErrorAction SilentlyContinue
        }
    }
}
