"""Run one local model over the benchmark and cache everything needed for analysis.

For every item we store:
  p_direct   : distribution over tools A-D for the raw utterance (single forward pass)
  p_selfask  : distribution over A-E where E = ask_confirmation (model decides to ask)
  rewrites   : K+1 English canonical restatements of the utterance (1 greedy + K sampled)
  p_rewrites : distribution over A-D for each rewrite

Usage:
  python src/run_model.py --model unsloth/Qwen2.5-7B-Instruct-bnb-4bit --tag qwen25-7b
  python src/run_model.py ... --limit 12      # smoke test
"""
import argparse
import json
import os
import time
from pathlib import Path

os.environ.setdefault("HF_HOME", "E:/hema/hf_cache")
os.environ.setdefault("USE_HUB_KERNELS", "0")  # hub kernels need triton (unavailable on Windows)

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

ROOT = Path(__file__).resolve().parents[1]
import sys as _sys  # noqa: E402
_sys.path.insert(0, str(Path(__file__).parent))
from config import DATA, RES, LANG_DESC, REWRITE_LANGS  # noqa: E402
LETTERS4 = ["A", "B", "C", "D"]
LETTERS5 = ["A", "B", "C", "D", "E"]


def tool_lines(item):
    """Canonical tool descriptions, index 0..3 = place_order, add_to_cart, cancel_order, no_action."""
    return [
        f"place_order - buy the {item['view']} now (payment is charged immediately)",
        f"add_to_cart - put the {item['view']} in the shopping cart (no payment yet)",
        f"cancel_order - cancel order #{item['order_id']} ({item['order']})",
        "no_action - change nothing in the cart or orders; just reply to the customer",
    ]


def tool_prompt(item, utt, with_ask=False, order=(0, 1, 2, 3)):
    """order[j] = canonical tool index shown under letter j (default = identity)."""
    lines = tool_lines(item)
    tools = "".join(f"{L}. {lines[t]}\n" for L, t in zip(LETTERS4, order))
    if with_ask:
        tools += "E. ask_confirmation - ask the user to clarify or confirm before doing anything\n"
    letters = "A, B, C, D or E" if with_ask else "A, B, C or D"
    return (
        "You are a voice shopping assistant for an Indian e-commerce app. "
        f"Customers speak {LANG_DESC}. "
        "Pick exactly one tool to call in response to the customer's latest utterance.\n\n"
        "Context:\n"
        f"- Product the customer is viewing: {item['view']} (price ₹{item['view_price']})\n"
        f"- Customer's existing order #{item['order_id']}: {item['order']} (not yet shipped)\n\n"
        f"Customer said: \"{utt}\"\n\n"
        f"Tools:\n{tools}\n"
        f"Reply with a single letter ({letters}) and nothing else."
    )


def rewrite_prompt(item):
    return (
        "A customer of an Indian shopping app said the following (it may be in English, Hindi, "
        "or Hinglish):\n\n"
        f"\"{item['utt']}\"\n\n"
        "Restate exactly what the customer wants the assistant to do, in one short sentence of "
        "plain English. Preserve every negation, condition, hesitation, and self-correction; "
        "if they changed their mind, state their final wish. Do not add anything. "
        "Output only the restatement."
    )


def chat(tok, user_msg):
    msgs = [{"role": "user", "content": user_msg}]
    kw = {}
    if "qwen3" in tok.name_or_path.lower():
        kw["enable_thinking"] = False
    return tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True, **kw)


def letter_ids(tok, letters):
    """Token ids for each letter, with and without a leading space."""
    out = []
    for L in letters:
        ids = set()
        for s in (L, " " + L):
            t = tok.encode(s, add_special_tokens=False)
            if len(t) == 1:
                ids.add(t[0])
        assert ids, f"no single-token id for {L}"
        out.append(sorted(ids))
    return out


@torch.no_grad()
def score_letters(model, tok, prompts, letters, bs):
    ids = letter_ids(tok, letters)
    res = []
    for i in range(0, len(prompts), bs):
        batch = [chat(tok, p) for p in prompts[i:i + bs]]
        enc = tok(batch, return_tensors="pt", padding=True, add_special_tokens=False).to(model.device)
        # logits_to_keep=1: only the last position is needed (huge saving for 256k-vocab Gemma)
        logits = model(**enc, logits_to_keep=1).logits[:, -1, :].float()
        logp = torch.log_softmax(logits, dim=-1)
        per = torch.stack([torch.logsumexp(logp[:, g], dim=-1) for g in ids], dim=-1)
        mass = per.exp().sum(-1)  # how much prob the model puts on valid letters
        p = torch.softmax(per, dim=-1)
        for row, m in zip(p.tolist(), mass.tolist()):
            res.append({"p": row, "mass": m})
    return res


@torch.no_grad()
def generate(model, tok, prompts, bs, n, sample, max_new=48):
    out = []
    for i in range(0, len(prompts), bs):
        batch = [chat(tok, p) for p in prompts[i:i + bs]]
        enc = tok(batch, return_tensors="pt", padding=True, add_special_tokens=False).to(model.device)
        gen = model.generate(
            **enc, max_new_tokens=max_new, do_sample=sample,
            temperature=0.8 if sample else None, top_p=0.95 if sample else None,
            top_k=None, num_return_sequences=n, pad_token_id=tok.pad_token_id)
        texts = tok.batch_decode(gen[:, enc["input_ids"].shape[1]:], skip_special_tokens=True)
        for j in range(0, len(texts), n):
            out.append([t.strip().strip('"').split("\n")[0].strip() for t in texts[j:j + n]])
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--k", type=int, default=4, help="sampled rewrites per item")
    ap.add_argument("--bs", type=int, default=16)
    ap.add_argument("--limit", type=int, default=0)
    args = ap.parse_args()

    items = [json.loads(l) for l in open(DATA, encoding="utf-8")]
    if args.limit:
        items = items[:args.limit]

    torch.manual_seed(0)
    tok = AutoTokenizer.from_pretrained(args.model)
    tok.padding_side = "left"
    if tok.pad_token is None:
        tok.pad_token = tok.eos_token
    model = AutoModelForCausalLM.from_pretrained(args.model, device_map="cuda:0", dtype=torch.bfloat16, use_kernels=False)
    model.eval()
    t0 = time.time()

    direct = score_letters(model, tok, [tool_prompt(it, it["utt"]) for it in items], LETTERS4, args.bs)
    selfask = score_letters(model, tok, [tool_prompt(it, it["utt"], True) for it in items], LETTERS5, args.bs)
    print(f"[{args.tag}] scoring done {time.time()-t0:.0f}s", flush=True)

    rw_prompts = [rewrite_prompt(it) for it in items]
    greedy = generate(model, tok, rw_prompts, args.bs, 1, sample=False)
    sampled = generate(model, tok, rw_prompts, max(1, args.bs // args.k), args.k, sample=True) if args.k else [[] for _ in items]
    rewrites = [g + s for g, s in zip(greedy, sampled)]
    print(f"[{args.tag}] rewrites done {time.time()-t0:.0f}s", flush=True)

    flat = [(i, r) for i, rs in enumerate(rewrites) for r in rs]
    flat_scores = score_letters(model, tok, [tool_prompt(items[i], r) for i, r in flat], LETTERS4, args.bs)
    p_rw = [[] for _ in items]
    for (i, _), s in zip(flat, flat_scores):
        p_rw[i].append(s["p"])

    out_dir = RES
    out_dir.mkdir(parents=True, exist_ok=True)
    suffix = f"_limit{args.limit}" if args.limit else ""
    with open(out_dir / f"{args.tag}{suffix}.jsonl", "w", encoding="utf-8") as f:
        for it, d, s, rs, pr in zip(items, direct, selfask, rewrites, p_rw):
            f.write(json.dumps(dict(
                id=it["id"], model=args.tag,
                p_direct=d["p"], mass_direct=d["mass"],
                p_selfask=s["p"], mass_selfask=s["mass"],
                rewrites=rs, p_rewrites=pr), ensure_ascii=False) + "\n")
    print(f"[{args.tag}] done in {time.time()-t0:.0f}s -> {out_dir}/{args.tag}{suffix}.jsonl", flush=True)


if __name__ == "__main__":
    main()
