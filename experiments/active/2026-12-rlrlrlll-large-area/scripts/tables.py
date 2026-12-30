"""Generate descriptive tables from saved aggregate results."""
from pathlib import Path
import importlib.util
import math
import polars as pl

EXP = Path(__file__).resolve().parents[1]
RES = EXP / "results"
spec = importlib.util.spec_from_file_location("study", EXP / "scripts/study.py")
study = importlib.util.module_from_spec(spec)
spec.loader.exec_module(study)


def main():
    v = pl.concat([pl.read_csv(RES / f"{s}_verdicts.csv") for s in ["calibration", "target"]],
                  how="vertical_relaxed")
    s = pl.read_csv(RES / "target_summary.csv")
    ind = pl.read_csv(RES / "target_individual.csv")
    lines = [
        "| Walker | Complete | G early slope | G late slope | 95% bootstrap interval | SD of individual late G slopes | B late slope | U₀ late slope | Late area exponent ± SD |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for r in v.iter_rows(named=True):
        lines.append(
            f'| {r["walker"]} | {r["complete"]}/{r["total"]} | {r["g_early_slope"]:.4f} | '
            f'{r["g_late_slope"]:.4f} | [{r["g_late_ci_low"]:.4f}, {r["g_late_ci_high"]:.4f}] | '
            f'{r["g_late_individual_sd"]:.4f} | {r["b_late_slope"]:.4f} | {r["u0_late_slope"]:.4f} | '
            f'{r["alpha_mean"]:.4f} ± {r["alpha_sd"]:.4f} |')
    lines += ["", "RLRLRLLL across recorded bands (mean ± between-start SD, eight starts):", "",
              "| k, A=2^k | G observed | F-flat | F-power | F-log | F-correction | B | U₀ | O |",
              "|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for r in s.filter((pl.col("walker") == "RLRLRLLL") & (pl.col("a") >= 2**17)).sort("a").iter_rows(named=True):
        k = int(math.log2(r["a"]))
        fs = " | ".join(f"{float(study.forecast(n, [k])[0]):.4f}" for n in ["flat", "power", "log", "correction"])
        lines.append(f'| {k} | {r["g_mean"]:.4f} ± {r["g_sd"]:.4f} | {fs} | ' +
                     " | ".join(f'{r[m+"_mean"]:.3f} ± {r[m+"_sd"]:.3f}' for m in ["b", "u0", "o"]) + " |")
    t = v.filter(pl.col("walker") == "RLRLRLLL").row(0, named=True)
    lines += ["", "RLRLRLLL forecast error over k=18..21 (RMSE of log ratios):", "",
              "| F-flat | F-power | F-log | F-correction |",
              "|---:|---:|---:|---:|",
              "| " + " | ".join(f'{t["forecast_error_"+n]:.4f}' for n in ["flat", "power", "log", "correction"]) + " |",
              "", "Individual RLRLRLLL starts:", "",
              "| Seed | G early slope | G late slope | B late slope | U₀ late slope | Final G | Final O |",
              "|---:|---:|---:|---:|---:|---:|---:|"]
    for r in ind.filter(pl.col("walker") == "RLRLRLLL").sort("seed").iter_rows(named=True):
        lines.append(f'| {r["seed"]} | ' + " | ".join(
            f'{r[m]:.4f}' for m in ["g_early_slope", "g_late_slope", "b_late_slope", "u0_late_slope", "g_final", "o_final"]) + " |")
    (RES / "tables.md").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
