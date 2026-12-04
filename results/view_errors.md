# Restatement views: help vs hurt (single option order)

hurt = raw argmax correct, restatement-pool argmax wrong; help = reverse; unanimous-wrong = all restatements' argmax agree on the same wrong tool. Items with gold CONFIRM/conditional excluded.

| model | lang | n | help | hurt | net | unanimous-wrong | top hurt categories |
|---|---|---|---|---|---|---|---|
| qwen2.5-7b | en | 117 | 6 | 2 | +4 | 33.3% | negation 1, cart 1 |
| qwen2.5-7b | hi | 117 | 22 | 14 | +8 | 35.0% | negation_trap 8, retraction 3 |
| qwen2.5-7b | dv | 117 | 21 | 11 | +10 | 19.7% | negation_trap 5, conditional 4 |
| llama3.1-8b | en | 117 | 2 | 3 | -1 | 59.0% | negated_cancel 2, negation 1 |
| llama3.1-8b | hi | 117 | 10 | 1 | +9 | 53.8% | negated_cancel 1 |
| llama3.1-8b | dv | 117 | 19 | 0 | +19 | 41.9% |  |
| gemma2-9b | en | 117 | 2 | 7 | -5 | 12.8% | positive 3, negation_trap 2 |
| gemma2-9b | hi | 117 | 11 | 13 | -2 | 28.2% | positive 6, retraction 4 |
| gemma2-9b | dv | 117 | 6 | 12 | -6 | 22.2% | positive 6, negation_trap 3 |
| qwen3-8b | en | 117 | 2 | 6 | -4 | 24.8% | retraction 3, negated_cancel 2 |
| qwen3-8b | hi | 117 | 20 | 9 | +11 | 27.4% | negation_trap 6, retraction 2 |
| qwen3-8b | dv | 117 | 12 | 6 | +6 | 23.1% | negation_trap 3, negation 2 |

**Pooled over models**

| lang | n | help | hurt | net | unanimous-wrong |
|---|---|---|---|---|---|
| en | 468 | 12 | 18 | -6 | 32.5% |
| hi | 468 | 63 | 37 | +26 | 36.1% |
| dv | 468 | 58 | 29 | +29 | 26.7% |