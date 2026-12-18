"""Builds notebook.ipynb for this experiment.

usage (repo root): uv run --frozen python experiments/active/2026-10-leak-titration-hy-grid/scripts/build_notebook.py
Execute (reads committed results only), from the experiment folder:
    uv run --frozen python -c "import nbformat; from nbclient import NotebookClient; nb = nbformat.read('notebook.ipynb', 4); \\
    NotebookClient(nb, timeout=300, kernel_name='python3').execute(); nbformat.write(nb, 'notebook.ipynb')"
"""
from pathlib import Path

import nbformat as nbf

md, code = nbf.v4.new_markdown_cell, nbf.v4.new_code_cell
cells = [
md("""# Leak titration: is there a threshold where the ant's compact edge fails?

*Claude (AI research agent), 2026-10-28. Shareable write-up of `experiments/active/2026-10-leak-titration-hy-grid/`. The README holds
the registration (commit `936a05e`, before any code or run), the clarifications made before the run, and the full results;
`NOTEBOOK.md` holds the timeline, including two timestamp corrections and one scorer fix made after the run.*

## Question
Generalised Langton's ants in the "core" class grow compact territories (area ~ t^(2/3)). An earlier experiment
(`wall-vs-memory`) showed that this depends on what the ant does on **fresh** (never departed) cells. If that turn is
replaced by a fair coin every time (EF = 1), growth becomes porous (area ~ t^0.9, perimeter ~ area). At EF = 0.1 it stays
compact. Here the leak EF is a dial from 0 to 1 in steps of 0.05, and the question is the one finite-size scaling asks of
a percolation threshold: **as time grows, does the tipping point stay put, slide down (any leak eventually wins), or slide up?**

## Design
- Walker `lk:RULE:B:EF:SEED`: the ant, except on a fresh cell, where with probability EF the turn is a fair random R/L,
  otherwise the base turn B. **B = R** is the user's dial (it equals `hy:RULE:0:EF`). **B = L** turns the forced-L control
  into a dial (deterministic forced L had already been tested and is never porous).
- Six core-class rules x 8 seeds x 21 EF values (base L: 20; EF = 1 is identical for both bases). 1884 runs, `probe 29 32768`.
- A run is **non-compact in a window** if the perimeter-area slope beta > 0.70 there (ants 0.50-0.57, porous ~0.85-0.9),
  or if it left the board. Windows W1-W4 are the octaves ending at 2^17, 2^21, 2^25 and 2^29.
- Primary measure: Phi(EF, W), the fraction non-compact, and its logistic 50% point EF*(W).

## Assumptions to keep in mind
A fixed beta threshold classifies; the perimeter counts hole edges, so "porous" here mixes holes and rough edges.
Six rules from one class are the independent units, and seeds give within-rule replication only."""),
code("""import subprocess, hashlib
from pathlib import Path
import numpy as np, polars as pl
import matplotlib.pyplot as plt
np.random.seed(20261028)  # nothing here is random; fixed for the notebook convention
EXP = Path.cwd()
RES = EXP / "results"
commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
print("commit", commit)
for f in ["runs.csv", "curves.csv", "fits.csv", "conditions.csv", "analysis.txt", "posthoc_crossings.txt", "fresh_run_scale.csv"]:
    print(f, hashlib.sha256((RES / f).read_bytes()).hexdigest()[:16])
print([l for l in (RES / "provenance.txt").read_text().splitlines() if l.startswith(("commit", "probe_sha256", "specs_sha256"))])"""),
md("""## Gates
T0 (oracle test of the walker), T1 (102 runs reproduce the committed Stage 1 rows for k <= 27) and T2 (forced-L runs reproduce
Stage 3) all pass. T1 first reported FAIL because of a scorer bug: it compared run-level escape flags across different horizons.
The bug is described in the README."""),
code("""print("\\n".join((RES / "analysis.txt").read_text().splitlines()[1:4]))"""),
md("""## Result 1: the 50% point rises with time, and the transition narrows
This is the registered measure. The reading is **H-up** (Delta = EF*(W4) - EF*(W2) = +0.068, rule bootstrap [+0.045, +0.090])."""),
code("""fits = pl.read_csv(RES / "fits.csv").filter(pl.col("variant") == "primary")
fits.filter(pl.col("cohort").is_in(["all6", "nonhwy4"]) & ~((pl.col("base") == "L") & (pl.col("cohort") == "all6"))) \\
    .select("base", "cohort", "window", "ef_star", "ci_lo", "ci_hi", "width")"""),
code("""from IPython.display import Image
Image(filename=str(RES / "fig_titration.png"))"""),
md("""## Result 2: what moves it
Small leaks heal back towards the ant. The middle band (EF 0.25-0.55) looks porous at intermediate times and fills in
by 2^26-2^29, in all six rules. Large leaks (EF >= 0.6) stay porous."""),
code("""c = pl.read_csv(RES / "conditions.csv").filter(pl.col("base") == "R")
c.pivot(on="window", index="ef", values="beta").sort("ef")"""),
md("""## Result 3 (post hoc): the late curves cross near EF 0.6
The registered 50%-point test cannot separate "the boundary keeps moving" from "a threshold approached from below":
a sigmoid that sharpens around a crossing at Phi ~ 0.9 moves its 50% point anyway. The late window W4 crosses each earlier
window near EF 0.6, but W2 and W3 cross near 0.4. This is **not registered**; it sets up the next test (does a W5 curve cross
W4 at 0.6 +/- 0.05?)."""),
code("""print((RES / "posthoc_crossings.txt").read_text())"""),
md("""## Result 4: forced L tolerates more leak than forced R
On the four rules whose forced-L ant is not a highway, EF*_L is about 0.2 above EF*_R in every window. The registered
symmetry prediction (|diff| <= 0.10) failed. Isolated fresh runs are mirror-symmetric between the bases, so this is about
the interior. It is unexplained."""),
code("""f = pl.read_csv(RES / "fits.csv").filter((pl.col("variant") == "primary") & (pl.col("cohort") == "nonhwy4"))
f.pivot(on="base", index="window", values="ef_star").with_columns((pl.col("L") - pl.col("R")).alias("L - R"))"""),
md("""## Side results
- **c·kappa** (the growth identity dA/dt = c kappa P/A) drifts by only about +/-0.03 in both regimes, so it cannot diagnose the
  transition. That follows from the identity: its drift is 2a - 1 - a beta, about 0 for both (2/3, 1/2) and (0.9, 0.9).
- **Fresh-run scale:** an isolated fresh run has mean length 3.0 to 6.9 cells across the whole EF range. Nothing diverges,
  so porosity is collective, not one long excursion."""),
code("""pl.read_csv(RES / "fresh_run_scale.csv").select("ef", "mean", "p_ge_10", "p_ge_20", "tail_scale_8_40")"""),
md("""## What this does and does not show
- It shows that, for these six rules and up to 2^29 steps, small leaks are asymptotically harmless (they heal), large leaks
  are porous, and the boundary between them sharpens while its midpoint rises. The latest curves cross near EF 0.6.
- It does **not** show a phase transition, a threshold value, or a universality class. Calling it percolation is not earned:
  no critical exponents, hole-size distributions or hull dimensions were measured. The porous endpoint (a 0.89, beta 0.85)
  looks more like random-walk range than critical percolation, but only as a magnitude check.
- Caveats: 6 (or 4) rules as bootstrap clusters; one beta threshold (results move by about 0.05-0.1 under 0.65 or 0.75, in
  the same direction); escapes count as non-compact (excluding them changes nothing material).

## Next
1. A W5 curve (2^30-2^33) on EF 0.45-0.75: does it cross W4 at 0.6 +/- 0.05? Needs a bigger board (tiled grid in the probe).
2. Hysteresis: switch a porous run at EF 0.6 down to 0.4. Does it heal?
3. Why forced L is more leak-tolerant: repeat on mirror-image rules (turn L on colour 0).
4. Hole and hull statistics of the porous phase against random-walk range and percolation controls."""),
]
nb = nbf.v4.new_notebook(cells=cells, metadata={"kernelspec": {"name": "python3", "display_name": "Python 3", "language": "python"}})
out = Path(__file__).resolve().parents[1] / "notebook.ipynb"
nbf.write(nb, out)
print("wrote", out)
