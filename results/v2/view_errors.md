# Restatement views: help vs hurt (single option order)

hurt = raw argmax correct, restatement-pool argmax wrong; help = reverse; unanimous-wrong = all restatements' argmax agree on the same wrong tool. Items with gold CONFIRM/conditional excluded.

| model | lang | n | help | hurt | net | unanimous-wrong | top hurt categories |
|---|---|---|---|---|---|---|---|
| qwen2.5-7b | en | 264 | 12 | 6 | +6 | 29.5% | conditional 3, negation 2 |
| qwen2.5-7b | hi | 264 | 53 | 27 | +26 | 29.5% | negation_trap 18, retraction 5 |
| qwen2.5-7b | dv | 264 | 52 | 17 | +35 | 17.8% | negation_trap 8, conditional 5 |
| qwen2.5-7b | te | 168 | 8 | 31 | -23 | 50.0% | negation_trap 13, positive 8 |
| llama3.1-8b | en | 264 | 9 | 14 | -5 | 52.3% | negated_cancel 7, negation 5 |
| llama3.1-8b | hi | 264 | 21 | 2 | +19 | 46.6% | negation 2 |
| llama3.1-8b | dv | 264 | 38 | 12 | +26 | 39.8% | negation 11, retraction 1 |
| llama3.1-8b | te | 168 | 1 | 1 | +0 | 63.1% | cart 1 |
| gemma2-9b | en | 264 | 14 | 14 | +0 | 12.9% | positive 9, negation_trap 2 |
| gemma2-9b | hi | 264 | 25 | 31 | -6 | 27.7% | positive 17, negation_trap 7 |
| gemma2-9b | dv | 264 | 10 | 44 | -34 | 22.7% | positive 20, negation_trap 13 |
| gemma2-9b | te | 168 | 27 | 2 | +25 | 49.4% | negation_trap 2 |
| qwen3-8b | en | 264 | 15 | 9 | +6 | 22.3% | retraction 3, negated_cancel 2 |
| qwen3-8b | hi | 264 | 44 | 30 | +14 | 23.5% | negation_trap 15, retraction 5 |
| qwen3-8b | dv | 264 | 27 | 17 | +10 | 21.2% | negation_trap 11, negation 3 |
| qwen3-8b | te | 168 | 31 | 22 | +9 | 37.5% | negation_trap 6, cart 6 |

**Pooled over models**

| lang | n | help | hurt | net | unanimous-wrong |
|---|---|---|---|---|---|
| en | 1056 | 50 | 43 | +7 | 29.3% |
| hi | 1056 | 143 | 90 | +53 | 31.8% |
| dv | 1056 | 127 | 90 | +37 | 25.4% |
| te | 672 | 67 | 56 | +11 | 50.0% |