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
md("""## Oracle check at n = 8..12 (N8, 2026-12-08) and its coverage (review round 4, 2026-12-09)
This supersedes the "n = 12 is not covered" limit in the section above (which is kept as written). N8 (registered before
its code) compared Method B with brute force on 30 archived certified highways with n = 8..12 and on the n = 12 transfer
boards: 0 disagreements on 1,923 boards. Its coverage is narrow: 94% of the boards are refused both ways, and the only
board where a plan reading all 12 colours is colour-refused but position-certified is the K = 3 transfer board itself.
So the conclusion's own case is checked by brute force, but that is n = 1. The post hoc timing table (descriptive, no
prediction) counts how often a both-refused board fails colour-exact and position-only at the same update."""),
code("""import collections
n8 = json.loads((R / "oracle_method_b_n8.json").read_text())
s8 = n8["summary"]
print({k: s8[k] for k in ["boards", "boards_S", "boards_T", "classes", "n_disagreements", "N1_zero_disagreements",
                          "N2_reference_boards_certified", "N3_K3_reproduced_and_agrees", "verdict"]})
kinds = collections.Counter()
for st, rule, idx, kind, H, oc, op, ag in n8["rows"]:
    c = "both_ok" if oc and op else "colour_refused_position_ok" if op else "both_refused"
    kinds[(st, "debris" if "debris" in kind else kind, c)] += 1
for k in sorted(kinds):
    print(k, kinds[k])
full = [r for r, v in s8["plans"].items() if v["n"] == 12 and v["colours_read"] == 12]
print("sampled n = 12 plans reading all 12 colours:", full)
split = collections.Counter((r[1], s8["plans"][r[1]]["colours_read"]) for r in n8["rows"]
                            if r[0] == "S" and s8["plans"][r[1]]["n"] == 12 and r[5] == 0 and r[6] == 1)
print("S n = 12 colour-refused/position-certified boards by (rule, colours read):", dict(split))
ph = json.loads((R / "posthoc_n8_failure_timing.json").read_text())
print("post hoc timing:", {k: ph[k] for k in ["both_refused_total", "same_update_total", "colour_earlier_gap_updates"]})"""),
md("""## 25 December 2026 · Shared RL certificates

Two external regressions supplement the pilot. The [nine certificates](https://github.com/barislabs/langtons-ant-highway-certificates/blob/6fc0e69b4950975d86c39873eecfaa5653de3b6c/window/interop-24/samples.json) each give the first repeating pose. Positions already repeat one move earlier, as they do on blank. The checker also accepts later certificate times and recovers both onsets.

[Peiyuan Cai's spiral](https://github.com/Peiyuan-Cai/langton-ant-spiral-12/tree/b0007b39cd980a59b46b1d0194fa29df2045ddce) supplies a different test. A single translation cannot describe the growing laps. The finite fold calculation matched every label and found no discrepancy whose forward images reached the initial footprint. See the experiment README for the induction and pinned tests `test_rl_certificate.py` and `check_cai_fold.py`. These deterministic checks use published examples. They do not estimate prevalence or replay Lean."""),
md("""## 29 December 2026 · The last exceptional read

Can the earlier checkpoint tell us the exact colours even while the repeated word fails? Group phases whose sites differ by multiples of the drift. Far enough along the path, each new cell starts blank and sees the full list of visits in the same order. A phase's rank in that list gives its eventual colour modulo twelve. Near the start a list can be shorter, and old marks can change colours. Every replacement must still produce the planned turn.

The [registered check and proof](https://github.com/timClicks/turmite-autoresearch/blob/ff3f7c1e6f0ddc01e1b58753cd2d55e9101110e3/experiments/active/2026-12-highway-exact-footprint/README.md#why-a-finite-list-suffices) use one period from the K=3 board. The later snapshot is an oracle. The [run log](https://github.com/timClicks/turmite-autoresearch/blob/ff3f7c1e6f0ddc01e1b58753cd2d55e9101110e3/experiments/active/2026-12-highway-exact-footprint/results/exceptions/provenance.txt) pins the binary, inputs and implementation. Epochs and phases count from zero."""),
code("""raw = (R / "exceptions" / "certificate.json").read_bytes()
print("SHA-256", hashlib.sha256(raw).hexdigest())
report = json.loads(raw)
t = report["transfer"]
word, changes = (t["certificate"][key] for key in ("word", "exceptions"))
assert len(word) == t["period"]
for k, i, c in changes:
    assert c != word[i] and t["rule"][c] == t["rule"][word[i]]
    print(k, i, word[i], "->", c, t["rule"][c])
last = max(k * len(word) + i for k, i, _ in changes)
assert last + 1 == t["strict_from_offset"]
print("Strict suffix begins at", t["time"] + last + 1)
print("Extra visits at the distant edit", report["controls"]["distant_extra_reads"])"""),
md("""All six substitutions preserve a right turn. The last one disagrees with the same phase one period later. From the very next move the colours repeat at lag 118. This checks the whole earlier colour trace while leaving T2 failed.

The four-colour control is a useful warning. One edit on the phase-zero ray changed five reads, three in the previous period. Counting edited sites would miss those visits. These are deterministic regression tests on known inputs. They cannot tell us how often the phenomenon occurs."""),
]
nb = nbf.v4.new_notebook()
nb.cells = cells
nb.metadata["kernelspec"] = {"display_name": "Python 3", "language": "python", "name": "python3"}
out = Path(__file__).resolve().parents[1] / "notebook.ipynb"
nbf.write(nb, out)
print("wrote", out)
