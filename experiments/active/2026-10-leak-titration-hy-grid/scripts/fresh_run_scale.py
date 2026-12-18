"""Scale ell(EF) of an isolated fresh run (README "Secondary, descriptive: a scaling collapse").

usage (repo root): uv run --frozen python experiments/active/2026-10-leak-titration-hy-grid/scripts/fresh_run_scale.py
Model: an empty plane with one departed cell D = (0, -1). The walker has just stepped north from D onto the
fresh cell (0, 0). On each fresh cell it turns R with probability 1 - EF/2, else L (base R; base L is the mirror
image and has the same length distribution), marks the cell departed and steps on. The run ends when it steps
onto a departed cell. Length = number of fresh cells departed in the run (EF = 0 gives 3: a 2x2 block with D).
Ignores the territory, so it overestimates real fresh runs.
10^6 runs per EF in batches of 10^5, numpy default_rng(20261028) shared across the grid in grid order; runs
capped at 4000 cells (censored count reported). Writes results/fresh_run_scale.csv.
"""
from pathlib import Path

import numpy as np
import polars as pl

EXP = Path(__file__).resolve().parents[1]
N, BATCH, CAP = 1_000_000, 100_000, 4000
DX = np.array([0, 1, 0, -1], dtype=np.int32)
DY = np.array([1, 0, -1, 0], dtype=np.int32)


def batch_lengths(ef: float, n: int, rng: np.random.Generator) -> np.ndarray:
    out = np.full(n, CAP, dtype=np.int64)
    idx = np.arange(n)
    # trajectories of live walkers only: column 0 is D, column j >= 1 the j-th fresh cell
    tx = np.zeros((n, 2), dtype=np.int32)
    ty = np.zeros((n, 2), dtype=np.int32)
    ty[:, 0] = -1
    h = np.zeros(n, dtype=np.int8)
    for m in range(1, CAP + 1):
        left = rng.random(idx.size) < ef / 2
        h = (h + np.where(left, 3, 1)) % 4
        nx = tx[:, m] + DX[h]
        ny = ty[:, m] + DY[h]
        hit = ((tx == nx[:, None]) & (ty == ny[:, None])).any(axis=1)
        out[idx[hit]] = m
        keep = ~hit
        idx, h = idx[keep], h[keep]
        tx = np.concatenate([tx[keep], nx[keep, None]], axis=1)
        ty = np.concatenate([ty[keep], ny[keep, None]], axis=1)
        if idx.size == 0:
            break
    return out


rng = np.random.default_rng(20261028)
rows = []
for i in range(21):
    ef = i / 20
    ln = np.concatenate([batch_lengths(ef, BATCH, rng) for _ in range(N // BATCH)])
    surv = lambda k: float((ln >= k).mean())
    # tail scale: slope of ln survival over lengths 8..40 where both ends have counts
    ks = np.arange(8, 41)
    s = np.array([surv(k) for k in ks])
    ok = s > 0
    xi = float(-1 / np.polyfit(ks[ok], np.log(s[ok]), 1)[0]) if ok.sum() >= 5 else float("nan")
    rows.append(dict(ef=ef, n=ln.size, mean=float(ln.mean()), sd=float(ln.std()), p_ge_10=surv(10),
                     p_ge_20=surv(20), p_ge_50=surv(50), max=int(ln.max()), censored=int((ln >= CAP).sum()),
                     tail_scale_8_40=xi))
    print(rows[-1], flush=True)
pl.DataFrame(rows).write_csv(EXP / "results" / "fresh_run_scale.csv", float_precision=6)
