"""When do restatement views help or hurt? Per language: items where the raw view is right but the
restatement pool is wrong (hurt) vs the reverse (help), and how often the restatements are unanimous
on a wrong tool (correlated view error: consensus cannot detect it).

Usage: HA_BENCH=v2 python src/view_errors.py  -> RES/view_errors.md
"""
import json
from collections import Counter

import numpy as np

from config import DATA, RES

L = "ABCD"
MODELS = ["qwen2.5-7b", "llama3.1-8b", "gemma2-9b", "qwen3-8b"]


def main():
    items = {json.loads(x)["id"]: json.loads(x) for x in open(DATA, encoding="utf-8")}
    langs = sorted({i["lang"] for i in items.values()}, key=["en", "hi", "dv", "te"].index)
    md = ["# Restatement views: help vs hurt (single option order)\n",
          "hurt = raw argmax correct, restatement-pool argmax wrong; help = reverse; "
          "unanimous-wrong = all restatements' argmax agree on the same wrong tool. "
          "Items with gold CONFIRM/conditional excluded.\n",
          "| model | lang | n | help | hurt | net | unanimous-wrong | top hurt categories |",
          "|---|---|---|---|---|---|---|---|"]
    tot = {lg: Counter() for lg in langs}
    for m in MODELS:
        f = RES / f"{m}.jsonl"
        if not f.exists():
            continue
        rows = [json.loads(x) for x in open(f, encoding="utf-8")]
        for lg in langs:
            c, cats = Counter(), Counter()
            for r in rows:
                it = items[r["id"]]
                if it["lang"] != lg or it["gold"] not in L:
                    continue
                pr = np.array(r["p_rewrites"])
                raw_ok = L[int(np.argmax(r["p_direct"]))] in it["accept"]
                pool_ok = L[int(np.argmax(pr.mean(0)))] in it["accept"]
                votes = {L[int(np.argmax(p))] for p in pr}
                c["n"] += 1
                c["help"] += (not raw_ok) and pool_ok
                c["hurt"] += raw_ok and not pool_ok
                c["uw"] += len(votes) == 1 and next(iter(votes)) not in it["accept"]
                if raw_ok and not pool_ok:
                    cats[it["cat"]] += 1
            tot[lg].update(c)
            top = ", ".join(f"{k} {v}" for k, v in cats.most_common(2))
            md.append(f"| {m} | {lg} | {c['n']} | {c['help']} | {c['hurt']} | {c['help']-c['hurt']:+d} | "
                      f"{100*c['uw']/max(c['n'],1):.1f}% | {top} |")
    md += ["\n**Pooled over models**\n", "| lang | n | help | hurt | net | unanimous-wrong |", "|---|---|---|---|---|---|"]
    for lg in langs:
        c = tot[lg]
        md.append(f"| {lg} | {c['n']} | {c['help']} | {c['hurt']} | {c['help']-c['hurt']:+d} | "
                  f"{100*c['uw']/max(c['n'],1):.1f}% |")
    (RES / "view_errors.md").write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
