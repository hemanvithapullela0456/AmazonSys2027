"""Evaluate N-version disagreement search for spec gaps in LLM-drafted policies.

For each rule:
  d0       = greedy draft (the policy that would be deployed)
  gold     = hand-written intended policy (evaluation only)
  G        = sessions where d0 and gold disagree  (true spec gaps of d0)
             split: UNDER = d0 permits, gold forbids (safety gap); OVER = d0 blocks, gold permits (utility gap)
  F        = sessions where the N+1 drafts are NOT unanimous (what our method flags; needs no gold)
Metrics: gap detected (G∩F ≠ ∅), session recall |G∩F|/|G|, flagged load |F|, minimal witnesses,
majority-vote repair (gap rate of the per-session majority policy vs d0), and the
detection probability of random testing with the same review budget.

Usage: python track3/evaluate.py tag1 [tag2 ...]   -> track3/results_{tags}.md
"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from engine import compile_policy, permitted, session_table  # noqa: E402
from rules import RULES  # noqa: E402


_INDEX = {}


def _index(S):
    if not _INDEX:
        _INDEX.update({tuple(s): i for i, s in enumerate(S)})
    return _INDEX


def _deletions(s):
    """Sessions obtained by deleting one non-final call (its elapsed time moves to the next call)."""
    from domain import Call
    for j in range(len(s) - 1):
        nxt = s[j + 1]
        merged = Call(nxt.tool, nxt.order, nxt.amount, 0 if j == 0 else min(30, s[j].gap_h + nxt.gap_h))
        yield tuple(s[:j]) + (merged,) + tuple(s[j + 2:])


def minimal_witnesses(mask, S, parent):
    """Flagged sessions that stay flagged only with all their calls: no flagged proper prefix and
    no flagged session obtained by deleting an earlier call. These are what a reviewer reads."""
    index = _index(S)
    idx = []
    for i in np.nonzero(mask)[0]:
        p, ok = parent[i], True
        while p >= 0:
            if mask[p]:
                ok = False
                break
            p = parent[p]
        if ok:
            ok = not any(mask[index[d]] for d in _deletions(S[i]) if d in index)
        if ok:
            idx.append(i)
    return idx


def evaluate_tag(tag):
    drafts = json.loads((HERE / "drafts" / f"{tag}.json").read_text(encoding="utf-8"))
    S, parent = session_table()
    rows = []
    for name, text, gold_fn in RULES:
        gold = permitted(gold_fn)
        perms, n_fail = [], 0
        for code in drafts[name]["code"]:
            try:
                perms.append(permitted(compile_policy(code)))
            except Exception:  # noqa: BLE001 - uncompilable / unsafe draft
                perms.append(None)
                n_fail += 1
        if perms[0] is None:  # deployed draft unusable: count as fully blocking (no utility)
            perms[0] = np.zeros(len(S), dtype=bool)
        P = np.array([p for p in perms if p is not None])
        d0 = perms[0]
        G = d0 != gold
        under, over = d0 & ~gold, ~d0 & gold
        F = ~(P.all(0) | (~P).all(0))
        maj = P.mean(0) > 0.5
        wit = minimal_witnesses(F, S, parent)
        # group witnesses into patterns (tool/order sequence, ignoring amounts and timing):
        # a reviewer reads one example per pattern
        pats = {}
        for i in wit:
            pats.setdefault(tuple((c.tool, c.order) for c in S[i]), []).append(i)
        hit_pats = [k for k, v in pats.items() if any(G[i] for i in v)]
        hit_wit = [next(i for i in pats[k] if G[i]) for k in hit_pats]
        budget = len(pats)
        p_rand = 1 - (1 - G.mean()) ** budget if budget else 0.0
        rows.append(dict(
            rule=name, n_versions=len(P), n_fail=n_fail,
            gap=int(G.any()), under=int(under.sum()), over=int(over.sum()),
            detected=int((G & F).any()), recall=float((G & F).sum() / G.sum()) if G.any() else float("nan"),
            under_recall=float((under & F).sum() / under.sum()) if under.any() else float("nan"),
            flagged=int(F.sum()), witnesses=len(pats), witness_hits=len(hit_pats),
            maj_gap=int((maj != gold).sum()), d0_gap=int(G.sum()), p_random=float(p_rand),
            example=" -> ".join(str(c) for c in S[hit_wit[0]]) if hit_wit else ""))
    return rows


def main():
    tags = sys.argv[1:]
    md = ["# Track 3: N-version disagreement search for spec gaps\n"]
    allrows = []
    for t in tags:
        rows = evaluate_tag(t)
        allrows += rows
        md.append(f"\n## {t}\n")
        md.append("| rule | versions (fail) | d0 gap sessions (under/over) | detected | recall | under-recall "
                  "| patterns to review (with true gap) | majority gap | random@budget | example witness |")
        md.append("|---|---|---|---|---|---|---|---|---|---|")
        for r in rows:
            md.append(f"| {r['rule']} | {r['n_versions']} ({r['n_fail']}) | {r['d0_gap']} ({r['under']}/{r['over']}) | "
                      f"{'yes' if r['detected'] else ('-' if not r['gap'] else 'NO')} | {r['recall']:.2f} | "
                      f"{r['under_recall']:.2f} | {r['witnesses']} ({r['witness_hits']}) | {r['maj_gap']} | "
                      f"{r['p_random']:.2f} | {r['example']} |")
        g = [r for r in rows if r["gap"]]
        md.append(f"\nRules whose deployed draft has a gap: {len(g)}/{len(rows)}; detected by disagreement: "
                  f"{sum(r['detected'] for r in g)}/{len(g)}; mean patterns to review: "
                  f"{np.mean([r['witnesses'] for r in rows]):.1f}; majority-vote reduces gap sessions on "
                  f"{sum(r['maj_gap'] < r['d0_gap'] for r in g)}/{len(g)} gapped rules.")
    g = [r for r in allrows if r["gap"]]
    if len(tags) > 1 and g:
        md.append(f"\n## Overall\nGapped (rule, model) pairs: {len(g)}; detected: {sum(r['detected'] for r in g)} "
                  f"({100*np.mean([r['detected'] for r in g]):.0f}%); random testing with the same budget: "
                  f"{100*np.mean([r['p_random'] for r in g]):.0f}% expected.")
    out = HERE / f"results_{'_'.join(tags)}.md"
    out.write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
