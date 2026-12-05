# Submission checklist: Amazon Trusted AI Symposium 2027

Deadline: **7 Dec 2026**. Email the PDF to trusted-ai-symposium@amazon.com. Format: NeurIPS 2025 style, up to 4 pages of main text (references and appendix do not count). Non-archival.

## Main paper: HinglishActs (`paper/`)
- [ ] Upload `paper/` (main.tex, refs.bib, neurips_2025.sty, figures/) to Overleaf and compile with pdfLaTeX. Check that the main text ends by **page 4**. If it overflows, trim the Discussion first, then the "Where do they fail?" paragraph.
- [ ] Fill in the author name, affiliation and email (`\TODO{...}` in the `\author` block).
- [ ] Ask a native Hindi speaker to check the Hinglish and Devanagari templates (`data/build_benchmark.py`, `data/build_benchmark_v2.py`). Ask a native Telugu speaker to check the Tenglish templates (the `TE` dict in `data/build_benchmark_v2.py`). Name the checkers in the paper if you like. The appendix currently calls Tenglish an unverified pilot.
- [ ] Optional: switch `\usepackage[preprint]{neurips_2025}` to `[final]` if the symposium wants a camera-ready style, or keep it anonymous if it asks for that.

## Optional second paper: Track 3 (`track3/paper/`)
- [ ] Copy `track3/paper/` to Overleaf and compile. It should fit in 4 pages.
- [ ] Fill in the author block.
- [ ] Decide whether to submit it as a separate paper (check the symposium's rules on multiple submissions).

## Reproducing the numbers
- HinglishActs v1 (main text): `python src/analyze.py --debias <4 tags>`, `python src/bootstrap.py --debias`, `python src/ablation_views.py <4 tags>`.
- HinglishActs v2 (appendix): the same commands with `HA_BENCH=v2`; add `--te` to `ablation_views.py` for the Tenglish ablation; `python src/view_errors.py`.
- Track 3: `python track3/evaluate.py <4 tags> [--cross | --cross-greedy | --one-other | --with-para]`.

## Pre-compile sanity check
`python tools/texcheck.py paper/main.tex track3/paper/main.tex` checks brace and environment balance, refs against labels, cite keys, figure files and table row ends. It replaces a local LaTeX install; Overleaf is still needed for the page count.
