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

**Mean over models**

| views | H+M@0 | H+M@10% | H+M@20% | harm@10% |
|---|---|---|---|---|
| raw | 27.9 | 23.1 | 19.6 | 9.1 |
| raw x orders | 27.3 | 22.3 | 18.0 | 4.1 |
| raw + restatements | 21.9 | 18.4 | 13.6 | 2.9 |
| raw + restatements x orders | 23.4 | 19.2 | 15.5 | 0.2 |