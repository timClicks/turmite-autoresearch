# /// script
# requires-python = ">=3.11"
# dependencies = ["polars>=1.0"]
# ///
"""Rev5 review round 4 (R20), POST HOC check, reads committed results only, writes nothing.

Per spec family over band windows k = 16..24: windows with L < 8 and with L < 16 (from *_windows.csv), and windows whose
d/L band [1/16, 1/8) receives no populated d-bin under diag_rev5.py's geometric-midpoint rule (*_dhist.csv), and how many
of those empty windows have L >= 8 (expected 0: with L < 8 every midpoint, the smallest being 1, is >= L/8).
Recipe: uv run --frozen python experiments/active/2026-10-boundary-excursion-durations/scripts/count_r20_windows.py
"""
from pathlib import Path

import polars as pl

RES = Path(__file__).resolve().parents[1] / "results"
out = []
for stem in ("rev4_calib", "rev5_pilot"):
    w = (
        pl.read_csv(RES / f"{stem}_windows.csv")
        .filter(pl.col("k").is_between(16, 24))
        .select("spec", "k", "L")
    )
    d = (
        pl.read_csv(RES / f"{stem}_dhist.csv")
        .filter((pl.col("axis") == "d") & pl.col("k").is_between(16, 24))
        .with_columns(mid=(pl.max_horizontal(pl.col("lo"), 1) * pl.max_horizontal(pl.col("hi"), 1)).sqrt())
        .join(w, on=["spec", "k"])
        .with_columns(in_band=(pl.col("mid") / pl.col("L") >= 1 / 16) & (pl.col("mid") / pl.col("L") < 1 / 8))
        .group_by("spec", "k")
        .agg(populated=(pl.col("in_band") & (pl.col("count") > 0)).any())
    )
    out.append(
        w.join(d, on=["spec", "k"], how="left")
        .with_columns(family=pl.col("spec").str.split("@").list.first().str.split(":").list.first())
        .group_by("family")
        .agg(
            n=pl.len(),
            L_lt_8=(pl.col("L") < 8).sum(),
            L_lt_16=(pl.col("L") < 16).sum(),
            band_1_16_empty=(~pl.col("populated").fill_null(False)).sum(),
            empty_and_L_ge_8=((~pl.col("populated").fill_null(False)) & (pl.col("L") >= 8)).sum(),
            L_min=pl.col("L").min(),
        )
    )
with pl.Config(tbl_rows=-1, tbl_cols=-1):
    print(pl.concat(out).sort("family"))
