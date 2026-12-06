**Hardware:** 12th Gen Intel(R) Core(TM) i5-12400F · 47.8 GB · NVIDIA GeForce RTX 3080 (10.0 GB) · Windows-11  
**Date:** 2026-12-05 15:13 UTC · llm-evals 0.1.0  
**Suites:** math (32 items, `ddc70523da80`), reasoning (28 items, `05feca3ac12c`), json (24 items, `089d27cbb9ee`), tools (30 items, `59d574a95816`), instructions (32 items, `99e30a81a268`)

| Backend | Label | Model | Server | Request settings |
|---|---|---|---|---|
| `qwen35-35b-a3b-moe` | Qwen3.5-35B-A3B MoE · GGUF IQ4_XS · thinking off | `qwen3.5-35b-a3b` | llama.cpp b13007-8f50b1db9 | max_tokens 1024, temperature 0, `{"chat_template_kwargs": {"enable_thinking": false}}` |
| `qwen35-4b-q4km` | Qwen3.5-4B · GGUF Q4_K_M · thinking off | `qwen3.5-4b` | llama.cpp b13007-8f50b1db9 | max_tokens 1024, temperature 0, `{"chat_template_kwargs": {"enable_thinking": false}}` |
| `qwen35-9b-q4km` | Qwen3.5-9B · GGUF Q4_K_M · thinking off | `qwen3.5-9b` | llama.cpp b13007-8f50b1db9 | max_tokens 1024, temperature 0, `{"chat_template_kwargs": {"enable_thinking": false}}` |
| `qwen4-35b-a3b-moe` | Qwen4-35B-A3B MoE · GGUF IQ4_XS · thinking off | `qwen4-35b-a3b` | llama.cpp b13024-2ed8d0971 | max_tokens 1024, temperature 0, `{"chat_template_kwargs": {"enable_thinking": false}}` |

### Accuracy

Pass rate with 95% Wilson interval. Request errors count as failures.

| Task | n | `qwen35-35b-a3b-moe` | `qwen35-4b-q4km` | `qwen35-9b-q4km` | `qwen4-35b-a3b-moe` |
|---|---:|---:|---:|---:|---:|
| math | 32 | 100% (89–100) | 100% (89–100) | 97% (84–99) | 100% (89–100) |
| reasoning | 28 | 100% (88–100) | 100% (88–100) | 100% (88–100) | 100% (88–100) |
| json/prompted | 24 | 92% (74–98) | 92% (74–98) | 92% (74–98) | 96% (80–99) |
| json/constrained | 24 | 92% (74–98) | 92% (74–98) | 92% (74–98) | 96% (80–99) |
| tools | 30 | 100% (89–100) | 100% (89–100) | 100% (89–100) | 97% (83–99) |
| instructions | 32 | 97% (84–99) | 88% (72–95) | 88% (72–95) | 91% (76–97) |
| **Macro average** (6 shared tasks) |  | **97%** | **95%** | **95%** | **96%** |

### Cost per item

Means per item. Latency is end-to-end at the run's concurrency, on a server that may
be shared: indicative only (llm-bench measures speed properly).

| Task | Backend | Latency s | Prompt tok | Completion tok | Errors |
|---|---|---:|---:|---:|---:|
| math | `qwen35-35b-a3b-moe` | 40.7 | 88 | 484 | 0/32 |
| math | `qwen35-4b-q4km` | 5.2 | 88 | 470 | 0/32 |
| math | `qwen35-9b-q4km` | 7.5 | 88 | 508 | 0/32 |
| math | `qwen4-35b-a3b-moe` | 15.8 | 99 | 338 | 0/32 |
| reasoning | `qwen35-35b-a3b-moe` | 38.5 | 97 | 441 | 0/28 |
| reasoning | `qwen35-4b-q4km` | 5.0 | 97 | 434 | 0/28 |
| reasoning | `qwen35-9b-q4km` | 6.7 | 97 | 427 | 0/28 |
| reasoning | `qwen4-35b-a3b-moe` | 13.1 | 108 | 236 | 0/28 |
| json/prompted | `qwen35-35b-a3b-moe` | 10.8 | 260 | 93 | 0/24 |
| json/prompted | `qwen35-4b-q4km` | 1.5 | 260 | 94 | 0/24 |
| json/prompted | `qwen35-9b-q4km` | 1.9 | 260 | 93 | 0/24 |
| json/prompted | `qwen4-35b-a3b-moe` | 7.1 | 272 | 99 | 0/24 |
| json/constrained | `qwen35-35b-a3b-moe` | 7.9 | 260 | 91 | 0/24 |
| json/constrained | `qwen35-4b-q4km` | 1.5 | 260 | 94 | 0/24 |
| json/constrained | `qwen35-9b-q4km` | 1.9 | 260 | 93 | 0/24 |
| json/constrained | `qwen4-35b-a3b-moe` | 5.2 | 272 | 80 | 0/24 |
| tools | `qwen35-35b-a3b-moe` | 5.7 | 1,496 | 46 | 0/30 |
| tools | `qwen35-4b-q4km` | 1.1 | 1,496 | 52 | 0/30 |
| tools | `qwen35-9b-q4km` | 1.2 | 1,496 | 46 | 0/30 |
| tools | `qwen4-35b-a3b-moe` | 4.3 | 1,397 | 58 | 0/30 |
| instructions | `qwen35-35b-a3b-moe` | 8.4 | 54 | 94 | 0/32 |
| instructions | `qwen35-4b-q4km` | 1.4 | 54 | 101 | 0/32 |
| instructions | `qwen35-9b-q4km` | 2.0 | 54 | 103 | 0/32 |
| instructions | `qwen4-35b-a3b-moe` | 7.8 | 65 | 172 | 0/32 |

### Paired comparison vs `qwen35-35b-a3b-moe`

Same items, so only disagreements carry information: *wins* are items only this
backend passed, *losses* items only the baseline passed. p: two-sided exact McNemar.

| Task | Backend | Items | Δ | Wins | Losses | p |
|---|---|---:|---:|---:|---:|---:|
| math | `qwen35-4b-q4km` | 32 | +0 pp | 0 | 0 | 1 |
| math | `qwen35-9b-q4km` | 32 | -3 pp | 0 | 1 | 1 |
| math | `qwen4-35b-a3b-moe` | 32 | +0 pp | 0 | 0 | 1 |
| reasoning | `qwen35-4b-q4km` | 28 | +0 pp | 0 | 0 | 1 |
| reasoning | `qwen35-9b-q4km` | 28 | +0 pp | 0 | 0 | 1 |
| reasoning | `qwen4-35b-a3b-moe` | 28 | +0 pp | 0 | 0 | 1 |
| json/prompted | `qwen35-4b-q4km` | 24 | +0 pp | 1 | 1 | 1 |
| json/prompted | `qwen35-9b-q4km` | 24 | +0 pp | 1 | 1 | 1 |
| json/prompted | `qwen4-35b-a3b-moe` | 24 | +4 pp | 1 | 0 | 1 |
| json/constrained | `qwen35-4b-q4km` | 24 | +0 pp | 1 | 1 | 1 |
| json/constrained | `qwen35-9b-q4km` | 24 | +0 pp | 1 | 1 | 1 |
| json/constrained | `qwen4-35b-a3b-moe` | 24 | +4 pp | 1 | 0 | 1 |
| tools | `qwen35-4b-q4km` | 30 | +0 pp | 0 | 0 | 1 |
| tools | `qwen35-9b-q4km` | 30 | +0 pp | 0 | 0 | 1 |
| tools | `qwen4-35b-a3b-moe` | 30 | -3 pp | 0 | 1 | 1 |
| instructions | `qwen35-4b-q4km` | 32 | -9 pp | 1 | 4 | 0.38 |
| instructions | `qwen35-9b-q4km` | 32 | -9 pp | 0 | 3 | 0.25 |
| instructions | `qwen4-35b-a3b-moe` | 32 | -6 pp | 0 | 2 | 0.5 |

### Sub-checks

`format`: answer given in the requested `Answer:` form. `decision`/`function`/
`arguments`: whether to call, which tool, what arguments. Instructions: per-type
pass counts (instruction-level accuracy).

| Task | Check | `qwen35-35b-a3b-moe` | `qwen35-4b-q4km` | `qwen35-9b-q4km` | `qwen4-35b-a3b-moe` |
|---|---|---:|---:|---:|---:|
| math | format | 32/32 | 32/32 | 31/32 | 32/32 |
| reasoning | format | 28/28 | 28/28 | 28/28 | 27/28 |
| json/prompted | valid_json | 24/24 | 24/24 | 24/24 | 24/24 |
| json/prompted | schema_valid | 24/24 | 24/24 | 24/24 | 24/24 |
| json/prompted | values_correct | 21/23 | 21/23 | 21/23 | 22/23 |
| json/constrained | valid_json | 24/24 | 24/24 | 24/24 | 24/24 |
| json/constrained | schema_valid | 24/24 | 24/24 | 24/24 | 24/24 |
| json/constrained | values_correct | 21/23 | 21/23 | 21/23 | 22/23 |
| tools | decision | 30/30 | 30/30 | 30/30 | 29/30 |
| tools | function | 23/23 | 23/23 | 23/23 | 22/23 |
| tools | arguments | 23/23 | 23/23 | 23/23 | 22/23 |
| instructions | bullet_points | 4/4 | 3/4 | 3/4 | 4/4 |
| instructions | lowercase | 4/4 | 4/4 | 4/4 | 4/4 |
| instructions | max_words | 9/9 | 9/9 | 9/9 | 9/9 |
| instructions | no_commas | 6/6 | 6/6 | 6/6 | 6/6 |
| instructions | quoted | 3/3 | 3/3 | 3/3 | 3/3 |
| instructions | markdown_table | 3/3 | 2/3 | 3/3 | 1/3 |
| instructions | postscript | 3/3 | 3/3 | 3/3 | 3/3 |
| instructions | keyword_count | 4/4 | 4/4 | 4/4 | 4/4 |
| instructions | ends_with | 5/5 | 5/5 | 5/5 | 5/5 |
| instructions | paragraphs | 2/3 | 3/3 | 2/3 | 2/3 |
| instructions | forbidden_words | 3/3 | 2/3 | 2/3 | 3/3 |
| instructions | title | 3/3 | 3/3 | 3/3 | 3/3 |
| instructions | placeholders | 3/3 | 3/3 | 3/3 | 3/3 |
| instructions | uppercase | 3/3 | 3/3 | 3/3 | 3/3 |
| instructions | numbered_list | 3/3 | 3/3 | 3/3 | 3/3 |
| instructions | starts_with | 3/3 | 3/3 | 3/3 | 3/3 |
| instructions | sections | 3/3 | 3/3 | 3/3 | 3/3 |
| instructions | min_words | 3/3 | 3/3 | 3/3 | 3/3 |
| instructions | highlights | 3/3 | 2/3 | 2/3 | 3/3 |

### Failures

<details><summary><code>qwen35-35b-a3b-moe</code> · json/prompted: 2 of 24 failed</summary>

| Item | Reason | Reply (excerpt) |
|---|---|---|
| `json-02` | /total: expected 88.47, got 78.47 | `{"items":[{"name":"USB-C cable","quantity":3,"unit_price":9.99},{"name":"laptop stand","quantity":1,"unit_price":34.5},{"name":"HDMI adapter","quantity":2,"unit_price":12.0}],"total":78.47}` |
| `json-13` | /parameters/2/required: expected False, got True | `{"name":"add_tax","parameters":[{"name":"price","annotation":"float","required":true},{"name":"rate","annotation":"float","required":false}, … und_to","annotation":"int \| None","required":true}],"return_annotation":"float"}` |

</details>

<details><summary><code>qwen35-35b-a3b-moe</code> · json/constrained: 2 of 24 failed</summary>

| Item | Reason | Reply (excerpt) |
|---|---|---|
| `json-02` | /total: expected 88.47, got 78.47 | `{"items":[{"name":"USB-C cable","quantity":3,"unit_price":9.99},{"name":"laptop stand","quantity":1,"unit_price":34.5},{"name":"HDMI adapter","quantity":2,"unit_price":12.0}],"total":78.47}` |
| `json-13` | /parameters/2/required: expected False, got True | `{"name":"add_tax","parameters":[{"name":"price","annotation":"float","required":true},{"name":"rate","annotation":"float","required":false}, … und_to","annotation":"int \| None","required":true}],"return_annotation":"float"}` |

</details>

<details><summary><code>qwen35-35b-a3b-moe</code> · instructions: 1 of 32 failed</summary>

| Item | Reason | Reply (excerpt) |
|---|---|---|
| `if-31` | paragraphs: 4 paragraphs, expected 3 | `Subject: Invitation to Discuss [Project Name] ⏎ You are cordially invited to join us for a strategic meeting focused on [Project Name], where … ther information, please do not hesitate to reach out to the organizer directly.` |

</details>

<details><summary><code>qwen35-4b-q4km</code> · json/prompted: 2 of 24 failed</summary>

| Item | Reason | Reply (excerpt) |
|---|---|---|
| `json-02` | /total: expected 88.47, got 104.97 | `{"items":[{"name":"USB-C cable","quantity":3,"unit_price":9.99},{"name":"laptop stand","quantity":1,"unit_price":34.5},{"name":"HDMI adapter","quantity":2,"unit_price":12.0}],"total":104.97}` |
| `json-12` | /windows: expected 2 element(s), got 1 | `{"windows":[{"start":"10:00","end":"11:00"}]}` |

</details>

<details><summary><code>qwen35-4b-q4km</code> · json/constrained: 2 of 24 failed</summary>

| Item | Reason | Reply (excerpt) |
|---|---|---|
| `json-02` | /total: expected 88.47, got 104.97 | `{"items":[{"name":"USB-C cable","quantity":3,"unit_price":9.99},{"name":"laptop stand","quantity":1,"unit_price":34.5},{"name":"HDMI adapter","quantity":2,"unit_price":12.0}],"total":104.97}` |
| `json-12` | /windows: expected 2 element(s), got 1 | `{"windows":[{"start":"10:00","end":"11:00"}]}` |

</details>

<details><summary><code>qwen35-4b-q4km</code> · instructions: 4 of 32 failed</summary>

| Item | Reason | Reply (excerpt) |
|---|---|---|
| `if-05` | forbidden_words: used forbidden word(s): rain | `The journey of water begins when the sun warms the Earth's surface, causing oceans, lakes, and rivers to heat up. This thermal energy turns  … ntial liquid resource needed for ecosystems to thrive and for humans to survive.` |
| `if-16` | markdown_table: 3 data rows, expected 4 | `<<Trains vs Planes for 500 km>> ⏎ \| Factor \| Train \| Plane \| ⏎ \| :--- \| :--- \| :--- \| ⏎ \| Travel Time \| Approximately 5–6 hours \| Approximately 1 … more space, no security lines \| Faster but cramped, strict security procedures \|` |
| `if-20` | highlights: 0 highlighted part(s), expected at least 3 | `SECTION 1 Focus on preparation and research before the interview begins. You should thoroughly investigate the company's mission, recent new … n 24 hours to reinforce your key points and leave a lasting positive impression.` |

…and 1 more in the JSON file.

</details>

<details><summary><code>qwen35-9b-q4km</code> · math: 1 of 32 failed</summary>

| Item | Reason | Reply (excerpt) |
|---|---|---|
| `math-26` | expected 18, got 14 (from last_number) [hit max_tokens] | `To solve this problem, we need to track the snail's position at the end of each day and each night until it reaches or exceeds the top of th …  - 2 = 11$ m. ⏎ 13. **Day 12:** ⏎ *   Climbs $3$ m. Position = $11 + 3 = 14$ m.` |

</details>

<details><summary><code>qwen35-9b-q4km</code> · json/prompted: 2 of 24 failed</summary>

| Item | Reason | Reply (excerpt) |
|---|---|---|
| `json-02` | /total: expected 88.47, got 84.98 | `{"items":[{"name":"USB-C cable","quantity":3,"unit_price":9.99},{"name":"laptop stand","quantity":1,"unit_price":34.5},{"name":"HDMI adapter","quantity":2,"unit_price":12.0}],"total":84.98}` |
| `json-12` | /windows: expected 2 element(s), got 1 | `{"windows":[{"start":"10:00","end":"11:00"}]}` |

</details>

<details><summary><code>qwen35-9b-q4km</code> · json/constrained: 2 of 24 failed</summary>

| Item | Reason | Reply (excerpt) |
|---|---|---|
| `json-02` | /total: expected 88.47, got 84.98 | `{"items":[{"name":"USB-C cable","quantity":3,"unit_price":9.99},{"name":"laptop stand","quantity":1,"unit_price":34.5},{"name":"HDMI adapter","quantity":2,"unit_price":12.0}],"total":84.98}` |
| `json-12` | /windows: expected 2 element(s), got 1 | `{"windows":[{"start":"10:00","end":"11:00"}]}` |

</details>

<details><summary><code>qwen35-9b-q4km</code> · instructions: 4 of 32 failed</summary>

| Item | Reason | Reply (excerpt) |
|---|---|---|
| `if-20` | highlights: 2 highlighted part(s), expected at least 3 | `SECTION 1 ⏎ Before the interview, focus on thorough preparation by researching the company's mission and recent news to demonstrate genuine in … aluable learning opportunity to *refine your approach* for future opportunities.` |
| `if-26` | forbidden_words: used forbidden word(s): dark | `<<The Keeper's Watch>> ⏎ The brass lantern swung gently against the rhythmic creak of the iron gallery, casting a warm, amber glow that fough … ht burning steady, a beacon of hope for any soul lost in the vast, rolling dark.` |
| `if-30` | bullet_points: 12 bullet points, expected 6 | `SECTION 1 ⏎ - Working from home eliminates daily commuting, saving time and reducing transportation costs. ⏎ - Employees often report higher job … e to monitor performance and provide timely feedback without direct observation.` |

…and 1 more in the JSON file.

</details>

<details><summary><code>qwen4-35b-a3b-moe</code> · json/prompted: 1 of 24 failed</summary>

| Item | Reason | Reply (excerpt) |
|---|---|---|
| `json-02` | /total: expected 88.47, got 76.47 | `{"items":[{"name":"USB-C cable","quantity":3,"unit_price":9.99},{"name":"laptop stand","quantity":1,"unit_price":34.5},{"name":"HDMI adapter","quantity":2,"unit_price":12.0}],"total":76.47}` |

</details>

<details><summary><code>qwen4-35b-a3b-moe</code> · json/constrained: 1 of 24 failed</summary>

| Item | Reason | Reply (excerpt) |
|---|---|---|
| `json-02` | /total: expected 88.47, got 76.47 | `{"items":[{"name":"USB-C cable","quantity":3,"unit_price":9.99},{"name":"laptop stand","quantity":1,"unit_price":34.5},{"name":"HDMI adapter","quantity":2,"unit_price":12.0}],"total":76.47}` |

</details>

<details><summary><code>qwen4-35b-a3b-moe</code> · tools: 1 of 30 failed</summary>

| Item | Reason | Reply (excerpt) |
|---|---|---|
| `tools-16` | expected translate_text, got a text answer | `# German Translation ⏎ **"Wo ist der Bahnhof?"** ⏎ This is the standard way to ask "Where is the train station?" in German. It's a useful phrase for travelers visiting German-speaking countries! 🚂` |

</details>

<details><summary><code>qwen4-35b-a3b-moe</code> · instructions: 3 of 32 failed</summary>

| Item | Reason | Reply (excerpt) |
|---|---|---|
| `if-03` | markdown_table: 4 columns, expected 3 | `# Python vs JavaScript vs Go as a First Programming Language ⏎ \| Criterion \| Python \| JavaScript \| Go \| ⏎ \|---\|---\|---\|---\| ⏎ \| **Ease of Learnin … ill argue Python offers the smoothest overall on-ramp into programming thinking.` |
| `if-27` | markdown_table: 0 Markdown tables, expected 1 | `\| category \| items \| ⏎ \| shelter and sleep \| tent, sleeping bag, inflatable pillow, ground tarp \| ⏎ \| clothing and footwear \| rain jacket, wool  … nal and comfort \| sunscreen, bug repellent, toothbrush, camp chair, trash bags \|` |
| `if-31` | paragraphs: 5 paragraphs, expected 3 | `Subject: Invitation to [Meeting Topic] on [Date] ⏎ Dear [Recipient Name], I hope this message finds you well. You are cordially invited to at … your time, and we hope to see you there. ⏎ Warm regards, ⏎ [Your Name] ⏎ [Your Title]` |

</details>
