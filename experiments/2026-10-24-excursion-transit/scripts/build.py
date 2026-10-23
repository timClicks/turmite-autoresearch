# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "polars"]
# ///
"""Join Horvitz-Thompson weights onto the boundary-return-map departures.

usage: build.py RAWDIR NAME [--only PREFIX]
RAWDIR holds <spec>.dep.csv / .rep.csv / .hist.csv from examples/boundary_return_map_sampler.rs
(the only reader of gitignored data; everything downstream reads results/ only).
Writes results/NAME_dep.csv (one row per sampled departure), results/NAME_strata.csv (N_s, n_s per
run and stratum) and results/NAME_inputs.json (sha256 of every raw file read).
Stratum edges on the baseline episode length T: <=3, 4..31, 32..511, >=512; hist bucket k is the bit
length of T, so strata are buckets {1,2}, {3,4,5}, {6..9}, {>=10}.
"""
import argparse, hashlib, json, subprocess
from pathlib import Path

import numpy as np
import polars as pl

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parents[1] / "results"
RADII = (0, 8, 32)
STRATUM_OF_BUCKET = {k: (0 if k <= 2 else 1 if k <= 5 else 2 if k <= 9 else 3) for k in range(0, 25)}


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("raw")
    ap.add_argument("name")
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    raw = Path(a.raw).resolve()
    OUT.mkdir(exist_ok=True)
    files = sorted(raw.glob("*.dep.csv"))
    files = [f for f in files if f.name.startswith(a.only.replace(":", "_").replace("@", "_"))]
    assert files, "no dep files"
    inputs = {}
    deps, reps, hists = [], [], []
    for f in files:
        stem = f.name[: -len(".dep.csv")]
        for kind, acc in (("dep", deps), ("rep", reps), ("hist", hists)):
            p = raw / f"{stem}.{kind}.csv"
            acc.append(pl.read_csv(p))
            inputs[p.name] = sha(p)
    dep, rep, hist = pl.concat(deps), pl.concat(reps), pl.concat(hists)

    # N_s: all departures of the run in the band, per stratum
    hist = hist.with_columns(pl.col("bucket").replace_strict(STRATUM_OF_BUCKET, return_dtype=pl.Int64).alias("stratum"))
    big = hist.filter(pl.col("bucket") >= 23).group_by("spec", "band").agg(pl.col("n").sum().alias("n_ge_cap"))
    N = hist.group_by("spec", "band", "stratum").agg(pl.col("n").sum().alias("N"))
    n = dep.group_by("spec", "band", "stratum").agg(pl.len().alias("n"))
    strata = N.join(n, on=["spec", "band", "stratum"], how="full", coalesce=True).with_columns(
        pl.col("N").fill_null(0), pl.col("n").fill_null(0)
    )
    strata = strata.join(big, on=["spec", "band"], how="left").with_columns(pl.col("n_ge_cap").fill_null(0)).sort("spec", "band", "stratum")
    strata.write_csv(OUT / f"{a.name}_strata.csv")

    # replica summaries at the registered radii
    rr = rep.filter(pl.col("r").is_in(RADII)).group_by("spec", "band", "dep", "r").agg(
        pl.col("t").mean().alias("mean_t"),
        pl.col("t").min().alias("min_t"),
        pl.col("t").max().alias("max_t"),
        pl.col("cens").mean().alias("cens_frac"),
    )
    wide = rr.pivot(on="r", index=["spec", "band", "dep"], values=["mean_t", "min_t", "max_t", "cens_frac"])
    wide = wide.rename({c: c.replace("_t_", "_t_r").replace("cens_frac_", "cens_frac_r").replace('"', "") for c in wide.columns if c not in ("spec", "band", "dep")})
    d = dep.join(strata.select("spec", "band", "stratum", "N", "n"), on=["spec", "band", "stratum"], how="left")
    d = d.with_columns((pl.col("N") / pl.col("n")).alias("w"), (pl.col("area") / pl.col("perim")).alias("L"))
    d = d.join(wide, on=["spec", "band", "dep"], how="left")
    d = d.with_columns(pl.col("spec").str.replace(r"@.*$", "").str.slice(0, 6).alias("family"))
    d = d.sort("spec", "band", "dep")
    d.write_csv(OUT / f"{a.name}_dep.csv")

    meta = {
        "git_head": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip(),
        "raw_dir_name": raw.name,
        "n_runs": int(dep.select(pl.struct("spec", "band")).unique().height),
        "n_departures": dep.height,
        "inputs_sha256": inputs,
    }
    (OUT / f"{a.name}_inputs.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    print(f"{a.name}: {dep.height} departures, {len(files)} spec files, {strata.height} strata rows")


if __name__ == "__main__":
    main()
