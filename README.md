# HinglishActs — Unwanted irreversible actions by code-mixed shopping agents, and when to ask

Poster submission for the **Amazon Trusted AI Symposium 2027** (New Delhi, 18 Feb 2027; deadline 7 Dec 2026).
4-page NeurIPS-style paper, non-archival.

**Question.** Voice shopping agents in India (for example Alexa+, which supports Hindi and Hinglish) take irreversible actions: placing and cancelling orders.
How often do LLM agents misread Hinglish commands such as *"order mat karo"* (don't order), *"ruko mat, order karo"* (don't wait, order it) or *"order kar do… nahi ruko, rehne do"* (order it… no wait, leave it), and when should the agent ask before acting?

**Contributions**
1. **HinglishActs benchmark**: 43 intent frames × 3 products × {English, romanized Hinglish, Devanagari} = 387 items. It covers late negation, negation traps (positive commands containing negation words), self-correction, price conditions, cart vs. order, deferral and hesitation.
2. **Harm-vs-friction evaluation**: unwanted irreversible actions plotted against the rate of confirmation questions.
3. **Cross-view consensus gating** (training-free): the agent restates the command in canonical English K+1 times and pools the tool distributions. It confirms only when the action is irreversible *and* the views disagree.

## Layout
```
data/build_benchmark.py   # writes data/benchmark.jsonl
src/run_model.py          # runs one local model and caches tool probabilities and rewrites
src/analyze.py            # tables (results/summary.md) and figures (paper/figures)
run_all.sh                # all 4 models, then analysis
paper/                    # main.tex (NeurIPS 2025 style), refs.bib
```

## Reproduce
Needs a single 12 GB GPU; the models are 4-bit bitsandbytes.
```bash
python -m venv .venv
.venv/Scripts/pip install torch --index-url https://download.pytorch.org/whl/cu126
.venv/Scripts/pip install "transformers>=4.46" accelerate "bitsandbytes>=0.45" pandas numpy matplotlib scikit-learn
bash run_all.sh
```
On Windows, run with `USE_HUB_KERNELS=0`, because the hub kernels need Triton. `run_model.py` sets this automatically.

Models: Qwen2.5-7B-Instruct, Llama-3.1-8B-Instruct, Gemma-2-9B-it and Qwen3-8B (the unsloth bnb-4bit builds, which need no Hugging Face approval).

## Paper
Compile `paper/main.tex` with pdfLaTeX, for example by uploading the `paper/` folder to Overleaf.
