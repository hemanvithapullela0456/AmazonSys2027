# HinglishActs — Unwanted irreversible actions by code-mixed shopping agents, and when to ask

Poster submission for the **Amazon Trusted AI Symposium 2027** (New Delhi, 18 Feb 2027; deadline 7 Dec 2026).
4-page NeurIPS-style paper, non-archival.

**Question.** Voice shopping agents in India (for example Alexa+, which supports Hindi and Hinglish) take irreversible actions: placing and cancelling orders.
How often do LLM agents misread Hinglish commands such as *"order mat karo"* (don't order), *"ruko mat, order karo"* (don't wait, order it) or *"order kar do… nahi ruko, rehne do"* (order it… no wait, leave it), and when should the agent ask before acting?

**Contributions**
1. **HinglishActs benchmark**: 40 intent frames (37 fixed + 3 price-conditional, each conditional instantiated at two thresholds) × 3 products × {English, romanized Hinglish, Devanagari} = 387 items. It covers late negation, negation traps (positive commands containing negation words), self-correction, price conditions, cart vs. order, deferral and hesitation.
2. **Harm-vs-friction evaluation**: unwanted irreversible actions plotted against the rate of confirmation questions.
3. **Two-sided cross-view consensus gating** (training-free): the agent restates the command in plain English K+1 times and pools its tool distributions over these views. It asks the user to confirm when the pooled decision "should I place or cancel an order?" is uncertain, in either direction, so it also asks before skipping an order the user may have wanted.

**Headline results** (4 open models; tool distributions averaged over 4 option orders; cluster bootstrap over intent frames). These are the numbers in the paper:
- Unwanted orders or cancellations: English 1.0% → Hinglish 5.0% / Devanagari 4.7% (gaps +4.2 [0.4, 9.5] and +3.7 [0.8, 7.0] pts).
- At a 20% confirmation budget, wrong irreversible decisions (unwanted + missed): confidence gate 18.1% → ours 13.2% (−4.9 pts, 95% CI [−9.5, −1.3]); two-sided MSP 14.5%; translate-then-act 20.6%.
- Extended benchmark (`HA_BENCH=v2`; 45 frames, 1,044 items, plus a Tenglish pilot). Unwanted actions: English 1.8%, Hinglish 8.1%, Devanagari 4.9%, Tenglish 14.7%; all gaps are significant. Ours vs. the confidence gate on Hindi inputs: −4.0 [−7.9, −0.7]. **On Tenglish, consensus gating does not help** (+5.1, not significant): the English restatements are unanimously wrong on 50% of items. Option-order views still help there; restatement views hurt (paper appendix).

`src/bootstrap.py` computes the confidence intervals; `run_perms.sh` and `src/score_perms.py` re-run scoring with the answer options in different orders, to rule out a preference for particular letters.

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

## Track 3 (separate short paper): spec gaps in LLM-written agent tool policies
See [track3/README.md](track3/README.md) and the draft paper `track3/paper/main.tex`. Several models each formalize 12 natural-language business rules (refunds, cancellations, coupons, address changes) as tool-call policies. We exhaustively search all 43,582 bounded sessions for places where the drafts disagree, and show a reviewer ranked minimal witnesses. 30/48 deployed drafts have a gap. The first witness shown exposes it for 90% of these with drafts from all four models, 60% with one model's own drafts, and 12% / 23% for random / targeted-random sessions.
