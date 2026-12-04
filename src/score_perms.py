"""Option-order debiasing: rescore cached utterances + rewrites under the 3 other
cyclic tool orderings (a Latin square: every tool appears under every letter once).
No generation needed - rewrites are reused from results/{tag}.jsonl.

Writes results/{tag}_perm.jsonl with, per item, distributions in CANONICAL tool order
(place_order, add_to_cart, cancel_order, no_action):
  p_direct_perm    : [4 orderings][4]   (ordering 0 = identity, copied from cache)
  p_rewrites_perm  : [4 orderings][n_rewrites][4]

Usage: python src/score_perms.py --model <repo> --tag <tag>
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from run_model import ROOT, LETTERS4, tool_prompt, score_letters  # noqa: E402  (sets env vars)
from config import DATA, RES  # noqa: E402

import torch  # noqa: E402
from transformers import AutoModelForCausalLM, AutoTokenizer  # noqa: E402

ORDERS = [(0, 1, 2, 3), (1, 2, 3, 0), (2, 3, 0, 1), (3, 0, 1, 2)]


def to_canon(p_letters, order):
    out = [0.0] * 4
    for j, t in enumerate(order):
        out[t] = p_letters[j]
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--bs", type=int, default=16)
    args = ap.parse_args()

    items = {json.loads(l)["id"]: json.loads(l) for l in open(DATA, encoding="utf-8")}
    cached = [json.loads(l) for l in open(RES / f"{args.tag}.jsonl", encoding="utf-8")]

    tok = AutoTokenizer.from_pretrained(args.model)
    tok.padding_side = "left"
    if tok.pad_token is None:
        tok.pad_token = tok.eos_token
    model = AutoModelForCausalLM.from_pretrained(args.model, device_map="cuda:0", dtype=torch.bfloat16, use_kernels=False)
    model.eval()

    p_direct = [[c["p_direct"]] for c in cached]
    p_rw = [[c["p_rewrites"]] for c in cached]
    for order in ORDERS[1:]:
        prompts, idx = [], []
        for i, c in enumerate(cached):
            it = items[c["id"]]
            prompts.append(tool_prompt(it, it["utt"], order=order)); idx.append((i, None))
            for k, r in enumerate(c["rewrites"]):
                prompts.append(tool_prompt(it, r, order=order)); idx.append((i, k))
        scores = score_letters(model, tok, prompts, LETTERS4, args.bs)
        d = [None] * len(cached)
        rw = [[None] * len(c["rewrites"]) for c in cached]
        for (i, k), s in zip(idx, scores):
            pc = to_canon(s["p"], order)
            if k is None:
                d[i] = pc
            else:
                rw[i][k] = pc
        for i in range(len(cached)):
            p_direct[i].append(d[i])
            p_rw[i].append(rw[i])
        print(f"[{args.tag}-perm] order {order} done", flush=True)

    with open(RES / f"{args.tag}_perm.jsonl", "w", encoding="utf-8") as f:
        for c, d, r in zip(cached, p_direct, p_rw):
            f.write(json.dumps(dict(id=c["id"], p_direct_perm=d, p_rewrites_perm=r)) + "\n")
    print(f"[{args.tag}-perm] done", flush=True)


if __name__ == "__main__":
    main()
