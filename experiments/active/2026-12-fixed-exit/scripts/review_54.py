#!/usr/bin/env python3
"""Reproduce the summary statistics added in the #54 review clarification."""

from __future__ import annotations

import argparse
import math
from pathlib import Path

import numpy as np
import polars as pl

ROOT = Path(__file__).resolve().parents[1]
JOINT_CSV = ROOT / "results" / "joint.csv"
OUT_CSV = ROOT / "results" / "review_54.csv"

FOCAL_RULE = "RLLLRRLRRRLR"
COMP_RULE = "RLRLLLLLLRLR"
BOOT_SEED = 20261225
BOOT_RESAMPLES = 100_000
# Two-sided 95% critical value for Student's t with df = 15 (n = 16 starts).
T_CRIT_DF15 = 2.131449545559323


def compute_table() -> pl.DataFrame:
    joint = pl.read_csv(JOINT_CSV)
    focal = joint.filter(pl.col("rule") == FOCAL_RULE).sort("seed")
    comp = joint.filter(pl.col("rule") == COMP_RULE).sort("seed")
    if focal.height != 16 or comp.height != 16:
        raise ValueError(f"Expected 16 focal and 16 comparator starts, got {focal.height} and {comp.height}")
    for label, sub in (("focal", focal), ("comparator", comp)):
        bad = sub.filter((pl.col("status") != "done") | (pl.col("ok") != 1))
        if bad.height > 0:
            raise ValueError(f"{label} contains {bad.height} non-ok or incomplete row(s)")

    n = focal.height
    area_ae = focal["area_ae"].to_numpy()
    turn_ae = focal["turn_ae"].to_numpy()
    gain_ae = focal["gain_ae"].to_numpy()
    gain_loss = focal["gain_loss"].to_numpy()
    t_stat = float(gain_ae.mean() / (gain_ae.std(ddof=1) / math.sqrt(n)))

    p0 = focal["natural0"].to_numpy()
    p1 = focal["natural1"].to_numpy()
    n0 = focal["n0"].to_numpy()
    n1 = focal["n1"].to_numpy()
    var_bin = p0 * (1.0 - p0) / n0 + p1 * (1.0 - p1) / n1
    se_bin = np.sqrt(var_bin)
    floor_mae = math.sqrt(2.0 / math.pi) * math.sqrt(float(var_bin.mean()))

    area_err = focal["natural"].to_numpy() - focal["area"].to_numpy()
    turn_err = focal["natural"].to_numpy() - focal["turn"].to_numpy()
    excess_rms_area = math.sqrt(max(0.0, float((area_err ** 2).mean() - var_bin.mean())))
    excess_rms_turn = math.sqrt(max(0.0, float((turn_err ** 2).mean() - var_bin.mean())))

    sp = focal["SP"].to_numpy()
    tp = focal["TP"].to_numpy()
    ts = tp - sp
    ratio = float(sp.mean() / tp.mean())

    rng = np.random.default_rng(BOOT_SEED)
    idx = rng.integers(0, n, size=(BOOT_RESAMPLES, n))
    boot = sp[idx].mean(axis=1) / tp[idx].mean(axis=1)
    boot_lo, boot_hi = (float(x) for x in np.quantile(boot, [0.025, 0.975]))

    cov = np.cov(sp, tp, ddof=1) / n
    grad = np.array([1.0 / tp.mean(), -sp.mean() / (tp.mean() ** 2)])
    se_delta = math.sqrt(float(grad @ cov @ grad))
    corr_sp_tp = float(np.corrcoef(sp, tp)[0, 1])
    delta_lo = ratio - T_CRIT_DF15 * se_delta
    delta_hi = ratio + T_CRIT_DF15 * se_delta

    comp_nat = comp["natural"].to_numpy()

    rows = [
        ("focal_n_starts", float(n), "joint.csv"),
        ("focal_area_mae", float(area_ae.mean()), "joint.csv"),
        ("focal_turn_mae", float(turn_ae.mean()), "joint.csv"),
        ("focal_mae_gain_mean", float(gain_ae.mean()), "joint.csv"),
        ("focal_mae_gain_sd", float(gain_ae.std(ddof=1)), "joint.csv"),
        ("focal_mae_gain_wins", float((gain_ae > 0).sum()), "joint.csv"),
        ("focal_mae_gain_t", t_stat, "joint.csv"),
        ("focal_brier_gain_mean", float(gain_loss.mean()), "joint.csv"),
        ("focal_brier_gain_sd", float(gain_loss.std(ddof=1)), "joint.csv"),
        ("focal_brier_gain_wins", float((gain_loss > 0).sum()), "joint.csv"),
        ("focal_n0_min", float(n0.min()), "joint.csv"),
        ("focal_n0_max", float(n0.max()), "joint.csv"),
        ("focal_n1_min", float(n1.min()), "joint.csv"),
        ("focal_n1_max", float(n1.max()), "joint.csv"),
        ("focal_binomial_se_min", float(se_bin.min()), "joint.csv"),
        ("focal_binomial_se_max", float(se_bin.max()), "joint.csv"),
        ("focal_perfect_forecast_mae_floor", floor_mae, "joint.csv"),
        ("focal_excess_rms_area", excess_rms_area, "joint.csv"),
        ("focal_excess_rms_turn", excess_rms_turn, "joint.csv"),
        ("focal_sp_mean", float(sp.mean()), "joint.csv"),
        ("focal_tp_mean", float(tp.mean()), "joint.csv"),
        ("focal_t_minus_s_mean", float(ts.mean()), "joint.csv"),
        ("focal_t_minus_s_sd", float(ts.std(ddof=1)), "joint.csv"),
        ("focal_t_minus_s_pos", float((ts > 0).sum()), "joint.csv"),
        ("focal_ratio_sp_over_tp", ratio, "joint.csv"),
        ("focal_ratio_boot95_lo", boot_lo, f"default_rng({BOOT_SEED}),{BOOT_RESAMPLES}"),
        ("focal_ratio_boot95_hi", boot_hi, f"default_rng({BOOT_SEED}),{BOOT_RESAMPLES}"),
        ("focal_ratio_corr_sp_tp", corr_sp_tp, "joint.csv"),
        ("focal_ratio_delta95_lo", delta_lo, "sample_cov,t_df15"),
        ("focal_ratio_delta95_hi", delta_hi, "sample_cov,t_df15"),
        ("comp_natural_decline_mean", float(comp_nat.mean()), "joint.csv"),
        ("comp_natural_decline_sd", float(comp_nat.std(ddof=1)), "joint.csv"),
    ]
    return pl.DataFrame(
        {
            "metric": [r[0] for r in rows],
            "value": [f"{r[1]:.8f}" for r in rows],
            "note": [r[2] for r in rows],
        }
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify results/review_54.csv matches recomputed values")
    args = parser.parse_args()

    df = compute_table()
    csv_text = df.write_csv()
    if args.check:
        if not OUT_CSV.exists():
            raise SystemExit(f"Missing {OUT_CSV}")
        existing = OUT_CSV.read_text(encoding="utf-8")
        if existing != csv_text:
            raise SystemExit(f"{OUT_CSV} is out of date; run review_54.py without --check")
        print(f"OK: {OUT_CSV} matches ({df.height} rows)")
    else:
        OUT_CSV.write_text(csv_text, encoding="utf-8")
        print(f"Wrote {OUT_CSV} ({df.height} rows)")


if __name__ == "__main__":
    main()
