#!/usr/bin/env bash
# Option-order debiasing pass. Waits for run_all.sh to finish, then rescores each model.
cd "$(dirname "$0")"
PY=./.venv/Scripts/python.exe
export HF_HOME=E:/hema/hf_cache PYTHONIOENCODING=utf-8 PYTHONUTF8=1 HF_HUB_DISABLE_PROGRESS_BARS=1
until grep -aq "^# Results summary" run_all.log 2>/dev/null; do sleep 60; done
while read -r repo tag; do
  [ -z "$repo" ] && continue
  [ -f "results/${tag}_perm.jsonl" ] && { echo "skip $tag-perm"; continue; }
  $PY src/score_perms.py --model "$repo" --tag "$tag"
done <<'EOF'
unsloth/Qwen2.5-7B-Instruct-bnb-4bit qwen2.5-7b
unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit llama3.1-8b
unsloth/gemma-2-9b-it-bnb-4bit gemma2-9b
unsloth/Qwen3-8B-bnb-4bit qwen3-8b
EOF
$PY src/analyze.py --debias qwen2.5-7b llama3.1-8b gemma2-9b qwen3-8b > /dev/null && echo "[perm-all] analysis done"
