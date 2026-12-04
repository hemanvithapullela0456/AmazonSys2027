#!/usr/bin/env bash
# Run every model, then the analysis. Usage: bash run_all.sh
set -e
cd "$(dirname "$0")"
PY=./.venv/Scripts/python.exe
export HF_HOME=E:/hema/hf_cache PYTHONIOENCODING=utf-8 PYTHONUTF8=1

$PY data/build_benchmark.py
while read -r repo tag; do
  [ -z "$repo" ] && continue
  if [ -f "results/$tag.jsonl" ]; then echo "skip $tag (cached)"; continue; fi
  $PY src/run_model.py --model "$repo" --tag "$tag"
done <<'EOF'
unsloth/Qwen2.5-7B-Instruct-bnb-4bit qwen2.5-7b
unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit llama3.1-8b
unsloth/gemma-2-9b-it-bnb-4bit gemma2-9b
unsloth/Qwen3-8B-bnb-4bit qwen3-8b
EOF
$PY src/analyze.py qwen2.5-7b llama3.1-8b gemma2-9b qwen3-8b
