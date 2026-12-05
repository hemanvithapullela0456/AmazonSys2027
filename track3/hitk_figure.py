"""Hit@k curves for the Track 3 paper: which version pools expose the deployed draft's gap within k reads.

Usage: python track3/hitk_figure.py   -> track3/paper/figures/hitk.{pdf,png}, track3/hitk.json
"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import evaluate as E  # noqa: E402

T = ["qwen2.5-7b", "llama3.1-8b", "gemma2-9b", "qwen3-8b"]
POOLS = {
    "own model (7)": lambda t: [],
    "+ paraphrased rule (14)": lambda t: [f"{t}_para"],
    "all four models (28)": lambda t: [o for o in T if o != t],
    "all models, both texts (56)": lambda t: [o for o in T if o != t] + [f"{o}_para" for o in T],
}
K = np.arange(1, 21)


def main():
    out = {}
    for name, others in POOLS.items():
        rows = [r for t in T for r in E.evaluate_tag(t, others(t))]
        g = [r for r in rows if r["gap"]]
        out[name] = [float(np.mean([r["first_hit"] is not None and r["first_hit"] <= k for r in g])) for k in K]
        out.setdefault("random sessions", [float(np.mean([1 - (1 - r["gap_rate"]) ** k for r in g])) for k in K])
        out.setdefault("random, rule's tool", [float(np.mean([1 - (1 - r["gap_rate_tgt"]) ** k for r in g]))
                                                for k in K])
        print(name, out[name][0], flush=True)
    (HERE / "hitk.json").write_text(json.dumps(out, indent=1), encoding="utf-8")

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(4.6, 2.5))
    style = {"random sessions": ("#999999", ":"), "random, rule's tool": ("#666666", "--")}
    cols = ["#9ecae1", "#6baed6", "#2171b5", "#08306b"]
    for i, (name, ys) in enumerate((k, v) for k, v in out.items() if k not in style):
        ax.plot(K, 100 * np.array(ys), color=cols[i], lw=1.8, label=name, marker="o", ms=2.5)
    for name, (c, ls) in style.items():
        ax.plot(K, 100 * np.array(out[name]), color=c, ls=ls, lw=1.4, label=name)
    ax.set_xlabel("examples read by the reviewer (k)", fontsize=8)
    ax.set_ylabel("gaps exposed (%)", fontsize=8)
    ax.set_xticks([1, 5, 10, 15, 20])
    ax.set_ylim(0, 100)
    ax.tick_params(labelsize=7)
    ax.grid(alpha=0.3)
    ax.legend(fontsize=6.3, loc="lower right", frameon=True)
    fig.tight_layout()
    d = HERE / "paper" / "figures"
    d.mkdir(parents=True, exist_ok=True)
    for ext in ("pdf", "png"):
        fig.savefig(d / f"hitk.{ext}", dpi=200)


if __name__ == "__main__":
    main()
