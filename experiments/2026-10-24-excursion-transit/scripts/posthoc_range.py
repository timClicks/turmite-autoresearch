# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "polars", "scipy"]
# ///
"""POST HOC (README "Amendment 2"): nu and rho over a depth range that includes the excursions carrying the time.

Same estimator as analyze.stats with the range h <= fac * L, fac in {0.5 (registered), 1, 2} and bins up to 512, applied
to the cohort and, identically, to the simple-random-walk-in-a-disc reference (unstratified truth; the stratified
estimator's bias was calibrated at the registered range only). Seed 2026102403 for the disc world.
"""
import json, sys
from pathlib import Path

import numpy as np
import polars as pl

sys.path.insert(0, str(Path(__file__).resolve().parent))
import analyze as an  # noqa: E402
import calibrate as cal  # noqa: E402

RES = an.RES
EDGES = [4, 8, 16, 32, 64, 128, 256, 512]
SEED = 2026102403


def boot_family(parts, fac, nboot=an.NBOOT):
    rng = np.random.default_rng(SEED)
    keys = sorted(parts)
    reps = []
    for _ in range(nboot):
        pick = [parts[keys[i]] for i in rng.integers(0, len(keys), len(keys))]
        reps.append(an.stats(an.cat(pick), fac=fac, edges=EDGES))
    return {k: an.ci(reps, k) for k in ("nu", "theta_h", "rho")}


def time_share(d: pl.DataFrame) -> dict:
    d = d.with_columns((pl.col("w") * pl.col("base_t")).alias("wt"))
    tot = d["wt"].sum()
    h, L = pl.col("maxdepth"), pl.col("L")
    conds = (
        ("h<4", h < 4),
        ("4<=h<=L/2", (h >= 4) & (h <= L / 2)),
        ("L/2<h<=L", (h > L / 2) & (h <= L)),
        ("h>L", h > L),
    )
    return {lab: float(d.filter(c)["wt"].sum() / tot) for lab, c in conds}


def main() -> None:
    d = an.load("dev")
    parts = {f: an.arrays(d.filter(pl.col("family") == f)) for f in sorted(d["family"].unique())}
    pooled = an.cat(list(parts.values()))
    out = {
        "seed": SEED,
        "edges": EDGES,
        "time_share_by_depth_all": time_share(d),
        "time_share_band0": time_share(d.filter(pl.col("band") == 0)),
        "time_share_band1": time_share(d.filter(pl.col("band") == 1)),
    }
    rng = np.random.default_rng(SEED)
    disc = cal.world_disc(rng)
    n = len(disc["T"])
    z = np.zeros(n)
    dall = dict(stratum=cal.stratify(disc["T"]), w=np.ones(n), h=disc["h"], T=disc["T"], cens=disc["cens"], L=np.full(n, disc["L"]),
                dx=z, dy=z, run=np.zeros(n, int), q0=z, q8=z, q32=z)
    out["disc_L"] = disc["L"]
    out["disc_max_depth_over_L"] = float(disc["h"].max() / disc["L"])
    for fac in (0.5, 1.0, 2.0):
        pt = an.stats(pooled, fac=fac, edges=EDGES)
        dt = an.stats(dall, fac=fac, edges=EDGES)
        keys = ("nu", "theta_h", "nu_minus_theta", "rho", "n_bins", "bin_counts")
        out[f"fac_{fac}"] = dict(
            cohort_point={k: pt[k] for k in keys},
            cohort_ci=boot_family(parts, fac),
            disc_truth={k: dt[k] for k in keys},
        )
    (RES / "posthoc_range.json").write_text(json.dumps(out, indent=1, default=float))
    print(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main()
