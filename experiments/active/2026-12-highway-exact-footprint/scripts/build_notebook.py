# /// script
# dependencies = ["nbformat"]
# ///
"""Builds notebook.ipynb. usage: uv run experiments/active/2026-12-highway-exact-footprint/scripts/build_notebook.py
Execute: uv run --with nbconvert --with ipykernel --with nbformat jupyter nbconvert --to notebook --execute --inplace \\
    experiments/active/2026-12-highway-exact-footprint/notebook.ipynb"""
from pathlib import Path

import nbformat as nbf

md, code = nbf.v4.new_markdown_cell, nbf.v4.new_code_cell
cells = [
md("""# Exact read footprint of a certified highway: calibration on Hao Ke's four-cell port

## Question
The archived rectangle-strip decider proves a highway persists when the strip ahead of the one-period bounding box is blank.
That is sufficient, not necessary. Hao Ke's v0.2.1 preprint (Lemmas 4-5; DOI 10.5281/zenodo.23675974) and Jillhewar's
chronological-visit criterion check only the cells the periodic plan actually reads. **Not a new idea**: this notebook reports a
port of that test to this repository, its calibration on Ke's four-cell port, four controls, and one archival 12-colour case.

## Assumptions
Repository frame is y down; Ke's is y up; the registered map is (x, y) -> (x, -y) with the same heading labels. Boards are the
true configurations from plain simulation (Python ant, `reference::Ant`, or the archived dumper). Everything below reads the
committed `results/`."""),
code("""import hashlib, json, subprocess
from pathlib import Path
ROOT = next(p for p in [Path.cwd(), *Path.cwd().parents] if (p / "AGENTS.md").exists())
R = ROOT / "experiments/active/2026-12-highway-exact-footprint/results"
for n in sorted(p.name for p in R.glob("*") if p.is_file()):
    print(hashlib.sha256((R / n).read_bytes()).hexdigest()[:16], n)
print("git", subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip())"""),
md("## Stage 1: anchor (A1-A5)"),
code("""a = json.loads((R / "anchor.json").read_text())
print("A1", {k: a["A1_launch"][k] for k in ["traces_equal", "pose182", "black182", "field_equal_full_set", "min_prefix_x", "ok"]})
print("A2", {k: a["A2_tail"][k] for k in ["word_equals_ke", "drift", "phase_x", "blank_word_equals", "replay_20_periods_first_mismatch", "ok"]})
for r in a["A4_decider"]["rows"]:
    print("A4 K=%-3d t=%-6d ok=%-5s %s %s" % (r["K"], r["t"], r["ok"], r["clause"], r["detail"]))
e = a["A5_exact182"]
print("A5", {k: e[k] for k in ["ok_colour", "evals", "ke_evals", "required_count", "required_equals_ke_K182"]})
print("anchor_pass", a["anchor_pass"])"""),
md("## Controls C0-C3 at t* (old checker vs exact footprint)"),
code("""c = json.loads((R / "controls.json").read_text())
print("t* =", c["t_star"], "pose", c["pose"], "W", c["W"], "C3 candidates", c["C3_candidates"])
for k in ["C0", "C1", "C2", "C3"]:
    r = c[k]
    print(k, "edit", r["edit"], "| old", r["decider"]["ok"], r["decider"]["clause"], "| A", r["method_a"]["ok"], r["method_a"]["witness"],
          "| B", r["method_b"]["ok_colour"], "| replay first diff", r.get("oracle", {}).get("first_diff"), "| ok", r["ok"])
print("controls_pass", c["controls_pass"], "improvement_shown_C3", c["improvement_shown_C3"])"""),
md("## One archival case: RRLLRRLLLRLR (P = 118), candidate K = 3, comparison K = 100"),
code("""t = json.loads((R / "transfer.json").read_text())
for k in ["T0", "T1", "T2", "T_oracle"]:
    print(k, {kk: vv for kk, vv in t[k].items() if kk != "W"})
print((R / "posthoc_transfer.txt").read_text())"""),
md("""## What this shows, and what it does not
- The port is reproduced in this repository's frame (two implementations), including Ke's 182-update endpoint, word, 13-cell
  required set and his 170 breakpoint evaluations. The old checker first certifies it at update 286 (K = 1).
- The controls behave as registered. C3 is the only evidence of a gain: a board the rectangle-strip checker refuses is certified
  by the exact footprint, with replay agreement. C2 shows a 10-period replay missing an edit that changes the read at update 5128.
- Transfer: the registered prediction (the blocking strip cell is off the footprint) **failed**. The cell is read by the
  highway, but the six debris reads it belongs to are turn-neutral (colours 0 and 1 are both R), so the position-only exact
  test certifies the highway's motion from K = 3 while the colour-exact test against the K = 100 word refuses. The
  turn-neutral reading is post hoc and covers one board.
- Not shown: entry, minimality, any other rule, or anything census-wide. Calibration cases are not held-out confirmation."""),
]
nb = nbf.v4.new_notebook()
nb.cells = cells
nb.metadata["kernelspec"] = {"display_name": "Python 3", "language": "python", "name": "python3"}
out = Path(__file__).resolve().parents[1] / "notebook.ipynb"
nbf.write(nb, out)
print("wrote", out)
