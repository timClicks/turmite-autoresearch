"""Build and execute the shareable notebook from saved results."""
from pathlib import Path
import nbformat as nb
from nbclient import NotebookClient

EXP = Path(__file__).resolve().parents[1]
book = nb.read(Path(__file__).resolve().parents[4] / "experiments/_template/notebook.ipynb", as_version=4)
md, code = nb.v4.new_markdown_cell, nb.v4.new_code_cell
book.cells = [
md("""# Do ants need a heavy tail in their departure counts?

When a growing ant doubles the number of cells it has visited, how are its moves distributed? The proposed cube-root bounds allow a few cells to receive many more visits than the rest. Here we test whether the busiest cells stay on the same square-root-of-area scale as the bulk, and whether the ant still visits its oldest cells.

See [README.md](README.md) and [the cube-root note](../../../notes/cube-root-hypothesis.md)."""),
md("""## Assumptions and definitions

Visited cells are counted on first arrival, including the origin and initially coloured patch cells. A departure is a read of the current cell. At the arrival that discovers cell 2A, the interval ends before that cell is read. B is the departure count at rank A/2 divided by √A; U₀ is the maximum divided by √A; G is duration divided by A^(3/2). O compares the mean departures of the oldest A/4 cells with the mean over all 2A cells.

This accounting was checked against independent reconstructions of reference trajectories (four oracle tests). The six rules were previously studied; six fresh radius-two patch seeds 20261230201..206 were used per rule. Finite stability would not prove an asymptotic bound."""),
code("""import hashlib, random, subprocess
from pathlib import Path
import polars as pl
from IPython.display import Markdown, display

SEED = 20261230
random.seed(SEED)  # This notebook performs no random sampling.
ROOT = next(p for p in [Path.cwd(), *Path.cwd().parents] if (p / "AGENTS.md").exists())
EXP = ROOT / "experiments/active/2026-12-ranked-local-times"
EVIDENCE = "682494bf8911069b9169d60b9d10876a117bcfd6"
head = subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, text=True).strip()
print("execution commit:", head, "| target evidence:", EVIDENCE, "| seed:", SEED)
inputs = [EXP / "specs.csv"] + [
    EXP / "results" / f"{stage}_{kind}.csv"
    for stage in ["calibration", "target"] for kind in ["bands", "runs", "summary", "verdicts"]
]
for p in inputs:
    print(hashlib.sha256(p.read_bytes()).hexdigest(), p.relative_to(ROOT))

def read(name):
    return pl.read_csv(EXP / "results" / name)

for stage in ["calibration", "target"]:
    text = (EXP / "results" / f"{stage}-1.provenance.txt").read_text()
    print(stage, *text.splitlines()[:2])
"""),
md("""## Data and method

The Rust sampler records eight doubling bands, from A=1024 through A=131072. The primary comparison uses A=4096 and A=131072. Reproduce with the commands in [README.md](README.md#reproduction-commands); this notebook only reads saved results."""),
code("""coverage = pl.concat([read("calibration_runs.csv"), read("target_runs.csv")])
display(coverage.group_by(["walker", "status"]).agg(
    pl.len().alias("runs"), pl.col("steps").sum().alias("total_steps")
).sort(["walker", "status"]))
print("Calibration gate:", (EXP / "results/calibration_gate.txt").read_text().strip())
display(read("calibration_verdicts.csv").select(
    "walker", "g_ratio", "alpha_mean", "alpha_sd", "alpha_bias_from_2_3"))
"""),
md("""The rotor and random walk separate clearly in normalized duration. The rotor's effective area exponent over this finite interval is above 2/3; the difference is reported as calibration bias. The blank RRLLR control reached its cap before finishing its first band."""),
md("## Results"),
code("""display(Markdown((EXP / "results/tables.md").read_text()))"""),
md("""Each registered prediction passed on five of six rules, the minimum required. RLRLRLLL failed the bulk and duration stability tests. RLLRRLLLLLLL failed the oldest-cell test, and its apparently stable averages hide starts that behave very differently. These ratios do not show which microscopic pattern causes the difference."""),
code("""display(read("target_summary.csv").filter(pl.col("a").is_in([4096, 131072])).select(
    "walker", "a", "b_mean", "b_sd", "u0_mean", "u0_sd", "g_mean", "g_sd", "o_mean", "o_sd"
))"""),
md("""These are the normalized values at the two registered endpoints. The spread between starts is unusually large for RLLRRLLLLLLL."""),
md("""## Caveats and controls

The random walk and blank RL controls pass the one-sided maximum test because their normalized counts decrease, so that test alone does not identify cube-root growth. The rotor provides a positive control and shows finite-window drift. Starts, not bands, are the independent units; SD values are between-start sample SDs. No start was removed or replaced.

## Pruning decisions and reusable negative results

At revision 6c0d87c942c51828ff31647ab75e5a8447cfa66f, the preflight searched the rules, RRLLR, ranked, local.time, departure counts, rotor and 20261230; 25 candidates are listed with the exact query in README and NOTEBOOK. They concerned other objectives, seeds or constructions. Decision: run all 50 specs, skip and reopen none. The separate rules reserved by PR #57 were excluded.

[NR-20261230-ranked-local-times](../../../notes/pruning-index/entries/NR-20261230-ranked-local-times.md) defers only identical repetitions of the failed predictions. New starts, a corrected instrument or larger registered windows would reopen the question.

## Next question

Can an early colour pattern predict which individual RLLRRLLLLLLL starts stop revisiting old cells? A future test should register a per-start criterion. No such test was run here."""),
]
NotebookClient(book, timeout=120, kernel_name="python3", resources={"metadata": {"path": str(EXP)}}).execute()
nb.write(book, EXP / "notebook.ipynb")
