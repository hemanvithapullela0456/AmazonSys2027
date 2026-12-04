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


def minimal_witnesses(mask, S, parent, sig=None):
    """Flagged sessions that stay flagged only with all their calls: no flagged proper prefix and
    no flagged session obtained by deleting an earlier call. These are what a reviewer reads.
    With sig (per-session disagreement signature = which versions permit it), a shorter session only
    subsumes a longer one if it shows the SAME disagreement (signature-minimality)."""
    index = _index(S)
    same = (lambda j, i: mask[j]) if sig is None else (lambda j, i: mask[j] and sig[j] == sig[i])
    idx = []
    for i in np.nonzero(mask)[0]:
        p, ok = parent[i], True
        while p >= 0:
            if same(p, i):
                ok = False
                break
            p = parent[p]
        if ok:
            ok = not any(same(index[d], i) for d in _deletions(S[i]) if d in index)
        if ok:
            idx.append(i)
    return idx


_PERM_CACHE = {}


def _perm(code):
    if code not in _PERM_CACHE:
        try:
            _PERM_CACHE[code] = permitted(compile_policy(code))
        except Exception:  # noqa: BLE001 - uncompilable / unsafe draft
            _PERM_CACHE[code] = None
    return _PERM_CACHE[code]


def evaluate_tag(tag, others=(), others_greedy_only=False):
    """others: tags of OTHER models whose drafts join the version pool (heterogeneous N-version).
    The deployed draft d0 is always this model's greedy draft."""
    drafts = json.loads((HERE / "drafts" / f"{tag}.json").read_text(encoding="utf-8"))
    extra = [json.loads((HERE / "drafts" / f"{o}.json").read_text(encoding="utf-8")) for o in others]
    S, parent = session_table()
    rows = []
    for name, text, gold_fn in RULES:
        gold = permitted(gold_fn)
        perms, n_fail = [], 0
        for code in drafts[name]["code"] + [c for d in extra for c in (d[name]["code"][:1] if others_greedy_only else d[name]["code"])]:
            perms.append(_perm(code))
            n_fail += perms[-1] is None
        if perms[0] is None:  # deployed draft unusable: count as fully blocking (no utility)
            perms[0] = np.zeros(len(S), dtype=bool)
        P = np.array([p for p in perms if p is not None])
        d0 = perms[0]
        G = d0 != gold
        under, over = d0 & ~gold, ~d0 & gold
        F = ~(P.all(0) | (~P).all(0))
        maj = P.mean(0) > 0.5
        sig = np.packbits(P, axis=0).T.copy().view(np.uint8)
        sig = [bytes(r) for r in sig]
        # a reviewer reads ONE representative per pattern (tool/order sequence, ignoring amounts and
        # timing) and spots the gap only if that representative exhibits it
        def review(wit):
            pats = {}
            for i in wit:
                pats.setdefault(tuple((c.tool, c.order) for c in S[i]), []).append(i)
            reps = [v[0] for v in pats.values()]
            hits = [i for i in reps if G[i]]
            return len(pats), len(hits), hits
        budget, n_hit_del, hits_del = review(minimal_witnesses(F, S, parent))
        budget_sig, n_hit_sig, hits_sig = review(minimal_witnesses(F, S, parent, sig))
        # ranked review: score each signature-minimal witness by how strongly the other versions
        # outvote the deployed draft (fraction disagreeing with d0); one representative per pattern,
        # patterns read in descending score (ties: shorter first). Gap found within the top-k reads?
        others = P[1:] if len(P) > 1 else P
        vote = (others != d0[None, :]).mean(0)
        best = {}
        for i in minimal_witnesses(F, S, parent, sig):
            k = tuple((c.tool, c.order) for c in S[i])
            if k not in best or (vote[i], -len(S[i])) > (vote[best[k]], -len(S[best[k]])):
                best[k] = i
        ranked = sorted(best.values(), key=lambda i: (-vote[i], len(S[i]), i))
        # targeted-random baseline: sessions ending in a tool the rule restricts (known from the rule text;
        # derived here as tools whose final call gold ever blocks)
        last = np.array([x[-1].tool for x in S])
        blocked_last = np.zeros(len(S), dtype=bool)
        blocked_last[parent < 0] = ~gold[parent < 0]
        has_par = parent >= 0
        blocked_last[has_par] = gold[parent[has_par]] & ~gold[has_par]
        tgt = np.isin(last, np.unique(last[blocked_last]))
        gap_rate_tgt = float(G[tgt].mean()) if tgt.any() else 0.0
        first_hit = next((r + 1 for r, i in enumerate(ranked) if G[i]), None)
        hit_wit = [i for i in ranked if G[i]][:1] or hits_sig or hits_del
        p_rand = 1 - (1 - G.mean()) ** budget if budget else 0.0
        p_rand_sig = 1 - (1 - G.mean()) ** budget_sig if budget_sig else 0.0
        rows.append(dict(
            rule=name, n_versions=len(P), n_fail=n_fail,
            gap=int(G.any()), under=int(under.sum()), over=int(over.sum()),
            detected=int((G & F).any()), recall=float((G & F).sum() / G.sum()) if G.any() else float("nan"),
            under_recall=float((under & F).sum() / under.sum()) if under.any() else float("nan"),
            flagged=int(F.sum()), witnesses=budget, witness_hits=n_hit_del,
            witnesses_sig=budget_sig, first_hit=first_hit, gap_rate=float(G.mean()), gap_rate_tgt=gap_rate_tgt, witness_hits_sig=n_hit_sig, p_random_sig=float(p_rand_sig),
            maj_gap=int((maj != gold).sum()), d0_gap=int(G.sum()), p_random=float(p_rand),
            example=" -> ".join(str(c) for c in S[hit_wit[0]]) if hit_wit else ""))
    return rows


def main():
    cross = "--cross" in sys.argv or "--cross-greedy" in sys.argv
    greedy = "--cross-greedy" in sys.argv
    tags = [a for a in sys.argv[1:] if not a.startswith("--")]
    md = ["# Track 3: N-version disagreement search for spec gaps\n"]
    allrows = []
    with_para = "--with-para" in sys.argv    # pool = own drafts + own drafts from paraphrased rule text
    one_other = "--one-other" in sys.argv    # pool = own drafts + ONE other model's drafts (avg over partners)
    for t in tags:
        if with_para:
            rows = evaluate_tag(t, [f"{t}_para"])
        elif one_other:
            rows = [r for o in tags if o != t for r in evaluate_tag(t, [o])]
        else:
            rows = evaluate_tag(t, [o for o in tags if o != t] if cross else (), greedy)
        allrows += rows
        md.append(f"\n## {t}\n")
        md.append("| rule | versions (fail) | d0 gap sessions (under/over) | detected | recall | under-recall "
                  "| patterns to review (rep. shows gap) | sig-minimal patterns (rep. shows gap) | majority gap "
                  "| random@budget | example witness |")
        md.append("|---|---|---|---|---|---|---|---|---|---|---|")
        for r in rows:
            md.append(f"| {r['rule']} | {r['n_versions']} ({r['n_fail']}) | {r['d0_gap']} ({r['under']}/{r['over']}) | "
                      f"{'yes' if r['detected'] else ('-' if not r['gap'] else 'NO')} | {r['recall']:.2f} | "
                      f"{r['under_recall']:.2f} | {r['witnesses']} ({r['witness_hits']}) | "
                      f"{r['witnesses_sig']} ({r['witness_hits_sig']}) | {r['maj_gap']} | "
                      f"{r['p_random']:.2f} | {r['example']} |")
        g = [r for r in rows if r["gap"]]
        md.append(f"\nRules whose deployed draft has a gap: {len(g)}/{len(rows)}; detected by disagreement: "
                  f"{sum(r['detected'] for r in g)}/{len(g)}; surfaced to a reviewer (deletion-minimal / "
                  f"signature-minimal): {sum(r['witness_hits'] > 0 for r in g)}/{sum(r['witness_hits_sig'] > 0 for r in g)}"
                  f"; mean patterns to review: "
                  f"{np.mean([r['witnesses'] for r in rows]):.1f} / {np.mean([r['witnesses_sig'] for r in rows]):.1f}; majority-vote reduces gap sessions on "
                  f"{sum(r['maj_gap'] < r['d0_gap'] for r in g)}/{len(g)} gapped rules.")
    g = [r for r in allrows if r["gap"]]
    if g:
        md.append("\n## Ranked review: gap surfaced within the first k examples read\n")
        md.append("Disagreement witnesses are signature-minimal, one per tool/order pattern, ranked by the fraction "
                  "of other versions that outvote the deployed draft. Random = k sessions drawn uniformly from the "
                  "bounded session space (expected detection 1-(1-gap rate)^k), averaged over gapped (rule, model) pairs.\n")
        md.append("| k | N-version ranked | random sessions | random sessions ending in the rule's tool |")
        md.append("|---|---|---|---|")
        for k in (1, 3, 5, 10, 20):
            ours = np.mean([r["first_hit"] is not None and r["first_hit"] <= k for r in g])
            rnd = np.mean([1 - (1 - r["gap_rate"]) ** k for r in g])
            tg = np.mean([1 - (1 - r["gap_rate_tgt"]) ** k for r in g])
            md.append(f"| {k} | {100*ours:.0f}% | {100*rnd:.0f}% | {100*tg:.0f}% |")
        md.append(f"\nGapped (rule, model) pairs: {len(g)}; any flagged gap session: {100*np.mean([r['detected'] for r in g]):.0f}%; "
                  f"never surfaced by any witness: {sum(r['first_hit'] is None for r in g)} "
                  f"({', '.join(r['rule'] for r in g if r['first_hit'] is None)}).")
    out = HERE / f"results_{'_'.join(tags)}{('_crossgreedy' if greedy else '_cross') if cross else ''}{'_withpara' if with_para else ''}{'_oneother' if one_other else ''}.md"
    out.write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
