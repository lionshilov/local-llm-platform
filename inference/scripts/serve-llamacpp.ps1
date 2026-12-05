# Serve a GGUF model on Windows with llama.cpp (CUDA by default, or Vulkan via -Backend vulkan).
# Every setting can be overridden via parameters or environment variables.
param(
    [ValidateSet("cuda", "vulkan")]
    [string]$Backend = $(if ($env:LLAMACPP_BACKEND) { $env:LLAMACPP_BACKEND } else { "cuda" }),
    [string]$ModelPath = $(if ($env:LLAMACPP_MODEL) { $env:LLAMACPP_MODEL } else { "models/Qwen3.5-4B-Q4_K_M.gguf" }),
    [string]$HfRepo = $(if ($env:LLAMACPP_HF_REPO) { $env:LLAMACPP_HF_REPO } else { "unsloth/Qwen3.5-4B-GGUF" }),
    [string]$HfFile = $(if ($env:LLAMACPP_HF_FILE) { $env:LLAMACPP_HF_FILE } else { "Qwen3.5-4B-Q4_K_M.gguf" }),
    [string]$Alias = $(if ($env:LLAMACPP_ALIAS) { $env:LLAMACPP_ALIAS } else { "qwen3.5-4b" }),
    [string]$BindHost = $(if ($env:LLAMACPP_HOST) { $env:LLAMACPP_HOST } else { "127.0.0.1" }),
    [int]$Port = $(if ($env:LLAMACPP_PORT) { [int]$env:LLAMACPP_PORT } elseif ($Backend -eq "vulkan") { 8081 } else { 8080 }),
    [int]$Parallel = $(if ($env:LLAMACPP_PARALLEL) { [int]$env:LLAMACPP_PARALLEL } else { 4 }),
    [int]$Ctx = $(if ($env:LLAMACPP_CTX) { [int]$env:LLAMACPP_CTX } else { 32768 }),
    [string]$KvType = $(if ($env:LLAMACPP_KV_TYPE) { $env:LLAMACPP_KV_TYPE } else { "f16" }),
    [Parameter(ValueFromRemainingArguments = $true)]
    [string[]]$ExtraArgs = @()
)

$ErrorActionPreference = "Stop"

$ServerExe = if ($env:LLAMA_SERVER_BIN) {
    $env:LLAMA_SERVER_BIN
} elseif ($Backend -eq "vulkan" -and (Test-Path "$env:USERPROFILE\.local\llamacpp-vulkan\llama-server.exe")) {
    "$env:USERPROFILE\.local\llamacpp-vulkan\llama-server.exe"
} elseif ($Backend -eq "cuda" -and (Test-Path "$env:USERPROFILE\.local\llamacpp-cuda\llama-server.exe")) {
    "$env:USERPROFILE\.local\llamacpp-cuda\llama-server.exe"
} elseif ($Backend -eq "vulkan" -and (Test-Path "D:\llm-tools\llamacpp-vulkan\llama-server.exe")) {
    "D:\llm-tools\llamacpp-vulkan\llama-server.exe"
} elseif (Test-Path "D:\llm-tools\llamacpp-cuda\llama-server.exe") {
    "D:\llm-tools\llamacpp-cuda\llama-server.exe"
} else {
    "llama-server"
}

if (-not (Test-Path $ModelPath)) {
    $hf = if (Get-Command hf -ErrorAction SilentlyContinue) { "hf" } else { "$env:USERPROFILE\.local\bin\hf.exe" }
    $ModelPath = (& $hf download $HfRepo $HfFile --quiet).Trim()
}

& $ServerExe `
    --model $ModelPath `
    --alias $Alias `
    --host $BindHost `
    --port $Port `
    --n-gpu-layers 99 `
    --flash-attn on `
    --cache-type-k $KvType `
    --cache-type-v $KvType `
    --ctx-size $Ctx `
    --parallel $Parallel `
    --metrics `
    @ExtraArgs
