#!/usr/bin/env bash
# Track 3 ablation: same models, paraphrased rule texts (prompt diversity vs model diversity).
cd "$(dirname "$0")/.."
PY=./.venv/Scripts/python.exe
export HF_HOME=E:/hema/hf_cache PYTHONIOENCODING=utf-8 PYTHONUTF8=1 HF_HUB_DISABLE_PROGRESS_BARS=1
while read -r repo tag; do
  [ -z "$repo" ] && continue
  [ -f "track3/drafts/${tag}_para.json" ] && { echo "skip $tag"; continue; }
  $PY track3/draft.py --model "$repo" --tag "${tag}_para" --para || echo "[t3-${tag}_para] FAILED"
done <<'LIST'
unsloth/Qwen2.5-7B-Instruct-bnb-4bit qwen2.5-7b
unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit llama3.1-8b
unsloth/gemma-2-9b-it-bnb-4bit gemma2-9b
unsloth/Qwen3-8B-bnb-4bit qwen3-8b
LIST
echo "[t3para-all] drafting done"
