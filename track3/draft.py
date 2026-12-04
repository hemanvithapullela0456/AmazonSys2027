"""Have a local LLM autoformalize each NL rule into `allowed(history, call, orders)`:
1 greedy draft (the 'deployed' policy) + N sampled drafts (independent versions).

Usage: python track3/draft.py --model <hf repo> --tag <tag> [--n 6]
Writes track3/drafts/{tag}.json
"""
import argparse
import json
import os
import re
import sys
import time
from pathlib import Path

os.environ.setdefault("HF_HOME", "E:/hema/hf_cache")
os.environ.setdefault("USE_HUB_KERNELS", "0")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import torch  # noqa: E402
from transformers import AutoModelForCausalLM, AutoTokenizer  # noqa: E402

from domain import SCHEMA  # noqa: E402
from rules import RULES  # noqa: E402


def prompt(rule_text):
    return (f"{SCHEMA}\n\nBusiness rule:\n\"{rule_text}\"\n\n"
            "Write the complete `allowed` function that enforces exactly this rule (and nothing else: "
            "calls the rule does not restrict must be allowed). Output only a Python code block.")


def extract_code(text):
    m = re.search(r"```(?:python)?\s*\n(.*?)```", text, re.S)
    code = m.group(1) if m else text
    i = code.find("def allowed")
    return code[i:] if i >= 0 else code


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--n", type=int, default=6)
    ap.add_argument("--para", action="store_true", help="use paraphrased rule texts (rules_para.py)")
    args = ap.parse_args()
    torch.manual_seed(0)
    tok = AutoTokenizer.from_pretrained(args.model)
    tok.padding_side = "left"
    if tok.pad_token is None:
        tok.pad_token = tok.eos_token
    model = AutoModelForCausalLM.from_pretrained(args.model, device_map="cuda:0", dtype=torch.bfloat16,
                                                 use_kernels=False).eval()
    kw = {"enable_thinking": False} if "qwen3" in args.model.lower() else {}
    out = {}
    t0 = time.time()
    if args.para:
        from rules_para import PARA
    for name, text, _ in RULES:
        if args.para:
            text = PARA[name]
        chat = tok.apply_chat_template([{"role": "user", "content": prompt(text)}], tokenize=False,
                                       add_generation_prompt=True, **kw)
        enc = tok([chat], return_tensors="pt", add_special_tokens=False).to(model.device)
        drafts = []
        with torch.no_grad():
            g = model.generate(**enc, max_new_tokens=400, do_sample=False, pad_token_id=tok.pad_token_id)
            drafts.append(tok.decode(g[0, enc["input_ids"].shape[1]:], skip_special_tokens=True))
            g = model.generate(**enc, max_new_tokens=400, do_sample=True, temperature=0.8, top_p=0.95,
                               num_return_sequences=args.n, pad_token_id=tok.pad_token_id)
            drafts += tok.batch_decode(g[:, enc["input_ids"].shape[1]:], skip_special_tokens=True)
        out[name] = {"rule": text, "raw": drafts, "code": [extract_code(d) for d in drafts]}
        print(f"[t3-{args.tag}] {name} done {time.time()-t0:.0f}s", flush=True)
    (HERE / "drafts").mkdir(exist_ok=True)
    (HERE / "drafts" / f"{args.tag}.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(f"[t3-{args.tag}] all done", flush=True)


if __name__ == "__main__":
    main()
