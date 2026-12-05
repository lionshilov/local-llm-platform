**Hardware:** 12th Gen Intel(R) Core(TM) i5-12400F · 47.8 GB · NVIDIA GeForce RTX 3080 (10.0 GB) · Windows-11  
**Date:** 2026-12-05 15:11 UTC · llm-evals 0.1.0  
**Suites:** math (32 items, `ddc70523da80`), reasoning (28 items, `05feca3ac12c`), json (24 items, `089d27cbb9ee`), tools (30 items, `59d574a95816`), instructions (32 items, `99e30a81a268`)

| Backend | Label | Model | Server | Request settings |
|---|---|---|---|---|
| `qwen35-4b-q4km` | Qwen3.5-4B · GGUF Q4_K_M · thinking off | `qwen3.5-4b` | llama.cpp b13007-8f50b1db9 | max_tokens 1024, temperature 0, `{"chat_template_kwargs": {"enable_thinking": false}}` |
| `qwen35-0.8b-q4km` | Qwen3.5-0.8B · GGUF Q4_K_M · thinking off | `qwen3.5-0.8b` | llama.cpp b13007-8f50b1db9 | max_tokens 1024, temperature 0, `{"chat_template_kwargs": {"enable_thinking": false}}` |
| `qwen35-4b-q8` | Qwen3.5-4B · GGUF Q8_0 · thinking off | `qwen3.5-4b-q8` | llama.cpp b13007-8f50b1db9 | max_tokens 1024, temperature 0, `{"chat_template_kwargs": {"enable_thinking": false}}` |
| `qwen35-9b-q4km` | Qwen3.5-9B · GGUF Q4_K_M · thinking off | `qwen3.5-9b` | llama.cpp b13007-8f50b1db9 | max_tokens 1024, temperature 0, `{"chat_template_kwargs": {"enable_thinking": false}}` |
| `qwen35-35b-a3b-moe` | Qwen3.5-35B-A3B MoE · GGUF IQ4_XS · thinking off | `qwen3.5-35b-a3b` | llama.cpp b13007-8f50b1db9 | max_tokens 1024, temperature 0, `{"chat_template_kwargs": {"enable_thinking": false}}` |

### Accuracy

Pass rate with 95% Wilson interval. Request errors count as failures.

| Task | n | `qwen35-4b-q4km` | `qwen35-0.8b-q4km` | `qwen35-4b-q8` | `qwen35-9b-q4km` | `qwen35-35b-a3b-moe` |
|---|---:|---:|---:|---:|---:|---:|
| math | 32 | 100% (89–100) | 56% (39–72) | 97% (84–99) | 97% (84–99) | 100% (89–100) |
| reasoning | 28 | 100% (88–100) | 43% (27–61) | 96% (82–99) | 100% (88–100) | 100% (88–100) |
| json/prompted | 24 | 92% (74–98) | 46% (28–65) | 92% (74–98) | 92% (74–98) | 92% (74–98) |
| json/constrained | 24 | 92% (74–98) | 62% (43–79) | 92% (74–98) | 92% (74–98) | 92% (74–98) |
| tools | 30 | 100% (89–100) | 70% (52–83) | 100% (89–100) | 100% (89–100) | 100% (89–100) |
| instructions | 32 | 88% (72–95) | 53% (36–69) | 81% (65–91) | 88% (72–95) | 97% (84–99) |
| **Macro average** (6 shared tasks) |  | **95%** | **55%** | **93%** | **95%** | **97%** |

### Cost per item

Means per item. Latency is end-to-end at the run's concurrency, on a server that may
be shared: indicative only (llm-bench measures speed properly).

| Task | Backend | Latency s | Prompt tok | Completion tok | Errors |
|---|---|---:|---:|---:|---:|
| math | `qwen35-4b-q4km` | 5.2 | 88 | 470 | 0/32 |
| math | `qwen35-0.8b-q4km` | 3.2 | 88 | 492 | 0/32 |
| math | `qwen35-4b-q8` | 6.7 | 88 | 487 | 0/32 |
| math | `qwen35-9b-q4km` | 7.5 | 88 | 508 | 0/32 |
| math | `qwen35-35b-a3b-moe` | 40.7 | 88 | 484 | 0/32 |
| reasoning | `qwen35-4b-q4km` | 5.0 | 97 | 434 | 0/28 |
| reasoning | `qwen35-0.8b-q4km` | 3.1 | 97 | 493 | 0/28 |
| reasoning | `qwen35-4b-q8` | 6.1 | 97 | 442 | 0/28 |
| reasoning | `qwen35-9b-q4km` | 6.7 | 97 | 427 | 0/28 |
| reasoning | `qwen35-35b-a3b-moe` | 38.5 | 97 | 441 | 0/28 |
| json/prompted | `qwen35-4b-q4km` | 1.5 | 260 | 94 | 0/24 |
| json/prompted | `qwen35-0.8b-q4km` | 0.9 | 260 | 116 | 0/24 |
| json/prompted | `qwen35-4b-q8` | 1.7 | 260 | 96 | 0/24 |
| json/prompted | `qwen35-9b-q4km` | 1.9 | 260 | 93 | 0/24 |
| json/prompted | `qwen35-35b-a3b-moe` | 10.8 | 260 | 93 | 0/24 |
| json/constrained | `qwen35-4b-q4km` | 1.5 | 260 | 94 | 0/24 |
| json/constrained | `qwen35-0.8b-q4km` | 0.9 | 260 | 98 | 0/24 |
| json/constrained | `qwen35-4b-q8` | 1.7 | 260 | 96 | 0/24 |
| json/constrained | `qwen35-9b-q4km` | 1.9 | 260 | 93 | 0/24 |
| json/constrained | `qwen35-35b-a3b-moe` | 7.9 | 260 | 91 | 0/24 |
| tools | `qwen35-4b-q4km` | 1.1 | 1,496 | 52 | 0/30 |
| tools | `qwen35-0.8b-q4km` | 0.6 | 1,496 | 59 | 0/30 |
| tools | `qwen35-4b-q8` | 1.2 | 1,496 | 51 | 0/30 |
| tools | `qwen35-9b-q4km` | 1.2 | 1,496 | 46 | 0/30 |
| tools | `qwen35-35b-a3b-moe` | 5.7 | 1,496 | 46 | 0/30 |
| instructions | `qwen35-4b-q4km` | 1.4 | 54 | 101 | 0/32 |
| instructions | `qwen35-0.8b-q4km` | 1.6 | 54 | 181 | 0/32 |
| instructions | `qwen35-4b-q8` | 1.7 | 54 | 99 | 0/32 |
| instructions | `qwen35-9b-q4km` | 2.0 | 54 | 103 | 0/32 |
| instructions | `qwen35-35b-a3b-moe` | 8.4 | 54 | 94 | 0/32 |

### Paired comparison vs `qwen35-4b-q4km`

Same items, so only disagreements carry information: *wins* are items only this
backend passed, *losses* items only the baseline passed. p: two-sided exact McNemar.

| Task | Backend | Items | Δ | Wins | Losses | p |
|---|---|---:|---:|---:|---:|---:|
| math | `qwen35-0.8b-q4km` | 32 | -44 pp | 0 | 14 | 0.00012 |
| math | `qwen35-4b-q8` | 32 | -3 pp | 0 | 1 | 1 |
| math | `qwen35-9b-q4km` | 32 | -3 pp | 0 | 1 | 1 |
| math | `qwen35-35b-a3b-moe` | 32 | +0 pp | 0 | 0 | 1 |
| reasoning | `qwen35-0.8b-q4km` | 28 | -57 pp | 0 | 16 | 3.1e-05 |
| reasoning | `qwen35-4b-q8` | 28 | -4 pp | 0 | 1 | 1 |
| reasoning | `qwen35-9b-q4km` | 28 | +0 pp | 0 | 0 | 1 |
| reasoning | `qwen35-35b-a3b-moe` | 28 | +0 pp | 0 | 0 | 1 |
| json/prompted | `qwen35-0.8b-q4km` | 24 | -46 pp | 0 | 11 | 0.00098 |
| json/prompted | `qwen35-4b-q8` | 24 | +0 pp | 0 | 0 | 1 |
| json/prompted | `qwen35-9b-q4km` | 24 | +0 pp | 0 | 0 | 1 |
| json/prompted | `qwen35-35b-a3b-moe` | 24 | +0 pp | 1 | 1 | 1 |
| json/constrained | `qwen35-0.8b-q4km` | 24 | -29 pp | 0 | 7 | 0.016 |
| json/constrained | `qwen35-4b-q8` | 24 | +0 pp | 0 | 0 | 1 |
| json/constrained | `qwen35-9b-q4km` | 24 | +0 pp | 0 | 0 | 1 |
| json/constrained | `qwen35-35b-a3b-moe` | 24 | +0 pp | 1 | 1 | 1 |
| tools | `qwen35-0.8b-q4km` | 30 | -30 pp | 0 | 9 | 0.0039 |
| tools | `qwen35-4b-q8` | 30 | +0 pp | 0 | 0 | 1 |
| tools | `qwen35-9b-q4km` | 30 | +0 pp | 0 | 0 | 1 |
| tools | `qwen35-35b-a3b-moe` | 30 | +0 pp | 0 | 0 | 1 |
| instructions | `qwen35-0.8b-q4km` | 32 | -34 pp | 1 | 12 | 0.0034 |
| instructions | `qwen35-4b-q8` | 32 | -6 pp | 0 | 2 | 0.5 |
| instructions | `qwen35-9b-q4km` | 32 | +0 pp | 2 | 2 | 1 |
| instructions | `qwen35-35b-a3b-moe` | 32 | +9 pp | 4 | 1 | 0.38 |

### Sub-checks

`format`: answer given in the requested `Answer:` form. `decision`/`function`/
`arguments`: whether to call, which tool, what arguments. Instructions: per-type
pass counts (instruction-level accuracy).

| Task | Check | `qwen35-4b-q4km` | `qwen35-0.8b-q4km` | `qwen35-4b-q8` | `qwen35-9b-q4km` | `qwen35-35b-a3b-moe` |
|---|---|---:|---:|---:|---:|---:|
| math | format | 32/32 | 30/32 | 32/32 | 31/32 | 32/32 |
| reasoning | format | 28/28 | 23/28 | 27/28 | 28/28 | 28/28 |
| json/prompted | valid_json | 24/24 | 24/24 | 24/24 | 24/24 | 24/24 |
| json/prompted | schema_valid | 24/24 | 16/24 | 24/24 | 24/24 | 24/24 |
| json/prompted | values_correct | 21/23 | 10/23 | 21/23 | 21/23 | 21/23 |
| json/constrained | valid_json | 24/24 | 24/24 | 24/24 | 24/24 | 24/24 |
| json/constrained | schema_valid | 24/24 | 23/24 | 24/24 | 24/24 | 24/24 |
| json/constrained | values_correct | 21/23 | 14/23 | 21/23 | 21/23 | 21/23 |
| tools | decision | 30/30 | 26/30 | 30/30 | 30/30 | 30/30 |
| tools | function | 23/23 | 21/23 | 23/23 | 23/23 | 23/23 |
| tools | arguments | 23/23 | 16/23 | 23/23 | 23/23 | 23/23 |
| instructions | bullet_points | 3/4 | 3/4 | 3/4 | 3/4 | 4/4 |
| instructions | lowercase | 4/4 | 1/4 | 4/4 | 4/4 | 4/4 |
| instructions | max_words | 9/9 | 9/9 | 9/9 | 9/9 | 9/9 |
| instructions | no_commas | 6/6 | 4/6 | 6/6 | 6/6 | 6/6 |
| instructions | quoted | 3/3 | 2/3 | 3/3 | 3/3 | 3/3 |
| instructions | markdown_table | 2/3 | 0/3 | 2/3 | 3/3 | 3/3 |
| instructions | postscript | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 |
| instructions | keyword_count | 4/4 | 3/4 | 4/4 | 4/4 | 4/4 |
| instructions | ends_with | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| instructions | paragraphs | 3/3 | 2/3 | 2/3 | 2/3 | 2/3 |
| instructions | forbidden_words | 2/3 | 1/3 | 2/3 | 2/3 | 3/3 |
| instructions | title | 3/3 | 2/3 | 3/3 | 3/3 | 3/3 |
| instructions | placeholders | 3/3 | 2/3 | 3/3 | 3/3 | 3/3 |
| instructions | uppercase | 3/3 | 2/3 | 3/3 | 3/3 | 3/3 |
| instructions | numbered_list | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 |
| instructions | starts_with | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 |
| instructions | sections | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 |
| instructions | min_words | 3/3 | 2/3 | 3/3 | 3/3 | 3/3 |
| instructions | highlights | 2/3 | 3/3 | 1/3 | 2/3 | 3/3 |

### Failures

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

<details><summary><code>qwen35-0.8b-q4km</code> · math: 14 of 32 failed</summary>

| Item | Reason | Reply (excerpt) |
|---|---|---|
| `math-02` | expected 240, got 9 (from last_number) [hit max_tokens] | `To solve this problem, we need to analyze the relationship between the outbound and return trip times. ⏎ **Step 1: Define the variables and c … rectly. ⏎ Departure: 9:40. ⏎ Arrival: 13:15. ⏎ Difference: ⏎ $13:15 - 9:40$. ⏎ $13:15 - 9:` |
| `math-03` | expected 4, got 3 (from answer_line) | `To find the smallest number of buses needed, we need to determine the total number of students and the maximum capacity of a single bus. ⏎ ** … n 3 buses. ⏎ **Conclusion:** ⏎ The smallest number of buses needed is 3. ⏎ Answer: 3` |
| `math-06` | expected 64, got 29 (from answer_line) | `To find the area of the path, we can use the concept of subtracting the area of the garden from the total area of the rectangle. ⏎ **Step 1:  …  Path} = 216 \, \text{m}^2 - 187 \, \text{m}^2 = 29 \, \text{m}^2 $$ ⏎ Answer: 29` |

…and 11 more in the JSON file.

</details>

<details><summary><code>qwen35-0.8b-q4km</code> · reasoning: 16 of 28 failed</summary>

| Item | Reason | Reply (excerpt) |
|---|---|---|
| `reasoning-01` | expected C, got B | `Let's break down the race order step by step based on the clues provided: ⏎ 1.  **Identify the runners**: Ada, Bo, Cy, Di, Ed. ⏎ 2.  **Analyze  … uence is: Bo, Cy, Di, Ada, Ed. ⏎ The runner who finished second is Cy. ⏎ Answer: B` |
| `reasoning-02` | expected D, got B | `Let's break down the logical statements based on the premises provided: ⏎ 1.  **Premise 1**: "All glimps are frabs." ⏎ *   This means: Ever … ** ⏎ The only statement that must be true is that no glimpses are blue. ⏎ Answer: B` |
| `reasoning-03` | expected A, got C | `Let's analyze the statements step by step using logical deduction. ⏎ **1. Analyze Ana's statement:** ⏎ Ana says: "Ben is a knave." ⏎ *   If Ana i … na is a knave and Ben is a knight. (True) ⏎ D) Both are knaves. (False) ⏎ Answer: C` |

…and 13 more in the JSON file.

</details>

<details><summary><code>qwen35-0.8b-q4km</code> · json/prompted: 13 of 24 failed</summary>

| Item | Reason | Reply (excerpt) |
|---|---|---|
| `json-02` | schema violation at /: 'items' is a required property (+2 more) | `{"type":"object","properties":{"items":[{"name":"USB-C cable","quantity":3,"unit_price":9.99},{"name":"laptop stand","quantity":1,"unit_pric … 2.0}],"total":148.49},"required":["items","total"],"additionalProperties":false}` |
| `json-04` | /sentiment: expected 'mixed', got 'negative' | `{"sentiment":"negative","pros":["Battery life is fantastic"],"cons":["Speakers sound tinny","Gets uncomfortably hot when gaming"]}` |
| `json-07` | schema violation at /: 'title' is a required property (+3 more) | `{"type":"object","properties":{"title":{"type":"string"},"servings":{"type":"integer"},"ingredients":[{"name":"Pancakes","quantity":200,"uni … "}]},"required":["title","servings","ingredients"],"additionalProperties":false}` |

…and 10 more in the JSON file.

</details>

<details><summary><code>qwen35-0.8b-q4km</code> · json/constrained: 9 of 24 failed</summary>

| Item | Reason | Reply (excerpt) |
|---|---|---|
| `json-02` | /total: expected 88.47, got 146.49 | `{"items":[{"name":"USB-C cable","quantity":3,"unit_price":9.99},{"name":"laptop stand","quantity":1,"unit_price":34.5},{"name":"HDMI adapter","quantity":2,"unit_price":12.0}],"total":146.49}` |
| `json-04` | /sentiment: expected 'mixed', got 'negative' | `{"sentiment":"negative","pros":["Battery life is fantastic"],"cons":["Speakers sound tinny","Gets uncomfortably hot when gaming"]}` |
| `json-10` | /overdue: expected 2 element(s), got 1 | `{"overdue":["Pay invoice"],"count":1}` |

…and 6 more in the JSON file.

</details>

<details><summary><code>qwen35-0.8b-q4km</code> · tools: 9 of 30 failed</summary>

| Item | Reason | Reply (excerpt) |
|---|---|---|
| `tools-03` | get_weather: /date: expected '2025-03-05', got '2025-03-04' | `get_weather({"city":"Tokyo","date":"2025-03-04","unit":"fahrenheit"})` |
| `tools-06` | create_event: /date: expected '2025-03-05', got '2025-03-04' | `create_event({"title":"Budget review","date":"2025-03-04","start_time":"14:30","duration_minutes":45})` |
| `tools-07` | create_event: /title: expected 'Dentist', got 'Dentist appointment' | `create_event({"title":"Dentist appointment","date":"2025-03-04","start_time":"09:00","duration_minutes":60})` |

…and 6 more in the JSON file.

</details>

<details><summary><code>qwen35-0.8b-q4km</code> · instructions: 15 of 32 failed</summary>

| Item | Reason | Reply (excerpt) |
|---|---|---|
| `if-01` | lowercase: 4 capital letter(s), e.g. 'S' | `- Set a strict, non-negotiable start time that you cannot miss. ⏎ - Create a dedicated workspace with a comfortable chair and a distraction-fr … m. ⏎ - Schedule short, focused breaks every 30 minutes to maintain mental clarity.` |
| `if-02` | quoted: not wrapped in double quotes | `A hash table is a data structure that stores keys and values by using a hash function to map keys to indices.` |
| `if-03` | markdown_table: 4 columns, expected 3 | `\| Feature \| Python \| JavaScript \| Go \| ⏎ \| :--- \| :--- \| :--- \| :--- \| ⏎ \| **Primary Use Case** \| Web development, data science, and scripting \| … o excels in performance and concurrency, making it ideal for systems developers.` |

…and 12 more in the JSON file.

</details>

<details><summary><code>qwen35-4b-q8</code> · math: 1 of 32 failed</summary>

| Item | Reason | Reply (excerpt) |
|---|---|---|
| `math-16` | expected 32, got 29 (from answer_line) | `To find out how many minutes after 10:00 the job finishes, we need to break the problem down into two parts: the time taken to print the fir … s. ⏎ Since the job started at 10:00, it will finish 29 minutes later. ⏎ Answer: 29` |

</details>

<details><summary><code>qwen35-4b-q8</code> · reasoning: 1 of 28 failed</summary>

| Item | Reason | Reply (excerpt) |
|---|---|---|
| `reasoning-13` | no answer letter in the reply [hit max_tokens] | `To solve this logic puzzle, let's break down the information step by step. ⏎ **1. Understand the Constraints:** ⏎ *   There are three boxes: "A … must contain the last remaining option: **Mixed**. ⏎ **4. Final Verification:** ⏎ *` |

</details>

<details><summary><code>qwen35-4b-q8</code> · json/prompted: 2 of 24 failed</summary>

| Item | Reason | Reply (excerpt) |
|---|---|---|
| `json-02` | /total: expected 88.47, got 104.97 | `{"items":[{"name":"USB-C cable","quantity":3,"unit_price":9.99},{"name":"laptop stand","quantity":1,"unit_price":34.5},{"name":"HDMI adapter","quantity":2,"unit_price":12.0}],"total":104.97}` |
| `json-12` | /windows: expected 2 element(s), got 1 | `{"windows":[{"start":"10:00","end":"11:00"}]}` |

</details>

<details><summary><code>qwen35-4b-q8</code> · json/constrained: 2 of 24 failed</summary>

| Item | Reason | Reply (excerpt) |
|---|---|---|
| `json-02` | /total: expected 88.47, got 104.97 | `{"items":[{"name":"USB-C cable","quantity":3,"unit_price":9.99},{"name":"laptop stand","quantity":1,"unit_price":34.5},{"name":"HDMI adapter","quantity":2,"unit_price":12.0}],"total":104.97}` |
| `json-12` | /windows: expected 2 element(s), got 1 | `{"windows":[{"start":"10:00","end":"11:00"}]}` |

</details>

<details><summary><code>qwen35-4b-q8</code> · instructions: 6 of 32 failed</summary>

| Item | Reason | Reply (excerpt) |
|---|---|---|
| `if-05` | forbidden_words: used forbidden word(s): rain | `The water cycle begins when the sun warms oceans, lakes, and rivers, causing liquid water to turn into invisible vapor that rises high into  … ecycled, maintaining the balance of life on our planet without ever running out.` |
| `if-11` | highlights: 1 highlighted part(s), expected at least 2 | `Try making a quick **spinach and feta quinoa bowl** topped with roasted cherry tomatoes and a lemon-tahini dressing. This dish is packed with nutrients and ready in under 20 minutes. Enjoy your meal!` |
| `if-16` | markdown_table: 3 data rows, expected 4 | `<<Trains vs. Planes for 500 km>> ⏎ \| Factor \| Train \| Plane \| ⏎ \| :--- \| :--- \| :--- \| ⏎ \| Travel Time \| Approximately 6–8 hours \| Approximately  … ience \| Scenic views, more time to relax \| Faster but less time to move around \|` |

…and 3 more in the JSON file.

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
