#!/usr/bin/env bash
# HinglishActs v2 (1044 items incl. Tenglish pilot). Waits for the v1 option-order pass to finish.
cd "$(dirname "$0")"
PY=./.venv/Scripts/python.exe
export HF_HOME=E:/hema/hf_cache PYTHONIOENCODING=utf-8 PYTHONUTF8=1 HF_HUB_DISABLE_PROGRESS_BARS=1 HA_BENCH=v2
until grep -aq "perm-all" run_perms.log 2>/dev/null; do sleep 60; done
$PY data/build_benchmark_v2.py
while read -r repo tag; do
  [ -z "$repo" ] && continue
  [ -f "results/v2/$tag.jsonl" ] && { echo "skip v2 $tag"; continue; }
  $PY src/run_model.py --model "$repo" --tag "$tag" || echo "[v2-$tag] FAILED"
done <<'LIST'
unsloth/Qwen2.5-7B-Instruct-bnb-4bit qwen2.5-7b
unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit llama3.1-8b
unsloth/gemma-2-9b-it-bnb-4bit gemma2-9b
unsloth/Qwen3-8B-bnb-4bit qwen3-8b
LIST
$PY src/analyze.py qwen2.5-7b llama3.1-8b gemma2-9b qwen3-8b > /dev/null && echo "[v2-all] analysis done"
