# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "polars", "scipy"]
# ///
"""Known-answer calibration of the nu estimator (README "Amendment 1"). usage: calibrate.py [A|B|all]"""
import json, sys
from pathlib import Path

import numpy as np
from scipy.ndimage import distance_transform_cdt

sys.path.insert(0, str(Path(__file__).resolve().parent))
from analyze import stats  # noqa: E402

RES = Path(__file__).resolve().parents[1] / "results"
SEED = 2026102402
REPS, RUNS, K = 200, 72, 48
STRAT_EDGES = (3, 31, 511)


def stratify(T: np.ndarray) -> np.ndarray:
    return np.searchsorted(np.array(STRAT_EDGES), T, side="left")  # <=3:0, 4..31:1, 32..511:2, >=512:3


def sample_run(rng, pool: dict, n_draw: int, run_id: int) -> dict:
    """One simulated run: draw n_draw episodes, keep the first K per stratum, weights N_s / n_s."""
    idx = rng.integers(0, len(pool["T"]), n_draw)
    T, h, cens = pool["T"][idx], pool["h"][idx], pool["cens"][idx]
    st = stratify(T)
    keep, w = [], []
    for s in range(4):
        members = np.flatnonzero(st == s)
        take = members[:K]
        keep.append(take)
        w.append(np.full(len(take), len(members) / max(len(take), 1)))
    keep, w = np.concatenate(keep), np.concatenate(w)
    n = len(keep)
    z = np.zeros(n)
    return dict(stratum=st[keep], w=w, h=h[keep], T=T[keep], cens=cens[keep], L=np.full(n, pool["L"]), dx=z, dy=z,
                run=np.full(n, run_id), q0=T[keep].astype(float), q8=T[keep].astype(float), q32=T[keep].astype(float))


def replicate(rng, pool, n_draw) -> tuple[float, float]:
    runs = [sample_run(rng, pool, n_draw, i) for i in range(RUNS)]
    a = {k: np.concatenate([r[k] for r in runs]) for k in runs[0]}
    naive = dict(a, w=np.ones_like(a["w"]))
    return stats(a)["nu"], stats(naive)["nu"]


def world_planted(rng, nu: float, n: int = 200_000) -> dict:
    h = np.ceil(rng.random(n) ** -1.0).astype(np.int64)  # theta = 1
    T = np.maximum(1, np.round(2 * h**nu * rng.lognormal(0, 0.7, n))).astype(np.int64)
    return dict(T=T, h=h, cens=np.zeros(n, int), L=100.0)


def world_disc(rng, R: int = 102, n: int = 60_000, cap: int = 1 << 19) -> dict:
    g = np.arange(-R - 2, R + 3)
    X, Y = np.meshgrid(g, g, indexing="ij")
    disc = X**2 + Y**2 <= R * R
    inner = disc & np.roll(disc, 1, 0) & np.roll(disc, -1, 0) & np.roll(disc, 1, 1) & np.roll(disc, -1, 1)
    depth = distance_transform_cdt(inner, metric="taxicab")  # 0 on non-inner cells, i.e. on the boundary
    L = disc.sum() / (disc & ~inner).sum()
    starts = np.argwhere(depth == 1)
    pos = starts[rng.integers(0, len(starts), n)].copy()
    T = np.zeros(n, np.int64)
    hmax = np.ones(n, np.int64)
    active = np.arange(n)
    moves = np.array([[1, 0], [-1, 0], [0, 1], [0, -1]])
    t = 0
    while len(active) and t < cap:
        t += 1
        pos[active] += moves[rng.integers(0, 4, len(active))]
        d = depth[pos[active, 0], pos[active, 1]]
        hmax[active] = np.maximum(hmax[active], d)
        T[active] = t
        active = active[d > 0]
    cens = np.zeros(n, int)
    cens[active] = 1
    return dict(T=T, h=hmax, cens=cens, L=float(L))


def pool_stats(pool: dict) -> dict:
    n = len(pool["T"])
    z = np.zeros(n)
    a = dict(stratum=stratify(pool["T"]), w=np.ones(n), h=pool["h"], T=pool["T"], cens=pool["cens"], L=np.full(n, pool["L"]),
             dx=z, dy=z, run=np.zeros(n, int), q0=z, q8=z, q32=z)
    return stats(a)


def main() -> None:
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    rng = np.random.default_rng(SEED)
    out = {"seed": SEED, "reps": REPS, "runs_per_rep": RUNS, "K": K}
    if which in ("A", "all"):
        res = {}
        for nu in (1.0, 1.5, 2.0):
            pool = world_planted(rng, nu)
            tr = pool_stats(pool)["nu"]
            r = np.array([replicate(rng, pool, 4000) for _ in range(REPS)])
            res[str(nu)] = dict(truth_unstratified=tr, weighted_mean=float(r[:, 0].mean()), weighted_sd=float(r[:, 0].std()),
                                naive_mean=float(r[:, 1].mean()), naive_sd=float(r[:, 1].std()),
                                weighted_bias_vs_planted=float(r[:, 0].mean() - nu), naive_bias_vs_planted=float(r[:, 1].mean() - nu))
        out["C_A"] = res
        out["C_A_weighted_pass"] = bool(all(abs(v["weighted_bias_vs_planted"]) <= 0.15 for v in res.values()))
        out["C_A_naive_trap_real"] = bool(any(abs(v["naive_bias_vs_planted"]) > 0.2 for v in res.values()))
    if which in ("B", "all"):
        pool = world_disc(rng)
        tr = pool_stats(pool)
        r = np.array([replicate(rng, pool, 4000) for _ in range(REPS)])
        out["C_B"] = dict(L=pool["L"], censored_share=float(pool["cens"].mean()), truth_nu=tr["nu"], truth_theta_h=tr["theta_h"],
                          truth_bin_counts=tr["bin_counts"], weighted_mean=float(r[:, 0].mean()), weighted_sd=float(r[:, 0].std()),
                          naive_mean=float(r[:, 1].mean()), naive_sd=float(r[:, 1].std()),
                          weighted_bias_vs_truth=float(r[:, 0].mean() - tr["nu"]), naive_bias_vs_truth=float(r[:, 1].mean() - tr["nu"]))
        out["C_B_i_truth_in_1.6_2.4"] = bool(1.6 <= tr["nu"] <= 2.4)
        out["C_B_ii_weighted_bias_le_0.2"] = bool(abs(out["C_B"]["weighted_bias_vs_truth"]) <= 0.2)
    (RES / f"calibration_{which}.json").write_text(json.dumps(out, indent=1, default=float))
    print(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main()
