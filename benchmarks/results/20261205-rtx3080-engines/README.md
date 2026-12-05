**Hardware:** 12th Gen Intel(R) Core(TM) i5-12400F · 47.8 GB · NVIDIA GeForce RTX 3080 (10.0 GB) · Windows-11  
**Date:** 2026-12-05 15:23 UTC · llm-bench 0.1.0

| Engine | Model | Server |
|---|---|---|
| llama.cpp · CUDA · GGUF Q4_K_M | `qwen3.5-4b` | llama.cpp b13007-8f50b1db9 |
| llama.cpp · Vulkan · GGUF Q4_K_M | `qwen3.5-4b` | llama.cpp b13007-8f50b1db9 |
| Ollama · CUDA · GGUF Q4_K_M | `qwen3.5:4b-q4_K_M` | ollama 0.40.21 |

| Engine | Scenario | Users | TTFT p50 ms | TTFT p95 ms | Decode tok/s/user | TPOT p50 ms | ITL p99 ms | Prefill tok/s | Total tok/s | VRAM MiB | GPU W | Errors |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| llama.cpp · CUDA · GGUF Q4_K_M | chat | 1 | 63 | 66 | 147.1 | 6.8 | 9.0 | 823 | 141.0 | 5,505 | 313 | 0/8 |
| llama.cpp · CUDA · GGUF Q4_K_M | chat | 2 | 125 | 142 | 51.2 | 19.5 | 22.1 | 411 | 117.6 | 5,452 | 279 | 0/8 |
| llama.cpp · CUDA · GGUF Q4_K_M | chat | 4 | 213 | 228 | 94.0 | 10.6 | 13.0 | 237 | 349.6 | 5,452 | 250 | 0/8 |
| llama.cpp · Vulkan · GGUF Q4_K_M | chat | 1 | 72 | 75 | 125.4 | 8.0 | 10.6 | 712 | 121.1 | 5,291 | 309 | 0/8 |
| llama.cpp · Vulkan · GGUF Q4_K_M | chat | 2 | 125 | 135 | 101.1 | 9.9 | 13.0 | 400 | 191.7 | 5,274 | 322 | 0/8 |
| llama.cpp · Vulkan · GGUF Q4_K_M | chat | 4 | 698 | 1,095 | 61.8 | 16.2 | 18.6 | 103 | 212.0 | 5,282 | 302 | 0/8 |
| Ollama · CUDA · GGUF Q4_K_M | chat | 1 | 79 | 83 | 135.7 | 7.4 | 11.1 | 641 | 129.5 | 6,334 | 290 | 0/8 |
| Ollama · CUDA · GGUF Q4_K_M | chat | 2 | 133 | 143 | 79.4 | 14.8 | 25.7 | 383 | 130.7 | 6,312 | 271 | 0/8 |
| Ollama · CUDA · GGUF Q4_K_M | chat | 4 | 228 | 238 | 75.8 | 13.2 | 25.5 | 225 | 284.8 | 6,312 | 226 | 0/8 |
| llama.cpp · CUDA · GGUF Q4_K_M | long-context | 1 | 612 | 655 | 146.9 | 6.8 | 10.0 | 5,552 | 45.9 | 5,451 | 299 | 0/4 |
| llama.cpp · CUDA · GGUF Q4_K_M | long-context | 2 | 879 | 1,200 | 66.3 | 16.5 | 240.7 | 4,070 | 52.0 | 5,451 | 314 | 0/4 |
| llama.cpp · Vulkan · GGUF Q4_K_M | long-context | 1 | 677 | 724 | 122.3 | 8.2 | 11.5 | 5,019 | 42.2 | 5,282 | 318 | 0/4 |
| llama.cpp · Vulkan · GGUF Q4_K_M | long-context | 2 | 961 | 1,335 | 67.2 | 19.2 | 350.5 | 3,759 | 36.7 | 5,362 | 320 | 0/4 |
| Ollama · CUDA · GGUF Q4_K_M | long-context | 1 | 610 | 1,166 | 133.6 | 7.5 | 10.7 | 5,583 | 40.6 | 6,318 | 259 | 0/4 |
| Ollama · CUDA · GGUF Q4_K_M | long-context | 2 | 779 | 1,141 | 46.9 | 21.8 | 191.2 | 4,433 | 50.7 | 6,318 | 309 | 0/4 |
