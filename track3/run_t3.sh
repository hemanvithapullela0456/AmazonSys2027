#!/usr/bin/env bash
# Track 3 drafting for 4 local models; waits for the HinglishActs v2 runs to free the GPU.
cd "$(dirname "$0")/.."
PY=./.venv/Scripts/python.exe
export HF_HOME=E:/hema/hf_cache PYTHONIOENCODING=utf-8 PYTHONUTF8=1 HF_HUB_DISABLE_PROGRESS_BARS=1
until grep -aq "v2-all" run_v2.log 2>/dev/null; do sleep 60; done
while read -r repo tag; do
  [ -z "$repo" ] && continue
  [ -f "track3/drafts/$tag.json" ] && { echo "skip t3 $tag"; continue; }
  $PY track3/draft.py --model "$repo" --tag "$tag" || echo "[t3-$tag] FAILED"
done <<'LIST'
unsloth/Qwen2.5-7B-Instruct-bnb-4bit qwen2.5-7b
unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit llama3.1-8b
unsloth/gemma-2-9b-it-bnb-4bit gemma2-9b
unsloth/Qwen3-8B-bnb-4bit qwen3-8b
LIST
$PY track3/evaluate.py qwen2.5-7b llama3.1-8b gemma2-9b qwen3-8b > /dev/null && echo "[t3-all] evaluation done"
