"""Build and execute the shareable notebook from saved results."""
from pathlib import Path
import nbformat as nb
from nbclient import NotebookClient

EXP = Path(__file__).resolve().parents[1]
book = nb.read(Path(__file__).resolve().parents[4] / "experiments/_template/notebook.ipynb", as_version=4)
md, code = nb.v4.new_markdown_cell, nb.v4.new_code_cell
book.cells = [
md("""# Does RLRLRLLL's downward drift continue at larger areas?

When an ant doubles the area it has visited, cube-root growth predicts that the time needed scales as area to the power 3/2. On 30 December, RLRLRLLL spent progressively less normalized time per doubling. This test asks whether that decline continues on fresh starts at larger areas, and compares forecasts frozen before the run.

See [README.md](README.md) and [the cube-root note](../../../notes/cube-root-hypothesis.md)."""),
md("""## Assumptions and definitions

Cells are counted on first arrival. G is the number of steps from A to 2A discovered cells, divided by A^(3/2). B and U₀ are the departure counts at rank A/2 and rank 1, divided by √A. O compares departures from the oldest A/4 cells with the average over all 2A cells.

Slopes are least-squares fits of log₂ of the mean against log₂ A. Early window: A=2^12..2^17. Late window: A=2^17..2^21. Both ant rules used eight fresh radius-two patches, seeds 20261231201..208. The extended sampler was checked against reference walks on small cases."""),
md("## Provenance"),
code("""import hashlib, random, subprocess
from pathlib import Path
import polars as pl
from IPython.display import Markdown, display

SEED = 20261231
random.seed(SEED)  # Bootstrap resampling was performed by scripts/study.py.
ROOT = next(p for p in [Path.cwd(), *Path.cwd().parents] if (p / "AGENTS.md").exists())
EXP = ROOT / "experiments/active/2026-12-rlrlrlll-large-area"
EVIDENCE = "8a81f6f07d4a90d156ecee8c9ee4f688fceda24c"
head = subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, text=True).strip()
print("execution commit:", head, "| target evidence:", EVIDENCE, "| seed:", SEED)
inputs = [EXP / "specs.csv", ROOT / "experiments/active/2026-12-ranked-local-times/results/target_summary.csv"]
inputs += sorted((EXP / "results").glob("*.csv"))
inputs += [EXP / "results/calibration_gate.txt", EXP / "results/tables.md"]
for p in inputs:
    rel = str(p.relative_to(ROOT))
    committed = subprocess.check_output(["git", "show", "HEAD:" + rel], cwd=ROOT)
    assert committed == p.read_bytes(), rel
    print(hashlib.sha256(committed).hexdigest(), rel)

def read(name):
    return pl.read_csv(EXP / "results" / name)

for stage in ["calibration", "target"]:
    text = (EXP / "results" / f"{stage}-1.provenance.txt").read_text()
    print(stage, *text.splitlines()[:2])
"""),
md("""## Data and method

The Rust sampler records twelve doubling bands, stopping at 2^22 discovered cells or 4,000,000,000 steps. Reproduce with the commands in [README.md](README.md#reproduction-commands). This notebook reads only committed results.

## Calibration"""),
code("""coverage = pl.concat([read("calibration_runs.csv"), read("target_runs.csv")])
display(coverage.group_by(["walker", "status"]).agg(
    pl.len().alias("runs"), pl.col("steps").sum().alias("total_steps")
).sort(["walker", "status"]))
print("Calibration gate:", (EXP / "results/calibration_gate.txt").read_text().strip())
display(read("calibration_verdicts.csv").select(
    "walker", "g_late_slope", "g_late_individual_sd", "alpha_mean", "alpha_sd", "alpha_bias_from_2_3"))
"""),
md("""The rotor and random walk passed the calibration gate and give clearly different slopes. The rotor's finite-window area exponent remains slightly above 2/3; passing calibration does not remove that bias.

## Results"""),
code("""display(read("target_predictions.csv"))
display(read("target_contrast.csv"))
display(Markdown((EXP / "results/tables.md").read_text()))
"""),
md("""P1, P3 and P4 passed; P2 failed because the flat forecast was closer to the observed values than the inverse-log forecast. The decline slowed but did not disappear. These tables do not determine the asymptotic exponent, and the interval for RLRLRLLL's slope crosses the boundary between two registered categories.

## Caveats and controls

Starts are the independent units; SD values are between starts, and the 95% intervals use 4,000 bootstrap resamples of starts. No start was censored or replaced. Absolute forecast errors depend on amplitude as well as shape. Forecast-error columns for other walkers in the saved verdicts are not meaningful, because the forecasts describe only RLRLRLLL. The observation that the maximum fell faster than total duration is descriptive.

## Pruning decisions and reusable negative results

At revision 17547617e488f7d7831a2b47b575991ff7f408a3, the preflight searched RLRLRLLL, RLRLRRL, local time, local-time, departure counts, logarithmic correction, 20261231 and rotor. Nine matching signatures and the exact query are recorded in README and NOTEBOOK. Decision: run all 28 specs, reopening NR-20261230-ranked-local-times only for the new panel. Reserved inputs of PR #57 were excluded.

[NR-20261231-rlrlrlll-log-forecast](../../../notes/pruning-index/entries/NR-20261231-rlrlrlll-log-forecast.md) defers only an identical repetition of the failed forecast.

## What this changes, next steps, open questions

The earlier power-law decline did not continue at the same rate, but RLRLRLLL still differs from the comparator over this range. A future registered test could fit amplitudes on an early window and compare later shapes, tracking the busiest cell separately. No further run was made."""),
]
NotebookClient(book, timeout=120, kernel_name="python3", resources={"metadata": {"path": str(EXP)}}).execute()
nb.write(book, EXP / "notebook.ipynb")
