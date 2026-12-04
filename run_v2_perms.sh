#!/usr/bin/env bash
# v2 option-order debiasing pass; runs after Track 3 drafting finishes.
cd "$(dirname "$0")"
PY=./.venv/Scripts/python.exe
export HF_HOME=E:/hema/hf_cache PYTHONIOENCODING=utf-8 PYTHONUTF8=1 HF_HUB_DISABLE_PROGRESS_BARS=1 HA_BENCH=v2
until grep -aq "t3-all" run_t3.log 2>/dev/null; do sleep 60; done
while read -r repo tag; do
  [ -z "$repo" ] && continue
  [ -f "results/v2/${tag}_perm.jsonl" ] && { echo "skip $tag-perm"; continue; }
  $PY src/score_perms.py --model "$repo" --tag "$tag" || echo "[v2perm-$tag] FAILED"
done <<'LIST'
unsloth/Qwen2.5-7B-Instruct-bnb-4bit qwen2.5-7b
unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit llama3.1-8b
unsloth/gemma-2-9b-it-bnb-4bit gemma2-9b
unsloth/Qwen3-8B-bnb-4bit qwen3-8b
LIST
$PY src/analyze.py --debias qwen2.5-7b llama3.1-8b gemma2-9b qwen3-8b > /dev/null && echo "[v2perm-all] analysis done"
