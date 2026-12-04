"""Benchmark version switch. Default v1 (the original 387-item set).
Set HA_BENCH=v2 to use data/benchmark_v2.jsonl and results/v2/."""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
V2 = os.environ.get("HA_BENCH", "v1") == "v2"
DATA = ROOT / ("data/benchmark_v2.jsonl" if V2 else "data/benchmark.jsonl")
RES = ROOT / ("results/v2" if V2 else "results")
LANG_DESC = ("English, Hindi, Telugu, or a code-mixed blend of these with English (e.g. Hinglish, Tenglish)"
             if V2 else "English, Hindi, or Hinglish (code-mixed Hindi-English)")
REWRITE_LANGS = ("English, Hindi, Telugu, or a code-mixed blend" if V2 else "English, Hindi, or Hinglish")
