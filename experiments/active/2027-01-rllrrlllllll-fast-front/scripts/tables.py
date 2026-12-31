"""Generate descriptive tables from saved aggregate results."""
from pathlib import Path
import polars as pl

EXP = Path(__file__).resolve().parents[1]
RES = EXP / "results"


def fmt(x, digits=3):
    if x is None or (isinstance(x, float) and x != x):
        return "—"
    return f"{x:.{digits}f}"


def ms(r, m):
    return f'{fmt(r[m+"_mean"])} ± {fmt(r[m+"_sd"])}'


def main():
    v = pl.concat([pl.read_csv(RES / f"{s}_verdicts.csv") for s in ["calibration", "target"]],
                  how="vertical_relaxed")
    bands = pl.read_csv(RES / "target_bands.csv")
    ind = pl.read_csv(RES / "target_individual.csv")
    summary = pl.read_csv(RES / "target_summary.csv")
    lines = [
        "| Walker | Complete | Starts entering F | Wilson 95% interval | G slope, k=12..18 | Final box | Area exponent ± SD |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for r in v.iter_rows(named=True):
        lines.append(f'| {r["walker"]} | {r["complete"]}/{r["total"]} | {r["entered"]}/{r["complete"]} | '
                     f'[{r["entered_ci_low"]:.3f}, {r["entered_ci_high"]:.3f}] | {r["g_slope"]:.4f} | '
                     f'{r["final_box"]:.3f} | {r["alpha_mean"]:.4f} ± {r["alpha_sd"]:.4f} |')

    lines += ["", "Every RLLRRLLLLLLL baseline start. F marks a compact-fast band, dots mark other bands, from k=10 to k=18. Remaining columns describe the final band.", "",
              "| Seed | Bands k=10..18 | E | L | S | O | Z | V2 | N | Q | Box | Area exponent |",
              "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    base = ind.filter((pl.col("walker") == "RLLRRLLLLLLL") & (pl.col("arm") == "base")).sort("seed")
    for r in base.iter_rows(named=True):
        own = bands.filter((pl.col("walker") == "RLLRRLLLLLLL") & (pl.col("arm") == "base") & (pl.col("seed") == r["seed"])).sort("k")
        seq = "".join("F" if x else "." for x in own["fast"])
        lines.append(f'| {r["seed"]} | `{seq}` | {r["E"]} | {r["L"]} | ' +
                     " | ".join(fmt(r["final_"+m]) for m in ["s","o","z","v2","n","q","box"]) +
                     f' | {fmt(r["alpha"])} |')

    lines += ["", "Final band k=18, RLLRRLLLLLLL baseline, mean ± between-start SD:", "",
              "| Final group | Starts | S | O | V2 | N | Q | Two largest colour fractions |",
              "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for r in summary.filter((pl.col("walker") == "RLLRRLLLLLLL") & (pl.col("k") == 18)).iter_rows(named=True):
        lines.append(f'| {r["group"]} | {r["starts"]} | ' + " | ".join(ms(r,m) for m in ["s","o","v2","n","q","top2"]) + " |")

    lines += ["", "Paired interventions:", "",
              "| Seed | Branch | Edit after k | Baseline final F | Branch final F | Baseline final S | Branch final S |",
              "|---|---|---:|---:|---:|---:|---:|"]
    pairs = pl.read_csv(RES / "target_interventions.csv").sort(["arm","seed"])
    for r in pairs.iter_rows(named=True):
        lines.append(f'| {r["seed"]} | {r["arm"]} | {r["edit_k"]} | {r["base_final_fast"]} | {r["branch_final_fast"]} | '
                     f'{fmt(r["base_final_s"])} | {fmt(r["branch_final_s"])} |')

    # Post hoc description: compare final outcomes within mixed-defect pairs.
    mixed = pairs.filter(pl.col("arm") == "mixed_defect")
    a = mixed.filter((pl.col("base_final_fast") == 1) & (pl.col("branch_final_fast") == 1)).height
    b = mixed.filter((pl.col("base_final_fast") == 1) & (pl.col("branch_final_fast") == 0)).height
    c = mixed.filter((pl.col("base_final_fast") == 0) & (pl.col("branch_final_fast") == 1)).height
    d = mixed.filter((pl.col("base_final_fast") == 0) & (pl.col("branch_final_fast") == 0)).height
    lines += ["", f"Mixed-defect pairs, descriptive: both final F {a}; baseline only {b}; branch only {c}; neither {d}."]

    lines += ["", "Post hoc difference between each fast-defect branch and its baseline after the edit:", "",
              "| Seed | k | Baseline duration | Branch duration | Difference | Baseline box | Branch box |",
              "|---|---:|---:|---:|---:|---:|---:|"]
    fd = bands.filter(pl.col("arm") == "fast_defect").sort(["seed","k"])
    for r in fd.iter_rows(named=True):
        edits = fd.filter((pl.col("seed") == r["seed"]) & (pl.col("edit") >= 0))["k"].to_list()
        if edits and r["k"] > edits[0]:
            o = bands.filter((pl.col("arm") == "base") & (pl.col("walker") == r["walker"]) &
                             (pl.col("seed") == r["seed"]) & (pl.col("k") == r["k"])).row(0,named=True)
            lines.append(f'| {r["seed"]} | {r["k"]} | {o["duration"]} | {r["duration"]} | '
                         f'{r["duration"]-o["duration"]} | {o["box"]:.6f} | {r["box"]:.6f} |')
    (RES / "tables.md").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
