**Hardware:** 12th Gen Intel(R) Core(TM) i5-12400F · 47.8 GB · NVIDIA GeForce RTX 3080 (10.0 GB) · Windows-11  
**Date:** 2026-12-06 08:20 UTC · llm-bench 0.1.0

| Engine | Model | Server |
|---|---|---|
| Qwen3.5-35B-A3B · IQ4_XS · Full-RAM | `qwen3.5-35b-a3b` | llama.cpp b13024-2ed8d0971 |
| Qwen4-35B-A3B · IQ4_XS · NVMe Lazy Engram | `qwen4-35b-a3b` | llama.cpp b13024-2ed8d0971 |
| Qwen4-35B-A3B · IQ4_XS · Full-RAM (MTP off) | `qwen4-35b-a3b` | llama.cpp b13024-2ed8d0971 |
| Qwen4-35B-A3B · IQ4_XS · Full-RAM + MTP (n=1) | `qwen4-35b-a3b` | llama.cpp b13024-2ed8d0971 |

| Engine | Scenario | Users | TTFT p50 ms | TTFT p95 ms | Decode tok/s/user | TPOT p50 ms | ITL p99 ms | Prefill tok/s | Total tok/s | VRAM MiB | GPU W | Errors |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.5-35B-A3B · IQ4_XS · Full-RAM | chat | 1 | 487 | 543 | 76.4 | 13.1 | 21.4 | 105 | 67.9 | 9,364 | 217 | 0/8 |
| Qwen3.5-35B-A3B · IQ4_XS · Full-RAM | chat | 4 | 879 | 912 | 38.5 | 26.0 | 36.6 | 58 | 136.4 | 9,337 | 216 | 0/8 |
| Qwen4-35B-A3B · IQ4_XS · Full-RAM + MTP (n=1) | chat | 1 | 598 | 627 | 67.4 | 14.8 | 43.0 | 104 | 58.3 | 9,139 | 189 | 0/8 |
| Qwen4-35B-A3B · IQ4_XS · Full-RAM + MTP (n=1) | chat | 4 | 1,590 | 1,767 | 23.8 | 42.2 | 115.6 | 39 | 82.2 | 9,141 | 177 | 0/8 |
| Qwen4-35B-A3B · IQ4_XS · NVMe Lazy Engram | chat | 1 | 962 | 1,161 | 40.2 | 24.8 | 52.7 | 64 | 35.1 | 8,366 | 168 | 0/8 |
| Qwen4-35B-A3B · IQ4_XS · NVMe Lazy Engram | chat | 4 | 3,026 | 3,336 | 13.4 | 74.4 | 130.1 | 20 | 46.5 | 8,364 | 152 | 0/8 |
| Qwen4-35B-A3B · IQ4_XS · Full-RAM (MTP off) | chat | 1 | 561 | 586 | 67.4 | 14.8 | 27.3 | 110 | 57.9 | 9,102 | 202 | 0/8 |
| Qwen4-35B-A3B · IQ4_XS · Full-RAM (MTP off) | chat | 4 | 1,580 | 1,685 | 29.3 | 34.1 | 51.5 | 39 | 99.8 | 9,093 | 191 | 0/8 |
| Qwen3.5-35B-A3B · IQ4_XS · Full-RAM | long-context | 1 | 3,521 | 3,538 | 86.3 | 11.6 | 16.4 | 968 | 12.1 | 9,343 | 197 | 0/4 |
| Qwen4-35B-A3B · IQ4_XS · Full-RAM + MTP (n=1) | long-context | 1 | 4,120 | 4,176 | 67.4 | 14.8 | 49.5 | 827 | 10.9 | 9,183 | 189 | 0/4 |
| Qwen4-35B-A3B · IQ4_XS · NVMe Lazy Engram | long-context | 1 | 6,921 | 7,385 | 41.1 | 24.3 | 43.4 | 493 | 6.7 | 8,392 | 160 | 0/4 |
| Qwen4-35B-A3B · IQ4_XS · Full-RAM (MTP off) | long-context | 1 | 4,087 | 4,093 | 66.9 | 14.9 | 23.7 | 836 | 11.3 | 9,145 | 191 | 0/4 |
