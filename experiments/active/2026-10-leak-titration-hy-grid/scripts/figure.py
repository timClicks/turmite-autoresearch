"""Figure: crossing curves Phi(EF, W) per window (finite-size-scaling view) and mean beta_W, both bases.

usage (repo root): uv run --frozen python experiments/active/2026-10-leak-titration-hy-grid/scripts/figure.py
Reads results/curves.csv, results/fits.csv and results/conditions.csv (written by analyse.py); writes
results/fig_titration.png. No randomness.
"""
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import polars as pl

EXP = Path(__file__).resolve().parents[1]
RES = Path(sys.argv[1]) if len(sys.argv) > 1 else EXP / "results"
cur = pl.read_csv(RES / "curves.csv")
fits = pl.read_csv(RES / "fits.csv")
cond = pl.read_csv(RES / "conditions.csv")
WINS = ["W1", "W2", "W3", "W4"]
LABEL = {"W1": "t 2^14-2^17", "W2": "2^18-2^21", "W3": "2^22-2^25", "W4": "2^26-2^29"}
COL = dict(zip(WINS, ["#c6dbef", "#6baed6", "#2171b5", "#08306b"]))

fig, ax = plt.subplots(2, 2, figsize=(10, 7.5), sharex=True)
for j, (base, coh) in enumerate((("R", "all6"), ("L", "nonhwy4"))):
    for w in WINS:
        c = cur.filter((pl.col("base") == base) & (pl.col("variant") == "primary") & (pl.col("cohort") == coh)
                       & (pl.col("window") == w) & (pl.col("n") > 0)).sort("ef")
        f = fits.filter((pl.col("base") == base) & (pl.col("variant") == "primary") & (pl.col("cohort") == coh)
                        & (pl.col("window") == w)).row(0, named=True)
        ax[0, j].plot(c["ef"], c["phi"], "o", ms=3.5, color=COL[w])
        e, wd = f["ef_star"], f["width"]
        if e is not None and wd is not None and np.isfinite(e) and np.isfinite(wd):
            x = np.linspace(0, 1, 201)
            ax[0, j].plot(x, 1 / (1 + np.exp(-(x - e) / wd)), "-", color=COL[w],
                          label=f"{LABEL[w]}: EF* {e:.2f}")
        else:
            ax[0, j].plot([], [], "-", color=COL[w], label=f"{LABEL[w]}: EF* {e}")
        m = cond.filter((pl.col("base") == base) & (pl.col("window") == w)).sort("ef")
        ax[1, j].plot(m["ef"], m["beta"], "o-", ms=3.5, color=COL[w], label=LABEL[w])
    ax[0, j].axhline(0.5, color="grey", lw=0.6, ls=":")
    ax[0, j].set_title(f"base {base} ({'6 rules' if coh == 'all6' else '4 non-highway rules'})")
    ax[0, j].set_ylabel("Phi: fraction non-compact")
    ax[0, j].legend(fontsize=7, loc="lower right")
    ax[1, j].axhline(0.70, color="grey", lw=0.6, ls=":")
    ax[1, j].set_ylabel("mean beta_W (complete runs, all 6 rules)")
    ax[1, j].set_xlabel("EF (leak probability on fresh cells)")
    ax[1, j].legend(fontsize=7, loc="lower right")
fig.suptitle("Leak titration: do the crossing curves stay put (threshold) or slide (crossover)?")
fig.tight_layout()
fig.savefig(RES / "fig_titration.png", dpi=130)
print("wrote", RES / "fig_titration.png")
