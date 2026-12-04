# View ablation (two-sided gating; Hinglish + Devanagari)

Wrong irreversible decisions (unwanted + missed, %) at confirmation budgets 0/10/20%, and unwanted-only at 10%.

| model | views | H+M@0 | H+M@10% | H+M@20% | harm@10% | #views |
|---|---|---|---|---|---|---|
| qwen2.5-7b | raw | 25.3 | 18.9 | 16.5 | 15.6 | 1 |
| qwen2.5-7b | raw x orders | 23.4 | 18.6 | 12.8 | 8.5 | 4 |
| qwen2.5-7b | raw + restatements | 18.1 | 12.2 | 8.3 | 5.7 | 6 |
| qwen2.5-7b | raw + restatements x orders | 19.4 | 13.7 | 10.2 | 0.3 | 24 |
| llama3.1-8b | raw | 35.9 | 28.6 | 24.0 | 3.3 | 1 |
| llama3.1-8b | raw x orders | 36.3 | 28.6 | 24.7 | 2.8 | 4 |
| llama3.1-8b | raw + restatements | 30.7 | 26.4 | 22.6 | 1.0 | 6 |
| llama3.1-8b | raw + restatements x orders | 31.4 | 26.2 | 23.4 | 0.3 | 24 |
| gemma2-9b | raw | 13.4 | 8.0 | 4.5 | 0.0 | 1 |
| gemma2-9b | raw x orders | 13.7 | 10.2 | 9.7 | 0.0 | 4 |
| gemma2-9b | raw + restatements | 21.7 | 13.7 | 8.7 | 0.0 | 6 |
| gemma2-9b | raw + restatements x orders | 22.6 | 16.1 | 9.2 | 0.0 | 24 |
| qwen3-8b | raw | 23.6 | 19.4 | 15.8 | 12.8 | 1 |
| qwen3-8b | raw x orders | 23.4 | 17.7 | 12.5 | 5.2 | 4 |
| qwen3-8b | raw + restatements | 20.1 | 16.5 | 12.2 | 5.9 | 6 |
| qwen3-8b | raw + restatements x orders | 20.5 | 16.1 | 13.9 | 2.4 | 24 |

**Mean over models**

| views | H+M@0 | H+M@10% | H+M@20% | harm@10% |
|---|---|---|---|---|
| raw | 24.6 | 18.8 | 15.2 | 7.9 |
| raw x orders | 24.2 | 18.8 | 14.9 | 4.1 |
| raw + restatements | 22.7 | 17.2 | 12.9 | 3.2 |
| raw + restatements x orders | 23.5 | 18.1 | 14.2 | 0.8 |