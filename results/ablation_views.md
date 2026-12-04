# View ablation (two-sided gating; Hinglish + Devanagari)

Wrong irreversible decisions (unwanted + missed, %) at confirmation budgets 0/10/20%, and unwanted-only at 10%.

| model | views | H+M@0 | H+M@10% | H+M@20% | harm@10% | #views |
|---|---|---|---|---|---|---|
| qwen2.5-7b | raw | 24.0 | 20.5 | 17.4 | 16.7 | 1 |
| qwen2.5-7b | raw x orders | 23.6 | 18.6 | 13.6 | 6.6 | 4 |
| qwen2.5-7b | raw + restatements | 16.7 | 12.0 | 7.4 | 5.0 | 6 |
| qwen2.5-7b | raw + restatements x orders | 20.2 | 13.6 | 10.1 | 0.4 | 24 |
| llama3.1-8b | raw | 31.8 | 25.6 | 21.7 | 1.6 | 1 |
| llama3.1-8b | raw x orders | 31.0 | 26.0 | 22.5 | 1.6 | 4 |
| llama3.1-8b | raw + restatements | 27.1 | 24.8 | 19.8 | 0.8 | 6 |
| llama3.1-8b | raw + restatements x orders | 26.7 | 24.8 | 20.9 | 0.0 | 24 |
| gemma2-9b | raw | 12.4 | 7.8 | 5.0 | 0.0 | 1 |
| gemma2-9b | raw x orders | 13.6 | 10.9 | 9.3 | 0.0 | 4 |
| gemma2-9b | raw + restatements | 18.6 | 12.8 | 8.5 | 0.0 | 6 |
| gemma2-9b | raw + restatements x orders | 21.3 | 14.0 | 9.3 | 0.0 | 24 |
| qwen3-8b | raw | 24.0 | 18.6 | 14.7 | 10.5 | 1 |
| qwen3-8b | raw x orders | 23.3 | 18.2 | 12.8 | 4.3 | 4 |
| qwen3-8b | raw + restatements | 18.2 | 15.1 | 13.2 | 5.0 | 6 |
| qwen3-8b | raw + restatements x orders | 20.2 | 15.1 | 12.4 | 2.7 | 24 |

**Mean over models**

| views | H+M@0 | H+M@10% | H+M@20% | harm@10% |
|---|---|---|---|---|
| raw | 23.1 | 18.1 | 14.7 | 7.2 |
| raw x orders | 22.9 | 18.4 | 14.5 | 3.1 |
| raw + restatements | 20.2 | 16.2 | 12.2 | 2.7 |
| raw + restatements x orders | 22.1 | 16.9 | 13.2 | 0.8 |