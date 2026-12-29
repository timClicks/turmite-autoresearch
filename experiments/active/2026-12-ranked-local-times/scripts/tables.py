"""Generate descriptive tables from committed aggregate results."""
from pathlib import Path
import polars as pl

EXP = Path(__file__).resolve().parents[1]
RES = EXP / "results"

def main():
    v = pl.concat([pl.read_csv(RES / f"{s}_verdicts.csv", schema_overrides=None) 
                   for s in ["calibration", "target"]], how="vertical_relaxed")
    s = pl.concat([pl.read_csv(RES / f"{st}_summary.csv") for st in ["calibration", "target"]])
    b = pl.read_csv(RES / "target_bands.csv")

    def num(x, d=3):
        return "—" if x is None else f"{float(x):.{d}f}"

    lines = [
        "| Walker | Complete | B ratio | U₀ ratio | G ratio | O early → late | O late SD | P1/P2/P3/P4 |",
        "|---|---:|---:|---:|---:|---:|---:|---|",
    ]
    for r in v.iter_rows(named=True):
        o = next((x for x in s.iter_rows(named=True) if x["walker"] == r["walker"] and x["a"] == 131072), None)
        verdict = "/".join({"pass": "✓", "fail": "✗", "inconclusive": "?"}[r[p]] for p in ["P1", "P2", "P3", "P4"])
        lines.append(
            f'| {r["walker"]} | {r["complete"]}/{r["total"]} | {num(r["b_ratio"])} | {num(r["u0_ratio"])} | '
            f'{num(r["g_ratio"])} | {num(r["o_early"])} → {num(r["o_late"])} | '
            f'{num(o["o_sd"]) if o else "—"} | {verdict} |'
        )
    lines += [
        "",
        "Individual starts satisfying each criterion (out of completed starts):",
        "",
        "| Walker | P1 | P2 | P3 | P4 | SD of paired B ratios | SD of paired U₀ ratios | SD of paired G ratios | SD of paired O ratios |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for r in v.iter_rows(named=True):
        lines.append("| " + r["walker"] + " | " + " | ".join(
            [str(r[p + "_starts"]) for p in ["P1", "P2", "P3", "P4"]]
            + [num(r[m + "_paired_sd"]) for m in ["b", "u0", "g", "o"]]
        ) + " |")
    lines += [
        "",
        "Post hoc description of every start of RLLRRLLLLLLL in the final band A=131072:",
        "",
        "| Seed | Duration | B | U₀ | G | O | Zero-departure fraction | Box side / √(2A) |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for r in b.filter((pl.col("walker") == "RLLRRLLLLLLL") & (pl.col("a") == 131072)).sort("seed").iter_rows(named=True):
        lines.append(f'| {r["seed"]} | {r["duration"]} | ' + " | ".join(num(r[m]) for m in ["b", "u0", "g", "o", "z", "box"]) + " |")
    lines += [
        "",
        "RLRLRLLL across all recorded bands (mean ± between-start SD, six starts):",
        "",
        "| A | B | U₀ | G | O |",
        "|---:|---:|---:|---:|---:|",
    ]
    for r in s.filter(pl.col("walker") == "RLRLRLLL").sort("a").iter_rows(named=True):
        lines.append(f'| {r["a"]} | ' + " | ".join(f'{num(r[m+"_mean"])} ± {num(r[m+"_sd"])}' for m in ["b", "u0", "g", "o"]) + " |")
    (RES / "tables.md").write_text(chr(10).join(lines) + chr(10))

if __name__ == "__main__":
    main()
