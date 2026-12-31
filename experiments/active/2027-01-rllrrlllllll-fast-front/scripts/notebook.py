"""Build and execute the shareable notebook from saved results."""
from pathlib import Path
import nbformat as nb
from nbclient import NotebookClient

EXP = Path(__file__).resolve().parents[1]
book = nb.read(Path(__file__).resolve().parents[4] / "experiments/_template/notebook.ipynb", as_version=4)
md, code = nb.v4.new_markdown_cell, nb.v4.new_code_cell
book.cells = [
md("# Does RLLRRLLLLLLL crystallise into a compact two-write front?\n\nThe same ant rule can keep revisiting its interior or stop doing so while filling a compact territory. This experiment tests whether the fast behaviour is a persistent front that writes each new cell twice, whether it can be predicted for each start, and how it responds to a one-cell defect.\n\nSee [README.md](README.md), [NOTEBOOK.md](NOTEBOOK.md) and [the cube-root note](../../../notes/cube-root-hypothesis.md)."),
md("## Assumptions and definitions\n\nCells are counted on first arrival. A band runs from A to 2A discovered cells. A band is compact-fast (F) if it uses at most four steps per new cell, at least 30% of cells have no departure, and the larger bounding-box side is at most 1.25 times the square root of the final area. V2 is the fraction of new cells departed from exactly twice. Q is the highest agreement of colours under twelve fixed spatial shifts. O compares departures from the oldest A/4 cells with the average over all cells.\n\nRLLRRLLLLLLL used 16 fresh radius-two patches, seeds 20270101201..216; RLRLRRL used eight, seeds 20270101301..308. Intervention branches replay the same trajectory and reverse one turn by changing the colour under the ant. Checked assumption: branch prefixes matched the baseline, and small edited and unedited cases agreed with the reference ant."),
md("## Provenance"),
code("""import hashlib, random, subprocess
from pathlib import Path
import polars as pl
from IPython.display import Markdown, display

SEED = 20270101
random.seed(SEED)  # Bootstrap resampling was performed by scripts/study.py.
ROOT = next(p for p in [Path.cwd(), *Path.cwd().parents] if (p / "AGENTS.md").exists())
EXP = ROOT / "experiments/active/2027-01-rllrrlllllll-fast-front"
EVIDENCE = "787aacb5b6eb1f1c82d6ddae9f2febc5bb4f207d"
head = subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, text=True).strip()
print("execution commit:", head, "| target evidence:", EVIDENCE, "| seed:", SEED)
inputs = [EXP / "specs.csv"]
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
md("## Data and method\n\nThe Rust sampler records nine doubling bands, stopping at 2^19 discovered cells or 1,000,000,000 steps per execution. Reproduce with the commands in [README.md](README.md#reproduction-commands). This notebook reads only committed results.\n\n## Calibration"),
code("coverage = pl.concat([read(\"calibration_runs.csv\"), read(\"target_runs.csv\")])\ndisplay(coverage.group_by([\"walker\", \"arm\", \"status\"]).agg(\n    pl.len().alias(\"runs\"), pl.col(\"steps\").sum().alias(\"total_steps\")\n).sort([\"walker\", \"arm\", \"status\"]))\nprint(\"Calibration gate:\", (EXP / \"results/calibration_gate.txt\").read_text().strip())\ndisplay(read(\"calibration_verdicts.csv\").select(\n    \"walker\", \"late_fast_bands\", \"g_slope\", \"alpha_mean\", \"alpha_sd\", \"alpha_bias_from_2_3\"))"),
md("The rotor and random-walk controls passed calibration, and neither entered the compact-fast mode. Passing does not remove the rotor's finite-window bias: its area exponent is above 2/3.\n\n## Results"),
code("display(read(\"target_predictions.csv\"))\ndisplay(read(\"target_measurements.csv\"))\ndisplay(read(\"target_bootstrap.csv\"))\ndisplay(Markdown((EXP / \"results/tables.md\").read_text()))"),
md("P1–P4 passed and P5 was inconclusive because only two starts qualified for the fast-defect branch. The compact fast mode persisted in every observed subsequent band and mostly wrote new cells twice. P4 passed only narrowly: both predictors had balanced accuracy below 0.6. These finite observations do not establish that the fast mode lasts forever.\n\n## Caveats and controls\n\nStarts are the independent units; bands within a start are dependent. SD values are between starts. Wilson intervals on pooled bands are descriptive and do not account for that dependence; the bootstrap resamples whole starts. No execution was censored or replaced. The persistence result uses four switching starts, and the fast-defect result uses two. A high Q can result simply from most cells sharing two colours. The first oracle attempt failed on a synthetic fixture, one oracle run was repeated accidentally, and two scoring attempts failed on an indexing error; all logs are retained and no registered decision rule changed. The observation about seed 20270101210 is post hoc.\n\n## Pruning decisions and reusable negative results\n\nAt revision 8aaefa04fc0117e5cde8f42054b0b6cfd5808ab9, the preflight searched RLLRRLLLLLLL, RLRLRRL, crystallisation, crystallization, two-write, switching, colour pattern, departure counts, rotor, 20270101 and filler. Thirteen matching signatures and the exact query are recorded in README and NOTEBOOK. Decision: run all 36 baseline specifications and the prescribed intervention branches, reopening NR-20261230-ranked-local-times only for this new panel. Reserved inputs of PR #57 were excluded. No new pruning signature was added because no registered prediction failed and P5 was inconclusive.\n\n## What this changes, next steps, open questions\n\nCompactness alone does not imply cube-root growth. Within RLLRRLLLLLLL, an ordered outward front can take over at different areas on different starts. What triggers that switch, and whether the slower interior-abandoning behaviour of seed 20270101210 is a distinct mode, remain open. No further run was made."),
]
NotebookClient(book, timeout=120, kernel_name="python3", resources={"metadata": {"path": str(EXP)}}).execute()
nb.write(book, EXP / "notebook.ipynb")
