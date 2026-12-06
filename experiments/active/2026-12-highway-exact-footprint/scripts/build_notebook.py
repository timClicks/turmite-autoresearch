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
md("""## Review responses and corrections (2026-12-06 and 2026-12-07)
Two automated reviews of PR #46 led to registered follow-up checks (each registered in NOTEBOOK.md before it ran) and dated
corrections appended to the README; the frozen results above are unchanged.
- **Gain over the old checker: 35 periods, not 97.** The old checker was first compared only on the archived grid K = 3, 10, 30,
  100. A per-K scan finds its first acceptance at K = 38 (below).
- **Method B oracle tests.** The first design (random plans) failed its coverage prediction; amendment A1 (plans from 18 archived
  certified highways, n = 3..7) found 0 disagreements with brute force on 1,116 boards; amendment A2 reran A1's boards with a
  brute-force horizon from the board's extent along the drift, not from Method B's breakpoints: again 0 disagreements. Limits:
  n = 12 (the transfer case) is not covered, 25 of the 32 colour-refused-but-position-certified boards come from repeated-word
  rules (RLRL, RLRLRL, RRLRRL), and the oracle is the Python ant, not `reference::Ant`.
- **Anchor gate and T2 label.** The anchor now also requires Ke's pinned witness (a tampered copy fails it), and the T2
  record gains a position-aware label; the colour-exact label "witness: true obstruction" referred to the colour word only.
- **Independence.** Methods A and B share `solve_k` and `plan_from_board`, so their agreement is not independent evidence; the
  independent checks are the `reference::Ant` and Python-ant replays and the old checker."""),
code("""s = json.loads((R / "scan_k.json").read_text())["summary"]
print("per-K scan:", s)
for name in ["oracle_method_b.json", "oracle_method_b_a1.json", "oracle_method_b_a2.json"]:
    m = json.loads((R / name).read_text())["summary"]
    print(name, {k: m[k] for k in m if k not in ("by_rule", "skipped")})
by = json.loads((R / "oracle_method_b_a1.json").read_text())["summary"]["by_rule"]
cr = {r: v["colour_refused_position_ok"] for r, v in by.items() if v["colour_refused_position_ok"]}
print("A1 colour-refused-but-position-certified boards by rule:", cr, "rules", len(cr), "boards", sum(cr.values()))
g = json.loads((R / "anchor_gated.json").read_text())
print("gated anchor: anchor_pass", g["anchor_pass"], "ke_witness", g["ke_witness"])
lab = json.loads((R / "transfer_labelled.json").read_text())["T2"]
print("T2 verdict (colour-exact):", lab["verdict"], "| position-aware:", lab["verdict_position_aware"])"""),
]
nb = nbf.v4.new_notebook()
nb.cells = cells
nb.metadata["kernelspec"] = {"display_name": "Python 3", "language": "python", "name": "python3"}
out = Path(__file__).resolve().parents[1] / "notebook.ipynb"
nbf.write(nb, out)
print("wrote", out)
