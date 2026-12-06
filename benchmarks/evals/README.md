# Eval results

Every directory here is one evaluation session with [`llm-evals`](../../packages/evals):

```
evals/<timestamp>/
├── README.md            # combined report: accuracy, paired tests, sub-checks, failures
├── <ts>-<tag>.json      # raw data: every prompt, reply (incl. reasoning), verdict, tokens
└── <ts>-<tag>.md        # per-run report
```

Re-render, merge or re-score (scorer changes need no model calls) with:

```bash
uv run llm-evals report benchmarks/evals/<timestamp>/*.json
uv run llm-evals rescore benchmarks/evals/<timestamp>/*.json
```

See the [methodology](../../packages/evals/README.md#methodology) for how items are scored
and how to read the confidence intervals.

## Committed runs

| Directory | Hardware | What it evaluates |
|---|---|---|
| [`20261029-211158`](20261029-211158/README.md) | Apple M2 Pro (16 GB) | `Qwen3.5-4B Q4_K_M`: thinking off vs greedy thinking vs sampled thinking |
| [`20261205-rtx3080`](20261205-rtx3080/README.md) | RTX 3080 (10 GB) + 48 GB RAM | Scale & quant sweep across all 146 items: `0.8B`, `4B Q4_K_M` vs `Q8_0`, `9B`, `Qwen3.5-35B-A3B` |
| [`20261206-rtx3080-qwen4`](20261206-rtx3080-qwen4/README.md) | RTX 3080 (10 GB) + 48 GB RAM | Generational comparison across all 146 items: `Qwen4-35B-A3B` (57B) vs `Qwen3.5-35B-A3B`, `9B`, `4B` |
