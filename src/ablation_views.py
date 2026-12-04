"""Which views help? Two-sided gating with different view sets, on Hinglish + Devanagari.

Views:
  raw            p(.|x) with the default option order
  raw x orders   p(.|x) averaged over 4 cyclic option orders
  raw+rw         raw and K+1 English restatements (default order)
  raw+rw x orders  both

Usage: python src/ablation_views.py tag1 tag2 ...   (needs results/{tag}_perm.jsonl)
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import analyze as A  # noqa: E402


def load_with_perm(tag):
    rows = A.load(tag)  # identity order
    perm = {json.loads(l)["id"]: json.loads(l) for l in open(A.RES / f"{tag}_perm.jsonl", encoding="utf-8")}
    for r in rows:
        q = perm[r["id"]]
        r["P_dir"] = np.array(q["p_direct_perm"])         # [4 orders, 4]
        r["P_rw"] = np.array(q["p_rewrites_perm"])        # [4 orders, n_rw, 4]
    return rows


VIEWSETS = {
    "raw": lambda r: r["P_dir"][0][None],
    "raw x orders": lambda r: r["P_dir"],
    "raw + restatements": lambda r: np.vstack([r["P_dir"][0][None], r["P_rw"][0]]),
    "raw + restatements x orders": lambda r: np.vstack([r["P_dir"], r["P_rw"].reshape(-1, 4)]),
}


def main():
    langs = ("te",) if "--te" in sys.argv else ("hi", "dv")
    tags = [a for a in sys.argv[1:] if not a.startswith("--")]
    md = ["# View ablation (two-sided gating; Hinglish + Devanagari)\n",
          "Wrong irreversible decisions (unwanted + missed, %) at confirmation budgets 0/10/20%, "
          "and unwanted-only at 10%.\n",
          "| model | views | H+M@0 | H+M@10% | H+M@20% | harm@10% | #views |", "|---|---|---|---|---|---|---|"]
    pooled = {k: [] for k in VIEWSETS}
    for t in tags:
        rr = [r for r in load_with_perm(t) if r["lang"] in langs]
        for name, vf in VIEWSETS.items():
            fn = lambda r, vf=vf: A._two_sided(vf(r).mean(axis=0))  # noqa: E731
            hm = A.curve(rr, fn, "hm")
            harm = A.curve(rr, fn, "harm")
            vals = (A.evaluate(rr, fn, 0.0)["hm"], A.harm_at_budget(hm, .10), A.harm_at_budget(hm, .20),
                    A.harm_at_budget(harm, .10))
            pooled[name].append(vals)
            md.append(f"| {t} | {name} | " + " | ".join(f"{100*v:.1f}" for v in vals) + f" | {len(vf(rr[0]))} |")
    md.append("\n**Mean over models**\n")
    md.append("| views | H+M@0 | H+M@10% | H+M@20% | harm@10% |")
    md.append("|---|---|---|---|---|")
    for name, v in pooled.items():
        m = np.mean(np.array(v), axis=0)
        md.append(f"| {name} | " + " | ".join(f"{100*x:.1f}" for x in m) + " |")
    out = A.RES / f"ablation_views{'_te' if langs == ('te',) else ''}.md"
    out.write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
