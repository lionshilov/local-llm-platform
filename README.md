# Local LLM Platform

**Run, serve, benchmark, evaluate and build on open-weight LLMs on your own hardware, with
the engineering standards of a production system.**

[![CI](https://github.com/lionshilov/local-llm-platform/actions/workflows/ci.yml/badge.svg)](https://github.com/lionshilov/local-llm-platform/actions/workflows/ci.yml)
[![Python 3.12+](https://img.shields.io/badge/python-3.12%2B-3776AB?logo=python&logoColor=white)](pyproject.toml)
[![TypeScript](https://img.shields.io/badge/TypeScript-React%2019-3178C6?logo=typescript&logoColor=white)](ui)
[![mypy: strict](https://img.shields.io/badge/mypy-strict-2a6db2)](pyproject.toml)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-green)](LICENSE)

Two hardware tiers (**Apple Silicon M2 Pro 16 GB** and **NVIDIA RTX 3080 10 GB + 48 GB RAM + NVMe**),
models from **0.8B** to **57B `Qwen4-35B-A3B`** (35B MoE + 20B Engram + 2B MTP, 1M context),
two weight ecosystems (**GGUF**, **MLX**), four runtime backends (**llama.cpp CUDA/Metal**,
**llama.cpp Vulkan**, **MLX-LM**, **Ollama**) behind one OpenAI-compatible **gateway** with
admission control and fallback, a ChatGPT-style **chat UI** with live latency metrics, a
tool-calling **agent harness** and an **eval harness** written from scratch, and a
**Prometheus + Grafana** stack with SLO alerts. Every claim below is measured, and the
measurement code is in the repo.

<p align="center">
  <img src="docs/assets/arena-v2.gif" alt="Arena mode: llama.cpp and MLX-LM stream answers to the same prompt side by side with live TTFT and tok/s" width="100%">
</p>

| Chat: thinking, LaTeX, live metrics | Arena: race, compare, vote | Monitor: live gateway metrics |
|---|---|---|
| ![Chat UI with a reasoning answer, rendered LaTeX and per-reply metrics](docs/assets/chat-v2.png) | ![Arena round with comparison bars, speed ratios, votes and scoreboard](docs/assets/arena-v2.png) | ![Monitor dashboard: throughput, TTFT p95, queueing and fallbacks per backend](docs/assets/monitor-v2.png) |

The Monitor screenshot was taken under load: llama.cpp hit its admission limit, queued six
requests and sent two to MLX-LM through the gateway's fallback, all visible live.

## Results: one model, four setups, one MacBook

Apple M2 Pro (16 GB) · Qwen3.5-4B at ~4 bits · greedy decoding · thinking off · every setup
benchmarked in isolation with [`llm-bench`](packages/llm-bench).
Raw data: [`benchmarks/results/20261029-191423`](benchmarks/results/20261029-191423/README.md).

| Setup | Decode speed, 1 user | TTFT, 1 user | Throughput, 4 users | TTFT p50, 4 users | Prefill, 3.4k-token prompt |
|---|---:|---:|---:|---:|---:|
| llama.cpp · GGUF Q4_K_M | 39.7 tok/s | **215 ms** | **77.3 tok/s** | **0.77 s** | **444 tok/s** |
| Ollama · GGUF Q4_K_M | 40.1 tok/s | 220 ms | 34.9 tok/s | 22.1 s | 343 tok/s |
| MLX-LM · MLX 4-bit | **50.7 tok/s** | 299 ms | 67.3 tok/s | 0.85 s | 345 tok/s |
| Ollama · MLX NVFP4 | 42.8 tok/s | 255 ms | 37.8 tok/s | 19.9 s | 357 tok/s |

```mermaid
xychart-beta
    title "Aggregate throughput with 4 concurrent users (tokens/s)"
    x-axis ["llama.cpp GGUF", "MLX-LM", "Ollama MLX", "Ollama GGUF"]
    y-axis "tokens/s" 0 --> 80
    bar [77.3, 67.3, 37.8, 34.9]
```

**What the numbers say**

1. **MLX-LM streams fastest to a single user**: 50.7 tok/s, 28% ahead of llama.cpp.
   Decoding is memory-bandwidth-bound; MLX's 4-bit format is smaller (~4.5 vs ~4.9 bits
   per weight) and its Metal kernels are tuned for Apple GPUs.
2. **llama.cpp scales best under load**: throughput doubles from 1 to 4 users (38.6 to
   77.3 tok/s) thanks to continuous batching, and it has the fastest TTFT and prefill.
3. **Ollama serves this model one request at a time.** Its scheduler logs
   `model architecture does not currently support parallel requests` for Qwen3.5's
   hybrid attention/recurrent architecture, even with `OLLAMA_NUM_PARALLEL=4`. Throughput
   stays flat and the fourth user waits **22 s** for a first token. The same GGUF on
   llama.cpp directly: 77 tok/s and 0.8 s.
4. **Ollama's own overhead is negligible.** It runs an embedded `llama-server` for GGUF;
   at one user it matches llama.cpp (40.1 vs 39.7 tok/s, 220 vs 215 ms). The cost is in
   scheduling, not in the token path.
5. **One long prompt stalls everyone else.** With two users sending 3.4k-token prompts,
   in-flight streams freeze while the other prompt is prefilled: ITL p99 of 0.7–4.1 s on
   llama.cpp (two runs) and 4.6 s on MLX-LM. Both prefill in chunks of up to 2048 tokens
   and decode waits for each chunk. This prefill/decode interference is why production
   servers tune chunked prefill and move to disaggregated serving.
6. **Prefill numbers vary between runs** (llama.cpp: 348 vs 444 tok/s across two full
   runs); decode is stable within ~4%. Treat small prefill differences as noise.

**Which setup when**

| Workload | Pick | Why |
|---|---|---|
| One person chatting or coding on a Mac | MLX-LM | Fastest token stream |
| Several users, agents running in parallel, RAG with long prompts | llama.cpp | Batching, best TTFT and prefill, Prometheus metrics |
| Trying models quickly | Ollama | Best model management, but check `ollama show` and whether your architecture supports parallel requests |

More findings, each one a production pitfall with the fix applied here:
[inference/README.md](inference/README.md#things-that-bite-in-production).

## Results: squeezing a discrete GPU (RTX 3080 10 GB + 48 GB RAM)

NVIDIA GeForce RTX 3080 (10 GB GDDR6X, 760 GB/s, 370 W) · Core i5-12400F · 48 GB DDR4 ·
Samsung 970 EVO NVMe · Windows 11 · `llama.cpp` b13007–b13024 & `Ollama` 0.40.21 · live
`nvidia-smi` VRAM and power telemetry. Raw data:
[`20261205-rtx3080-engines`](benchmarks/results/20261205-rtx3080-engines/README.md),
[`20261205-rtx3080-frontier`](benchmarks/results/20261205-rtx3080-frontier/README.md),
[`20261206-rtx3080-qwen4`](benchmarks/results/20261206-rtx3080-qwen4/README.md),
[`evals/20261205-rtx3080`](benchmarks/evals/20261205-rtx3080/README.md),
[`evals/20261206-rtx3080-qwen4`](benchmarks/evals/20261206-rtx3080-qwen4/README.md).

**Same 4B model across GPU runtimes (4 slots × 8k context)**

| Setup | Decode, 1 user | TTFT, 1 user | Throughput, 4 users | TTFT p50, 4 users | Prefill, 3.4k prompt | Peak VRAM | GPU power |
|---|---:|---:|---:|---:|---:|---:|---:|
| llama.cpp · CUDA · Q4_K_M | **147.1 tok/s** | **63 ms** | **349.6 tok/s** | **213 ms** | 5,552 tok/s | 5,505 MiB | 313 W |
| llama.cpp · Vulkan · Q4_K_M | 125.4 tok/s | 72 ms | 212.0 tok/s | 698 ms | 5,019 tok/s | **5,291 MiB** | 309 W |
| Ollama 0.40.21 · CUDA · Q4_K_M | 135.7 tok/s | 79 ms | 284.8 tok/s | 228 ms | **5,583 tok/s** | 6,334 MiB | 290 W |

**Model & quantization frontier: from 0.8B pure-VRAM to 57B Qwen4-35B-A3B in 10 GB VRAM + RAM**

| Model & setup (`llama.cpp` CUDA) | Decode, 1 user | Throughput, 4 users | Prefill, 3.4k prompt | Peak VRAM | Eval macro avg (146 items) |
|---|---:|---:|---:|---:|---:|
| Qwen3.5-0.8B · Q4_K_M · KV f16 | **375.5 tok/s** | **620.8 tok/s** | **16,005 tok/s** (213 ms) | 2,559 MiB | 55% (JSON +16 pp w/ grammar) |
| Qwen3.5-4B · Q4_K_M · KV f16 | 147.3 tok/s | 363.5 tok/s | 5,284 tok/s (644 ms) | 5,478 MiB | 95% (math/reason/tools 100%) |
| Qwen3.5-4B · Q4_K_M · KV q8_0 · 8 slots | 138.9 tok/s | 351.6 tok/s (**489.5** @ 8u) | 5,463 tok/s (623 ms) | 6,005 MiB | 95% |
| Qwen3.5-4B · Q8_0 · KV f16 | 103.6 tok/s | 294.7 tok/s | 5,266 tok/s (646 ms) | 7,106 MiB | 93% (McNemar p ≥ 0.5 vs Q4) |
| Qwen3.5-9B · Q4_K_M · KV q8_0 | 97.0 tok/s | 271.7 tok/s | 3,664 tok/s (932 ms) | 7,372 MiB | 95% |
| **Qwen3.5-35B-A3B MoE** · IQ4_XS · Full-RAM (`b13024`) | **76.4 tok/s** (86.3 warm) | 136.4 tok/s | 968 tok/s (3.5 s) | 9,364 MiB | **97%** (instructions 97%) |
| **Qwen4-35B-A3B (57B)** · IQ4_XS · NVMe Lazy Engram | 40.2 tok/s | 46.5 tok/s | 493 tok/s (6.9 s) | 8,392 MiB | **96%** (~19 GiB RAM) |
| **Qwen4-35B-A3B (57B)** · IQ4_XS · Full-RAM (`--lazy-mode off`) | **67.4 tok/s** | **99.8 tok/s** (82.2 w/ MTP) | 836 tok/s (4.1 s) | 9,145 MiB | **96%** (JSON **96%**, 30–46% fewer tok) |

```mermaid
xychart-beta
    title "Single-user decode vs 4-user throughput on RTX 3080 (tokens/s)"
    x-axis ["0.8B Q4", "4B Q4", "4B Q8", "9B Q4", "Qwen3.5-35B", "Qwen4-35B"]
    y-axis "tokens/s" 0 --> 650
    bar [620.8, 363.5, 294.7, 271.7, 136.4, 99.8]
    line [375.5, 147.3, 103.6, 97.0, 76.4, 67.4]
```

**What the GPU numbers say**

1. **Memory bandwidth sets decode; Tensor Cores transform prefill.** Moving from 200 GB/s
   (M2 Pro) to 760 GB/s (RTX 3080, 3.8×) speeds up single-user decode by **3.7×** (39.7 →
   147.1 tok/s), while 119 TFLOPS of Ampere Tensor Cores speed up 3.4k-token prefill by
   **12.5×** (444 → 5,552 tok/s, cutting TTFT from 7.7 s to **0.61 s**).
2. **Spend limited VRAM on parameters, not 8-bit weights.** `4B Q8_0` costs +1.63 GiB VRAM
   and 30% decode speed vs `4B Q4_K_M`, yet their prefill is identical within 0.3%
   (5,266 vs 5,284 tok/s — compute-bound, not bandwidth-bound) and `Q8_0` gains zero
   accuracy on `llm-evals`. For almost the same ~7.2 GiB VRAM and ~97 tok/s, `9B Q4_K_M`
   doubles the parameter count inside 10 GB.
3. **Dynamic GPU expert caching unlocks a 35B MoE on a 10 GB card.** `Qwen3.5-35B-A3B`
   (16.3 GiB, 256 experts/layer, 8 active) with `--cpu-moe --moe-cache-mib 4800` keeps
   attention in VRAM and caches the hottest routed experts across all 40 layers in GDDR6X,
   beating static layer splitting (`-ncmoe 24`) by **+34%** while using 1.1 GiB less VRAM —
   and outrunning the M2 Pro's 4B model on decode (62–69 tok/s), 4-user batching (85 tok/s)
   and prefill (739 tok/s), with **97%** macro accuracy.
4. **Ollama 0.40.21 fixed `qwen35` parallel batching, at an 830 MiB VRAM premium.** Four
   concurrent users now finish prefill in 228 ms at 284.8 tok/s (vs 22.1 s serialized in
   `0.40.12`), but Ollama loads the 334M CLIP vision projector into VRAM even for text-only
   requests (`6,334` vs `5,505` MiB).
5. **Constrained JSON helps tiny models, not 4B+.** Grammar-constrained decoding lifts
   `0.8B` on `json` from **46% to 62%** (`schema_valid` 16/24 → 23/24); from `4B` through
   `35B-A3B`, prompted output is already 24/24 schema-valid.
6. **External speculative decoding backfires on hybrid recurrent models, while Qwen4's
   built-in 1-layer MTP works at concurrency 1 — and loses to batching at concurrency 4.**
   Pairing `Qwen3.5-4B` with an external `0.8B` draft (`--spec-type draft-simple`) drops
   throughput from 104 to 68.7 tok/s due to Gated DeltaNet recurrent state rollbacks.
   `Qwen4-35B-A3B` (`57B` total: 35B MoE + 20B Per-Layer N-gram Embeddings + 2B MTP, 1M
   context via Qwen Sparse Attention) trains a 1-step MTP head directly inside the model:
   `--spec-type draft-mtp --spec-draft-n-max 1` achieves **78.9% acceptance** and matches
   67.4 tok/s at 1 user, whereas multi-step chaining (`n=2,3`) drops to 53.8 / 52.6 tok/s,
   and at 4 users disabling MTP wins by **+21%** (`99.8` vs `82.2 tok/s`).
7. **Locking Qwen4's 20B Engram table into 48 GB RAM beats NVMe lazy-loading by +68% decode
   and +115% batch throughput.** `--lazy-mode on` lets a 57B model run on ~19 GiB RAM by
   reading 24 trigram rows/token on demand from NVMe SSD (`40.2 tok/s`), but pinning all
   `29.8 GiB` into 48 GB DDR4 (`--load-mode none --lazy-mode off`) eliminates Windows NTFS
   syscall overhead and lifts `Qwen4-35B-A3B` to **67.4 tok/s** (1u) and **99.8 tok/s** (4u)
   while cutting output verbosity by **30–46%** at 100% math/reasoning accuracy.

## Results: quality, and what thinking mode actually buys

Speed means nothing without quality. [`llm-evals`](packages/evals) scores the same model
on 146 original items with programmatic checkers (no LLM judge), and reports 95% Wilson
intervals. Raw data: [`benchmarks/evals/20261029-211158`](benchmarks/evals/20261029-211158/README.md).

| Suite | n | Thinking off | Thinking on | What it checks |
|---|---:|---:|---:|---|
| math | 32 | **97%** (84–99) | 88% (72–95) | Multi-step word problems, exact number |
| reasoning | 28 | **100%** (88–100) | 93% (77–98) | Logic and common sense, answer letter |
| json | 24 | 92% (74–98) | | Output valid against a JSON Schema (same with constrained decoding) |
| tools | 30 | 100% (89–100) | | Right function and arguments, including when not to call one |
| instructions | 32 | 94% (80–98) | | Verifiable constraints: counts, case, phrases, tables |
| math: tokens and time per item | | 469 tok · 23 s | 2,710 tok · 132 s | |

- **Thinking mode cost ~6× the tokens and time and gained nothing measurable** (paired
  McNemar p = 0.38 on math). Seven of eight thinking failures ran out of the 7k-token
  budget, mostly in greedy repetition loops, sometimes after the right answer had appeared.
- **Constrained decoding didn't change JSON scores**: prompted output was already 100%
  schema-valid; the remaining misses are wrong content, which no grammar prevents.
- **A 4B model is a reliable tool caller**: 30/30 here, and 7/7 multi-step tasks in the
  [agent harness](packages/agent#results-on-qwen35-4b).

## What's inside

| | Module | What it does |
|---|---|---|
| ✅ | [`inference/`](inference) | Serves the same model four ways with matched settings, plus a field guide to the traps found along the way |
| ✅ | [`packages/llm-bench`](packages/llm-bench) | Async load generator for any OpenAI-compatible server: TTFT, TPOT, ITL p99, prefill speed, throughput under concurrency |
| ✅ | [`services/gateway`](services/gateway) | One OpenAI-compatible endpoint for every engine: routing, admission control and fallback, engine-quirk normalization, streaming with cancellation, Prometheus TTFT/TPOT histograms. Adds ~1 ms TTFT ([measured](benchmarks/results/20261030-004000-gateway-overhead/README.md)) |
| ✅ | [`ui/`](ui) | ChatGPT-style chat with live streaming metrics, thinking mode, markdown/code/LaTeX, edit and export; an **Arena** that races two engines with voting and a scoreboard; a live **Monitor** of the gateway's Prometheus metrics |
| ✅ | [`benchmarks/`](benchmarks) | Committed, reproducible results with hardware and server-build metadata |
| ✅ | [CI](.github/workflows/ci.yml) | Ruff, strict mypy, ~400 tests, UI format/typecheck/tests/build, Docker image build with a smoke test of the whole stack, and **benchmark, evals and agent runs against a real llama.cpp server** on every push |
| ✅ | [`packages/agent`](packages/agent) | Tool-calling agent loop from scratch: schema generation from typed functions, parallel calls, error recovery, workspace-scoped tools, JSONL traces |
| ✅ | [`packages/evals`](packages/evals) | Quality evals with programmatic scoring, Wilson intervals and paired McNemar tests; thinking on/off, constrained vs prompted JSON |
| ✅ | [`deploy/`](deploy) | Docker Compose: hardened gateway image, Prometheus, a 33-panel Grafana dashboard, burn-rate SLO alerts with promtool unit tests |
| 🔜 | RAG | Local embeddings, vector search, reranking |

Architecture: [docs/architecture.md](docs/architecture.md) · design decisions:
[docs/adr](docs/adr/README.md) · roadmap: [docs/roadmap.md](docs/roadmap.md) ·
learning guide that explains every number from first principles:
[docs/guide.ru.md](docs/guide.ru.md) · RTX 3080 + Qwen4 deep-dive article:
[docs/habr-qwen4-rtx3080.ru.md](docs/habr-qwen4-rtx3080.ru.md) (in Russian).

## Quickstart

Requirements: an Apple Silicon Mac (llama.cpp and Ollama also run on Linux/CUDA),
[Homebrew](https://brew.sh), [uv](https://docs.astral.sh/uv/) and Node.js 22+.

```bash
git clone https://github.com/lionshilov/local-llm-platform && cd local-llm-platform

brew install llama.cpp ollama
uv tool install mlx-lm && uv tool install huggingface_hub
make install            # Python workspace, UI dependencies, git hooks

make serve-llamacpp     # terminal 1: Qwen3.5-4B on llama.cpp (downloads 2.7 GB once)
make gateway            # terminal 2: API + chat UI on http://127.0.0.1:8000
```

Open http://127.0.0.1:8000 and chat. Start more engines (`make serve-mlx`,
`make serve-ollama`) and they appear in the model picker and the Arena automatically.

On **Windows with an NVIDIA GPU** (PowerShell, no WSL required):

```powershell
uv sync; cd ui; npm.cmd ci; npm.cmd run build; cd ..
powershell -ExecutionPolicy Bypass -File inference/scripts/serve-qwen4.ps1       # Qwen4-35B-A3B solo (~67 tok/s, 64K ctx) :8084
powershell -ExecutionPolicy Bypass -File inference/scripts/serve-heavy.ps1       # Qwen4-35B + Qwen3.5-35B + gateway :8000
```

Reproduce the benchmark:

```bash
make serve-ollama &     # Ollama must be running to pull its models
make fetch-models       # same model as GGUF, MLX and Ollama builds
make bench              # start each engine, measure it, stop it, merge the report
```

Agents, evals and the monitoring stack:

```bash
make agent TASK="Write notes.md with three facts about Mars, then count its words"
make evals              # quality of every backend in configs/evals.yaml
make up                 # gateway + Prometheus + Grafana in Docker (http://127.0.0.1:3300)
```

Use the gateway from any OpenAI client:

```python
from openai import OpenAI

client = OpenAI(base_url="http://127.0.0.1:8000/v1", api_key="unused")
reply = client.chat.completions.create(
    model="llamacpp",  # or "mlx", "ollama-gguf", "ollama-mlx"
    messages=[{"role": "user", "content": "Explain KV caching in two sentences."}],
    reasoning_effort="none",
)
print(reply.choices[0].message.content)
```

## How it's measured

- **Real streaming requests**, timestamped per SSE chunk at the socket. No SDK in the way.
- **Closed-loop load** at 1, 2 and 4 concurrent users; each level measured separately.
- **No cache cheating**: every prompt starts with a unique nonce, so prefix caching can't
  skip prefill (verified in the engines' logs: only the 5-token chat-template prefix hits
  the cache).
- **Engines run in isolation**, one at a time, so they never compete for unified memory.
- **Matched settings**: same model, ~4-bit, greedy decoding, thinking off, 4 parallel
  slots, 8k context per request, f16 KV cache.

Details: [llm-bench methodology](packages/llm-bench/README.md#methodology).

## Repository layout

```
├── configs/              # benchmark, eval, and gateway configs (macOS & CUDA YAML)
├── inference/scripts/    # serve-*.{sh,ps1}, fetch-models.sh, bench-*.{sh,ps1}
├── packages/llm-bench/   # load generator and latency profiler
├── packages/agent/       # tool-calling agent harness
├── packages/evals/       # quality eval harness and suites
├── services/gateway/     # OpenAI-compatible gateway (FastAPI)
├── ui/                   # chat UI (React 19, TypeScript, Vite, Tailwind)
├── deploy/               # Docker Compose, Prometheus, Grafana, alert rules
├── benchmarks/           # committed speed and quality results
├── docs/                 # architecture, ADRs, roadmap, learning guide
└── .github/workflows/    # CI incl. end-to-end test on a real server
```

## License

[Apache-2.0](LICENSE)
