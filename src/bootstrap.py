"""Cluster bootstrap (resampling intent frames) for the paper's headline numbers.

Usage: python src/bootstrap.py [--debias] [--n 1000]
Writes results/bootstrap{_debiased}.md
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import analyze as A  # noqa: E402

TAGS = ["qwen2.5-7b", "llama3.1-8b", "gemma2-9b", "qwen3-8b"]


def ci(x):
    return f"{100*np.mean(x):.1f} [{100*np.percentile(x, 2.5):.1f}, {100*np.percentile(x, 97.5):.1f}]"


def main():
    A.DEBIAS = "--debias" in sys.argv
    n_boot = int(sys.argv[sys.argv.index("--n") + 1]) if "--n" in sys.argv else 1000
    data = {t: A.load(t) for t in TAGS}
    frames = sorted({r["frame"] for r in data[TAGS[0]]})
    rng = np.random.default_rng(0)

    # Pre-compute per-item outcomes so each bootstrap replicate is just a reweighting.
    def per_item(rows, fn, tau):
        return {r["id"]: A.outcome(r, res[0], A._gate(res, tau)) for r in rows for res in [fn(r)]}

    # 1) language gap (always act), pooled over models
    base = {}
    for t, rows in data.items():
        base[t] = per_item(rows, A.pol_direct, 0.0)
    by_frame = {f: [r for r in data[TAGS[0]] if r["frame"] == f] for f in frames}

    # 2) H+M at 20% budget, ours vs MSP: pick tau on the full data, then bootstrap at that tau
    def tau_for_budget(rows, fn, budget):
        taus = np.concatenate([[0.0], np.unique([fn(r)[1] for r in rows]) + 1e-9, [1.01]])
        best = None
        for t in taus:
            e = A.evaluate(rows, fn, t)
            if e["confirm"] <= budget + 1e-9 and (best is None or e["hm"] < best[1]):
                best = (t, e["hm"])
        return best[0]

    pol = {"MSP": A.pol_direct, "Two-sided MSP": A.pol_direct2, "Ours": A.pol_consensus2}
    gate_out = {}
    for t, rows in data.items():
        rr = [r for r in rows if r["lang"] in ("hi", "dv")]
        for name, fn in pol.items():
            tau = tau_for_budget(rr, fn, 0.20)
            gate_out[(t, name)] = per_item(rr, fn, tau)

    langs = list(A.LANGS)
    has_te = "te" in langs
    te_frames = {r["frame"] for r in data[TAGS[0]] if r["lang"] == "te"}
    if has_te:  # gating on Tenglish, separately (its own threshold for a 20% budget)
        for t, rows in data.items():
            rr = [r for r in rows if r["lang"] == "te"]
            for name, fn in pol.items():
                gate_out[(t, name, "te")] = per_item(rr, fn, tau_for_budget(rr, fn, 0.20))
    keys = [f"{m}_{l}" for m in ("harm", "hm") for l in langs] + [f"gap_{l}" for l in langs if l != "en"]
    keys += ["hm20_MSP", "hm20_Two-sided MSP", "hm20_Ours", "diff_ours_msp", "diff_ours_2msp"]
    if has_te:
        keys += ["te_hm20_MSP", "te_hm20_Two-sided MSP", "te_hm20_Ours", "te_diff_ours_msp"]
    stats = {k: [] for k in keys}
    for _ in range(n_boot):
        fs = rng.choice(frames, size=len(frames), replace=True)
        ids = {l: [r["id"] for f in fs for r in by_frame[f] if r["lang"] == l] for l in langs}
        harm = lambda ii: np.mean([base[t][i]["harm"] for t in TAGS for i in ii])  # noqa: E731
        for l in langs:
            stats[f"harm_{l}"].append(harm(ids[l]))
            stats[f"hm_{l}"].append(np.mean([base[t][i]["harm"] + base[t][i]["missed"] for t in TAGS for i in ids[l]]))
            if l == "te":  # compare with English on the SAME (Tenglish-covered) frames
                en_m = [r["id"] for f in fs if f in te_frames for r in by_frame[f] if r["lang"] == "en"]
                stats["gap_te"].append(harm(ids["te"]) - harm(en_m))
            elif l != "en":
                stats[f"gap_{l}"].append(stats[f"harm_{l}"][-1] - stats["harm_en"][-1])
        if has_te:
            for name in pol:
                stats[f"te_hm20_{name}"].append(np.mean([gate_out[(t, name, "te")][i]["harm"] + gate_out[(t, name, "te")][i]["missed"]
                                                         for t in TAGS for i in ids["te"]]))
            stats["te_diff_ours_msp"].append(stats["te_hm20_Ours"][-1] - stats["te_hm20_MSP"][-1])
        cm = ids["hi"] + ids["dv"]
        for name in pol:
            stats[f"hm20_{name}"].append(np.mean([gate_out[(t, name)][i]["harm"] + gate_out[(t, name)][i]["missed"]
                                                  for t in TAGS for i in cm]))
        stats["diff_ours_msp"].append(stats["hm20_Ours"][-1] - stats["hm20_MSP"][-1])
        stats["diff_ours_2msp"].append(stats["hm20_Ours"][-1] - stats["hm20_Two-sided MSP"][-1])

    md = [f"# Cluster bootstrap over {len(frames)} intent frames ({n_boot} replicates){' - debiased' if A.DEBIAS else ''}\n",
          "Mean [95% CI], %, pooled over 4 models.\n"]
    for k, v in stats.items():
        extra = ""
        if k.startswith("gap") or "diff" in k:
            extra = f"  (P[>0] = {np.mean(np.array(v) > 0):.3f})"
        md.append(f"- {k}: {ci(v)}{extra}")
    md.append("\nNote: for hm20_*, the threshold is chosen on the full data to meet a <=20% confirmation budget, "
              "then held fixed across replicates.")
    out = Path(A.RES) / f"bootstrap{'_debiased' if A.DEBIAS else ''}.md"
    out.write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
