**Hardware:** 12th Gen Intel(R) Core(TM) i5-12400F · 47.8 GB · NVIDIA GeForce RTX 3080 (10.0 GB) · Windows-11  
**Date:** 2026-12-05 15:09 UTC · llm-bench 0.1.0

| Engine | Model | Server |
|---|---|---|
| Qwen3.5-4B · Q4_K_M · KV f16 | `qwen3.5-4b` | llama.cpp b13007-8f50b1db9 |
| Qwen3.5-4B · Q4_K_M · KV q8_0 | `qwen3.5-4b` | llama.cpp b13007-8f50b1db9 |
| Qwen3.5-4B · Q8_0 · KV f16 | `qwen3.5-4b-q8` | llama.cpp b13007-8f50b1db9 |
| Qwen3.5-9B · Q4_K_M · KV q8_0 | `qwen3.5-9b` | llama.cpp b13007-8f50b1db9 |
| Qwen3.5-0.8B · Q4_K_M · KV f16 | `qwen3.5-0.8b` | llama.cpp b13007-8f50b1db9 |
| Qwen3.5-4B · Q4_K_M · 8 slots (64k ctx) | `qwen3.5-4b` | llama.cpp b13007-8f50b1db9 |
| Qwen3.5-35B-A3B MoE · IQ4_XS · GPU+RAM | `qwen3.5-35b-a3b` | llama.cpp b13007-8f50b1db9 |

| Engine | Scenario | Users | TTFT p50 ms | TTFT p95 ms | Decode tok/s/user | TPOT p50 ms | ITL p99 ms | Prefill tok/s | Total tok/s | VRAM MiB | GPU W | Errors |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.5-0.8B · Q4_K_M · KV f16 | chat | 1 | 33 | 34 | 375.5 | 2.7 | 3.5 | 1,557 | 359.5 | 2,532 | 199 | 0/8 |
| Qwen3.5-0.8B · Q4_K_M · KV f16 | chat | 4 | 87 | 94 | 164.0 | 6.1 | 9.7 | 587 | 620.8 | 2,559 | 207 | 0/8 |
| Qwen3.5-35B-A3B MoE · IQ4_XS · GPU+RAM | chat | 1 | 689 | 758 | 62.0 | 16.1 | 36.3 | 73 | 53.2 | 9,049 | 190 | 0/8 |
| Qwen3.5-35B-A3B MoE · IQ4_XS · GPU+RAM | chat | 4 | 1,135 | 1,212 | 23.5 | 42.8 | 68.3 | 45 | 85.0 | 9,063 | 177 | 0/8 |
| Qwen3.5-4B · Q4_K_M · 8 slots (64k ctx) | chat | 1 | 62 | 64 | 138.9 | 7.2 | 8.6 | 808 | 135.0 | 5,975 | 297 | 0/4 |
| Qwen3.5-4B · Q4_K_M · 8 slots (64k ctx) | chat | 4 | 185 | 215 | 93.7 | 10.7 | 12.7 | 274 | 351.6 | 5,978 | 260 | 0/8 |
| Qwen3.5-4B · Q4_K_M · 8 slots (64k ctx) | chat | 8 | 419 | 467 | 67.9 | 14.7 | 19.7 | 123 | 489.5 | 6,005 | 229 | 0/16 |
| Qwen3.5-4B · Q4_K_M · KV q8_0 | chat | 1 | 60 | 65 | 146.2 | 6.8 | 9.6 | 837 | 140.6 | 5,202 | 316 | 0/8 |
| Qwen3.5-4B · Q4_K_M · KV q8_0 | chat | 4 | 218 | 257 | 95.0 | 10.5 | 14.2 | 243 | 352.3 | 5,220 | 261 | 0/8 |
| Qwen3.5-4B · Q4_K_M · KV f16 | chat | 1 | 73 | 79 | 147.3 | 6.8 | 8.0 | 667 | 141.3 | 5,478 | 315 | 0/8 |
| Qwen3.5-4B · Q4_K_M · KV f16 | chat | 4 | 226 | 249 | 98.6 | 10.1 | 11.7 | 229 | 363.5 | 5,415 | 266 | 0/8 |
| Qwen3.5-4B · Q8_0 · KV f16 | chat | 1 | 65 | 68 | 103.6 | 9.7 | 11.0 | 783 | 100.9 | 7,106 | 305 | 0/8 |
| Qwen3.5-4B · Q8_0 · KV f16 | chat | 4 | 241 | 275 | 79.0 | 12.7 | 16.1 | 215 | 294.7 | 7,088 | 312 | 0/8 |
| Qwen3.5-9B · Q4_K_M · KV q8_0 | chat | 1 | 70 | 77 | 97.0 | 10.3 | 12.2 | 724 | 94.8 | 7,338 | 326 | 0/8 |
| Qwen3.5-9B · Q4_K_M · KV q8_0 | chat | 4 | 211 | 215 | 71.8 | 13.9 | 17.3 | 244 | 271.7 | 7,354 | 298 | 0/8 |
| Qwen3.5-0.8B · Q4_K_M · KV f16 | long-context | 1 | 213 | 228 | 350.1 | 2.9 | 6.3 | 16,005 | 144.4 | 2,545 | 216 | 0/4 |
| Qwen3.5-35B-A3B MoE · IQ4_XS · GPU+RAM | long-context | 1 | 4,598 | 4,889 | 68.9 | 14.6 | 27.5 | 739 | 9.4 | 9,058 | 173 | 0/4 |
| Qwen3.5-4B · Q4_K_M · KV q8_0 | long-context | 1 | 623 | 666 | 143.4 | 7.0 | 10.5 | 5,463 | 41.5 | 5,071 | 300 | 0/4 |
| Qwen3.5-4B · Q4_K_M · KV f16 | long-context | 1 | 644 | 673 | 144.7 | 6.9 | 10.2 | 5,284 | 41.7 | 5,416 | 294 | 0/4 |
| Qwen3.5-4B · Q8_0 · KV f16 | long-context | 1 | 646 | 667 | 101.2 | 9.9 | 13.2 | 5,266 | 33.9 | 7,104 | 309 | 0/4 |
| Qwen3.5-9B · Q4_K_M · KV q8_0 | long-context | 1 | 932 | 957 | 95.5 | 10.5 | 14.1 | 3,664 | 34.0 | 7,372 | 329 | 0/4 |
