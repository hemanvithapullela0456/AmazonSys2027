# View ablation (two-sided gating; Hinglish + Devanagari)

Wrong irreversible decisions (unwanted + missed, %) at confirmation budgets 0/10/20%, and unwanted-only at 10%.

| model | views | H+M@0 | H+M@10% | H+M@20% | harm@10% | #views |
|---|---|---|---|---|---|---|
| qwen2.5-7b | raw | 37.2 | 34.4 | 30.0 | 23.9 | 1 |
| qwen2.5-7b | raw x orders | 37.8 | 32.8 | 28.9 | 10.0 | 4 |
| qwen2.5-7b | raw + restatements | 57.2 | 53.3 | 48.3 | 47.8 | 6 |
| qwen2.5-7b | raw + restatements x orders | 53.9 | 46.1 | 38.9 | 30.0 | 24 |
| llama3.1-8b | raw | 40.0 | 32.8 | 30.6 | 4.4 | 1 |
| llama3.1-8b | raw x orders | 40.0 | 32.2 | 29.4 | 3.9 | 4 |
| llama3.1-8b | raw + restatements | 42.2 | 37.2 | 33.3 | 10.6 | 6 |
| llama3.1-8b | raw + restatements x orders | 42.2 | 36.7 | 32.8 | 10.0 | 24 |
| gemma2-9b | raw | 39.4 | 35.6 | 31.1 | 10.0 | 1 |
| gemma2-9b | raw x orders | 38.9 | 33.9 | 28.9 | 10.0 | 4 |
| gemma2-9b | raw + restatements | 40.0 | 31.7 | 27.8 | 7.2 | 6 |
| gemma2-9b | raw + restatements x orders | 40.0 | 30.6 | 24.4 | 7.2 | 24 |
| qwen3-8b | raw | 55.0 | 51.1 | 44.4 | 41.7 | 1 |
| qwen3-8b | raw x orders | 52.2 | 43.3 | 33.9 | 22.2 | 4 |
| qwen3-8b | raw + restatements | 59.4 | 55.0 | 48.3 | 45.6 | 6 |
| qwen3-8b | raw + restatements x orders | 53.3 | 46.1 | 42.8 | 33.9 | 24 |

**Mean over models**

| views | H+M@0 | H+M@10% | H+M@20% | harm@10% |
|---|---|---|---|---|
| raw | 42.9 | 38.5 | 34.0 | 20.0 |
| raw x orders | 42.2 | 35.6 | 30.3 | 11.5 |
| raw + restatements | 49.7 | 44.3 | 39.4 | 27.8 |
| raw + restatements x orders | 47.4 | 39.9 | 34.7 | 20.3 |