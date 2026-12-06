# Benchmark results

Every directory under [`results/`](results) is one `make bench` run:

```
results/<timestamp>/
├── README.md          # combined table for all engines
├── <ts>-<engine>.json # raw data: every request, summaries, hardware, server build
└── <ts>-<engine>.md   # per-engine table
```

Re-render any run, or merge several, with:

```bash
uv run llm-bench report benchmarks/results/<timestamp>/*.json
```

See [`packages/llm-bench`](../packages/llm-bench#metrics) for what each column means and
how it is measured.

## Committed runs

| Directory | Hardware | What it measures |
|---|---|---|
| [`results/20261029-191423`](results/20261029-191423/README.md) | Apple M2 Pro (16 GB) | `Qwen3.5-4B` across llama.cpp Metal, MLX-LM, Ollama GGUF & MLX |
| [`results/20261030-004000-gateway-overhead`](results/20261030-004000-gateway-overhead/README.md) | Apple M2 Pro (16 GB) | Direct vs `llm-gateway` overhead (~1 ms TTFT, ~7 µs/tok) |
| [`results/20261205-rtx3080-engines`](results/20261205-rtx3080-engines/README.md) | RTX 3080 (10 GB) + 48 GB RAM | `Qwen3.5-4B` across llama.cpp CUDA, Vulkan, and Ollama 0.40.21 |
| [`results/20261205-rtx3080-frontier`](results/20261205-rtx3080-frontier/README.md) | RTX 3080 (10 GB) + 48 GB RAM | Scaling & quant sweep: `0.8B`, `4B Q4/Q8`, `KV q8_0`, 8 slots, `9B`, `Qwen3.5-35B-A3B` |
| [`results/20261206-rtx3080-qwen4`](results/20261206-rtx3080-qwen4/README.md) | RTX 3080 (10 GB) + 48 GB RAM + NVMe | `Qwen4-35B-A3B` (57B) NVMe lazy Engram vs Full-RAM vs built-in `draft-mtp` & `Qwen3.5-35B-A3B` |
