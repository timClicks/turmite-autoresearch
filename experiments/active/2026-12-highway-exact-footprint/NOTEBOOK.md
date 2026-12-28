# Lab notebook: exact read footprint of a certified highway (Ke four-cell port calibration)

Append-only. Newest entry last. Never edit an old entry; correct it with a new one
(`corrects: <timestamp>`). Tags: intent, assumption, observation, interpretation,
surprise, decision, dead-end, question, deviation. See `experiments/README.md`.

### 2026-12-04 08:55 (+1300) · 7757506 · intent
Session start (2026-12-03 19:55 UTC). Daily bounded run on the 2026-12-04 priority
(`notes/highway-persistence-priority-2026-12-04.md`). Plan: register the pilot (anchor, four controls, one archival
transfer case) and commit+push the registration alone on branch `exp/2026-12-highway-exact-footprint`; then stage 1
(calibration on Hao Ke's four-cell port) and, budget permitting, the exact-footprint check and the registered controls.
Informs whether checking the cells a certified highway actually reads certifies boards that the archived rectangle-strip
decider (`experiments/archive/2026-10-highway-decider`) refuses. Not new as an idea: Ke's Lemmas 4-5 (v0.2.1) and
Jillhewar's chronological-visit criterion already contain it; this is a port of their test to this repo's instruments.
Before this entry I ran only read-only orientation commands (git log/status, reading AGENTS.md, notes and the decider),
cloned Ke's artifact at the pinned commit into `/workspace/hwy-exact-scratch` (outside the repo) and downloaded the
v0.2.1 PDF from Zenodo to read the convention and Lemmas 4-5. No simulation or measurement has been run.

### 2026-12-04 08:57 (+1300) · 7757506 · decision
Pruning preflight at `77575064faeeeee589db5daf20b17273212a7704` (queries and candidates in README): no signature covers
highway persistence certificates, the RL port or RRLLRRLLLRLR; run. Registration drafted 08:55-08:57 NZDT in README
(anchor A1-A5, controls C0-C3, transfer T0-T2 only if controls pass, budget 60 min). No script exists yet; nothing has
been simulated. The registration commit (this commit) governs the timestamp; it is pushed alone before any measurement.
Convention map phi(x,y) = (x,-y) frozen from Ke v0.2.1 Section 1 text, not from any simulation.

### 2026-12-04 08:57 (+1300) · 7757506 · assumption
The archived decider's rectangle-strip condition will certify the port at some K <= 10 after 182 (A4). If it never
certifies, the controls cannot be run at a common checkpoint as registered. Status: untested.

### 2026-12-04 08:58 (+1300) · 55f37e5 · observation
Registration `55f37e58ec634589d6eed9cf1f24534a0acbba4a` committed 2026-12-04 08:57:27 NZDT (19:57:27 UTC), pushed 19:57:32
UTC; PR #46 opened. CI runs on the registration push (head 55f37e5), recorded before any check is run: Simulator checks
47190723314, Rust correctness 47190723326, Small reproducibility checks 47190723378, CUDA compilation 47190723592, Portable
GPU compilation 47190723652. Next: draft the stage-1 instruments (none existed at registration).

### 2026-12-04 09:00 (+1300) · 55f37e5 · intent
Stage-1 instruments drafted after the registration commit (09:00-09:00 NZDT): `scripts/hwy.py` (Python ant, plan
extraction, Methods A and B, required-initial set), `scripts/anchor.py` (A1-A5), `scripts/run_anchor.sh` (logs UTC start,
HEAD, build exit, exit status; appends sha256 + git status to provenance.txt), `examples/highway_exact_footprint_trace.rs`
(reference::Ant replay and decider-format dumps). The Rust example was compiled once (build check, no run). None of these
has been executed on any board. Committing them before the first execution.

### 2026-12-04 09:00 (+1300) · 1186c7c · deviation
First launch of run_anchor.sh (20:00:12 UTC) stopped before anchor.py executed: `uv run --frozen --no-project` refused a
PEP 723 script without a script lockfile (results/anchor.log of that attempt is overwritten by the next run; nothing was
computed). Launcher changed to the repo convention `uv run --frozen python` and the empty PEP 723 header removed
(stdlib only). No check, threshold or selection rule changed.

### 2026-12-04 09:00 (+1300) · 2c8fb8b · observation
`run_anchor.sh` at 2c8fb8b (start 2026-12-03T20:00:28Z, exit 0, <1 s): **anchor pass**. Ke witness.json sha256 matches and
equals the embedded targets. A1: Python ant and reference::Ant traces identical for 182 updates; pose (5,-1) E; 36 black
cells equal phi(Ke's set) as full sets; min prefix x = 0. A2: word from 182 = Ke's word = blank-board word from 9977;
drift (2,-2), phase x in [4,9]; reference::Ant follows the plan for 20 periods. A3: initial board exactly 4 cells. A4: the
archived decider (sha256 c3fd0769...) refuses K=0 (t=182) at clause (b), cell (6,-8) (W = x 4..9, y -9..-1), accepts
K=1,2,3,5,10,30,100; oracle True everywhere; t* = 286 (K=1). A5: Method B accepts at 182 (colour and position), 170
breakpoint evaluations (equal to Ke's 170), required-black set = phi(Ke K_182), 13 cells, subset of the board, consistent.
Results: results/anchor.json, results/anchor.log.

### 2026-12-04 09:00 (+1300) · 2c8fb8b · interpretation
Calibration only. The K=0 refusal is the old checker's conservatism on the launch board (a wake cell inside W fails the
period-shift clause), while the exact test certifies 182 directly, as Ke's Lemma 5 does; this is not a registered control
and is not counted as the C3 gain. The 170 match suggests my breakpoint set coincides with Ke's (both deduplicate per phase).

### 2026-12-04 09:01 (+1300) · f0c8830 · intent
Controls instruments drafted 09:01-09:01 NZDT after the anchor passed: `scripts/controls.py` (C0-C3 exactly as the
registered table; t* = 286 read from committed anchor.json) and `scripts/run_controls.sh`. Committed before first execution.

### 2026-12-04 09:01 (+1300) · 856e62b · observation
`run_controls.sh` at 856e62b (start 2026-12-03T20:01:26Z, exit 0): **controls pass as registered**. t* = 286, pose (7,-3) E,
W = x 6..11, y -11..-3; C0 certified by the decider and Method B. C0: all accept. C1 flip (-93,97): decider accept, A/B
accept, 30-period replays identical. C2 flip (107,-103) = a+50v: decider refuses (d); A and B both give the first
differing read at offset 5128 = epoch 49, phase 32 (the plan visits the cell at (49,32),(49,36),(49,40),(50,0),(50,20));
reference::Ant replays identical for the 10-period horizon and first differ at exactly update 5128 (read colour 0 vs 1).
C3: 4 candidates in W+20v off the footprint with C0 = 0; frozen choice (46,-51); decider refuses (d, "strip cell
(46, -51) = 1"); A and B accept; replays identical for 30 periods. Improvement over the rectangle-strip checker shown
(C3). Transfer case unlocked under the registered stop rule. Budget used so far: about 7 min wall, seconds of compute.

### 2026-12-04 09:02 (+1300) · 4d0f7cc · deviation
Speed-only change to `hwy.method_b` before the transfer case (the 12-colour board at 3.9e7 updates may hold many cells):
non-zero cells are indexed by the ray invariant v_y*x - v_x*y instead of scanned per phase. Same candidate set by
construction; checked by rerunning anchor.py and controls.py into scratch/: both JSON outputs byte-identical to the
committed results. No decision rule changed. Transfer instruments `scripts/transfer.py`, `scripts/run_transfer.sh`
drafted 09:02-09:02 NZDT (T0-T2 and T-oracle as registered), committed before first execution.

### 2026-12-04 09:03 (+1300) · 3fef639 · observation
`run_transfer.sh` at 3fef639 (start 2026-12-03T20:02:37Z, exit 0; dumper < 1 s). T0: archived rows reproduced (K=3 refused
at (d), strip cell (-49,-215) = 1; K=100 accepted; oracle True). T1: K=100 plan closes, drift (1,-1), Method B accepts
(322 evaluations). T2: pose at K=3 = a100 - 97v, heading 2; the K=3 board's own first period equals the K=100 plan.
**Colour-exact Method B refuses**: first incompatible read at offset 1982 = epoch 16, phase 94, cell (-66,-198), read colour 1
where the plan declares 0. **Position-only Method B accepts** (rule letters 0 and 1 are both R). The strip cell (-49,-215)
**is on the footprint** (epoch 33, phase 94, the same ray). T-oracle: the Python ant from the K=3 dump for 97 periods
reproduces the K=100 dump exactly (pose and every cell).

### 2026-12-04 09:03 (+1300) · 3fef639 · surprise
The registered prediction for T2 (accepted, strip cell off the footprint, p ~ 0.6) **failed**, and neither registered
alternative fits: the strip cell is read by the highway, the exact colour word is broken, yet the motion is certified
forever. This is the third case the priority note anticipated ("a changed colour need not change the turn"), which I did
not list as an outcome in T2. The census onset is not contradicted: position-only certification from K=3 proves the same
positional highway from t = 38,953,574.

### 2026-12-04 09:04 (+1300) · 3fef639 · observation
POST HOC `scripts/posthoc_transfer.py` (written after the T2 result; results/posthoc_transfer.txt): the K=3 board differs
from the K=100 colour word at exactly 6 reads, all phase 94 (epochs 16, 21, 23, 24, 32, 33), each an old cell of colour 1
read where the plan declares 0; 0 turn mismatches (letters 0 and 1 are both R). 40 initially non-zero cells lie on the
footprint of the 140,390 non-zero cells on the board.

### 2026-12-04 09:04 (+1300) · 3fef639 · interpretation
The old checker's K=3 refusal is resolved, but not in the way I predicted: the blocking cell is read, harmlessly for the
motion. The position-only exact test certifies the positional highway from K=3; the colour-exact test against the K=100
word refuses. Confidence high in the facts (two exact tests plus a 97-period simulation that reproduces the K=100 dump);
the reading "turn-neutral debris" is post hoc and covers this one board only.

### 2026-12-04 09:04 (+1300) · 3fef639 · decision
Stop here as registered (anchor, controls, one archival case). No census-wide run, no second archival case. README
results, pass/fail table and next questions written; no pruning signature (failed prediction, not a disproved mechanism).

### 2026-12-04 09:06 (+1300) · e13d555 · decision
Write-up: notebook.ipynb built by `scripts/build_notebook.py` and executed from a clean kernel (reads committed results only);
guide row in blog/experiment-guides.tsv; atlas: filed under persistent-structures (evidence, turn, open question;
reviewed 2026-12-04; `atlas.py --check` and `test_atlas.py` pass); homepage note under "What we're testing next"; one
pointer paragraph in notes/ACTIVE.md and a dated outcome section appended to the priority note. No blog post this session.

### 2026-12-04 09:06 (+1300) · 65f81d0 · deviation
Corrects 2026-12-04 08:57 observation (CI run list). The registration push also started "Research blog" run 47190723385
(not yet listed when I recorded the IDs). It **failed**, as did the blog job on every push until 65f81d0: test_atlas requires
every tracked experiment to be filed in blog/atlas.json and have a guide row, and the registration commit deliberately
contained only the experiment folder. The other registration-push checks passed (Simulator 47190723314, Rust correctness
47190723326, Small reproducibility 47190723378, CUDA 47190723592); Portable GPU 47190723652 was cancelled by a later push.
Lesson for future registrations: add an `unfiled` atlas entry and a guide row marked "registered, not run" in the
registration commit. Locally: `cargo test --release --locked` passed (52 test binaries ok, 0 failed) at e13d555's tree.

### 2026-12-06 14:30 (+1300) · 0d53524 · registration
Review response (automated review on PR #46, head 0d53524). Check registered before running: rerun the old checker
(`decide.py`, unchanged) on dumps from the unchanged `highway_decider_dump` at every K = 3..100 (t = 38953220 + 118K,
grid 8192). Expectation, taken from the reviewer's own scan: first acceptance at K = 38 (t = 38,957,704) and acceptance
at every K from 38 to 100. If the first acceptance is not K = 38, I report the found value and the reviewer's side by
side. Either way the README's "97 periods earlier" (a comparison with the archived grid 3, 10, 30, 100) is corrected by
an appended dated note, not an in-place edit. Script: `scripts/scan_k.py`; log `results/scan_k.log`, output
`results/scan_k.json`. Same commit: runners now stop on a non-zero build status (and `run_transfer.sh` on a non-zero
dumper exit), as README.md:184 already claimed.

### 2026-12-06 14:45 (+1300) · 68b8095 · observation
Per-K scan ran as registered (rustc 1.98.1, fresh CARGO_TARGET_DIR, build exit 0; log `results/scan_k.log`). First
acceptance K = 38 (t = 38,957,704), accepted at every K from 38 to 100, oracle true at all 98 K. The expectation held. The
K = 3 and K = 100 dumps match `transfer.log` byte for byte. README gets an appended dated correction (35 periods, not 97)
and the homepage card is reworded. Still open from the review, not done here: a seeded randomised test for Method B's
position-only and n > 2 paths, a position-aware T2 label in `transfer.py` (regenerate, don't hand-edit the JSON), gating
`anchor_pass` on the Ke witness, the independence wording at README "What it does not show", and the blog post.

### 2026-12-06 17:30 (+1300) · 59cde45 · registration
Review response, should-fix 2 (automated review on PR #46): Method B's position-only and n > 2 paths have no oracle test.
Registered before writing the test. Script `scripts/oracle_method_b.py` (stdlib only, imports `hwy`); log
`results/oracle_method_b.log`, output `results/oracle_method_b.json`. Design, frozen here:
- Seed 20261206 (`random.Random`), 400 cases. Rules: length n in {3, 4, 5}, letters drawn uniformly from {L, R},
  redrawn until at least two colours share a turn letter (always true for n >= 3) and both letters occur.
- Plan: a random board B (density 0.3, colours uniform in 1..n-1, box [-6, 6]^2), random heading, P uniform in [8, 40];
  `plan_from_board` at pose (0, 0, h); redraw until the plan closes with non-zero drift. Then `required_initial`.
- Board families per case: (i) D = required board when consistent and finite; (ii) D = (i) or B, plus 1 to 6 debris
  cells, half placed on the plan's footprint (k in [0, 12]) and half off it, colours uniform in 1..n-1.
- Oracle: brute-force `hwy.run` from the plan's pose for (k_bp + 3) * P updates, where k_bp is the largest breakpoint
  Method B evaluates for that board. Brute-force colour failure = first t with read colour != w[t mod P]; position
  failure = first t whose turn differs from the plan's turn at that phase. Compare (t, cell, got, want) and both verdicts.
Predictions: (P1) zero disagreements between `method_b` and the brute-force oracle over all boards; (P2) every required
board with consistent and finite = True is certified colour-exact by `method_b`; (P3, coverage) at least one board in
each reachable verdict class: both ok, colour refused but position ok, both refused. Any disagreement is reported with
its seed and case index, and the test is kept failing rather than adjusted. Limits: the plans are random periodic plans,
not highways found on real ants, and the oracle is Python `hwy.run`, not Rust `reference::Ant`.

### 2026-12-06 17:28 (+1300) · a609987 · observation
Oracle test ran as registered (`results/oracle_method_b.log`, exit 1). Correction to the registration entry above: its
header says 17:30, but it was committed at 17:26 (before the script existed). Results: (P1) held, 0 disagreements on 400
boards and 49 distinct rules, with every first failure (t, cell, got, want) matching brute force; (P2) vacuous, because
no required board was consistent and finite (47 of 400 plans consistent, 0 finite), so no family (i) board was built;
(P3) **failed**: all 400 boards were refused by both tests, so the colour-refused-but-position-ok path and the certified
path were never exercised. Cause, read after the run: a random plan reads non-zero colours on cells it enters for the
first time, and translated along the drift these need non-zero colour on a whole tail, so no finite board realises it.
The registered design therefore cannot test what the review asked for. It stays committed as run; it is not adjusted.

### 2026-12-06 17:33 (+1300) · fe4a79e · registration
Amendment A1 to the Method B oracle test, registered before the A1 code exists. Replaces random plans with plans taken
from certified highways, as the review proposed. The run above stays committed as the record of the failed design.
Inspected before writing this (no Method B output looked at): the list of certified rows in the archived
`experiments/archive/2026-10-highway-decider/results/decide_all.csv`; 18 rules with n in 3..7 have a certified row
(ok and oracle True) at t <= 300000.
- Script `scripts/oracle_method_b_a1.py` (stdlib only); log `results/oracle_method_b_a1.log`, output
  `results/oracle_method_b_a1.json`. Rules: those 18, each at its earliest certified t, read from the CSV at run time.
- Per rule: C = `hwy.run` from the empty board at heading N (as the archive's `verify_from_zero` did) for t updates;
  plan = `plan_from_board(rule, C, pose, P)`, which must close with drift (dx, dy) or the rule is reported and skipped;
  R = `required_initial` board when consistent and finite.
- Boards per rule: C, R (if built), and 60 debris boards (seed 20261206, one `random.Random` for the whole run, rules in
  CSV-sorted order), alternating base C and base R (C when R was not built). Debris as in the original registration:
  1 to 6 cells, even-indexed cells on the footprint (phase uniform, k in [0, 12]), odd-indexed off it, colours uniform in
  1..n-1. Oracle and comparison unchanged: brute-force `hwy.run` for (k_bp + 3) * P updates.
Predictions: (P1) zero disagreements over all boards; (P2) every C and every built R certified colour-exact; (P3)
coverage: each of both-ok, colour-refused-but-position-ok and both-refused occurs at least once, and position-refused-
but-colour-ok never occurs (it is impossible by construction; seeing it means a bug). Any failure is reported with rule
and board index and left failing.

### 2026-12-06 17:36 (+1300) · 9f1a6d4 · observation
A1 ran as registered. A first attempt at 9f1a6d4 crashed while reading the CSV (rows with an empty `t`), before any
comparison; its log was moved to `scratch/` and the fix (skip rows without `t` or `P`) was committed alone before the
logged run (`results/oracle_method_b_a1.log`, exit 0, 25 s). 18 rules tested, none skipped; every plan closed with the
archived drift and every `required_initial` board was consistent and finite. (P1) held: 0 disagreements on 1,116 boards.
(P2) held: all 36 reference boards (C and R) certified colour-exact. (P3) held: both ok 39, colour refused but position
ok 32 (in 9 rules: RLRL 7, RLRLRL 11, RRLRRL 7, RRLRRLL 3, and one each in RRL, RRLLRLR, RRLR, RRLRRLR), both refused
1,045, position refused but colour ok 0. Max replay horizon 6,912 updates. A second run gave a byte-identical JSON.
Confidence high that `method_b` matches brute force on these plans and boards; the oracle is Python `hwy.run`, not
`reference::Ant`. README gets an appended dated section. Still open from the review: T2's position-aware label, gating
`anchor_pass` on the Ke witness, the independence wording, the NOTEBOOK 09:00 claim, and the blog post.

### 2026-12-06 17:40 (+1300) · d9ec157 · deviation
Two record fixes. (1) The 17:36 observation's header names 9f1a6d4, but the logged A1 run was at 086cd4c (the fix
commit), as `results/oracle_method_b_a1.log` records. (2) The two registration pushes did not have their CI run IDs
recorded before the checks ran, against the practice adopted from Q33 A9. Recorded now, after the fact: a609987, push
runs Simulator 47608224349, CUDA 47608224304, Small reproducibility 47608224308, Research blog 47608224312, Portable GPU
47608224371 (all success), Rust correctness 47608224311 cancelled by a later push; 2d290ef, Simulator 47608364504, CUDA
47608364505, Research blog 47608364567, Portable GPU 47608364473, Small reproducibility 47608364466 (all success), Rust
correctness 47608364513 cancelled. Neither registration changed code, so the cancelled Rust runs test nothing new.

### 2026-12-07 08:59 (+1300) · a33a943 · intent
Session start, consolidation only (no new experiment): close the open findings of the two automated reviews on PR #46
(heads 0d53524 and 44283c3). Written after read-only inspection (reviews, inline comments, this folder) and after the
merge of origin/main into this branch (a33a943, a merge commit; conflicts in blog/experiment-guides.tsv and
notes/highway-persistence-priority-2026-12-04.md were append-append, both sides kept). Header convention from this
entry on: the header time is the box wall clock (NZDT) when the entry is written, before the commit that contains it;
the commit and push times govern.

### 2026-12-07 08:59 (+1300) · a33a943 · deviation
Corrects 2026-12-04 09:00 intent, 09:01 intent and 09:02 deviation (drafting claims). "Drafted after the registration
commit (09:00-09:00 NZDT)", "drafted 09:01-09:01" and "drafted 09:02-09:02" are not supported by anything in the record
and are withdrawn. What the record shows: registration 55f37e5 committed 08:57:27 NZDT and CI-stamped from 19:57:45 UTC
(08:57:45 NZDT); anchor instruments 1186c7c (449 added lines, including the 80-line Rust example) committed 09:00:07,
2 min 40 s later; controls 856e62b committed 09:01:22; transfer 3fef639 committed 09:02:32. Each was committed after the
registration push and first executed after its commit (anchor: failed launch 20:00:12 UTC, logged run 20:00:28 UTC at
2c8fb8b; controls 20:01:26 UTC; transfer 20:02:37 UTC). When the code was drafted is not shown; the honest statement is
"committed after registration; not run on data before registration".

### 2026-12-07 08:59 (+1300) · a33a943 · deviation
Corrects 2026-12-06 17:30 registration ("Registered before writing the test") and 17:33 registration ("registered before
the A1 code exists"). Record: a609987 committed 17:26:19 NZDT, CI-stamped from 04:26:28 UTC; `oracle_method_b.py` was
first executed at 04:27:04 UTC (38 s later) while still **uncommitted** (its log says so) and was committed only with its
results in fe4a79e (17:27:21). That is also a departure from the commit-before-first-execution practice of 2026-12-04,
not disclosed until now. 2d290ef committed 17:28:02, CI-stamped from 04:28:12 UTC; the 88-line A1 script was committed
16 s later (9f1a6d4, 17:28:26), its first attempt started 04:28:26 UTC and crashed reading the CSV, and the logged run was
04:28:35 UTC at 086cd4c. The record supports only: each design was frozen in a commit and pushed (CI-stamped) before its
run. It does not show that either script was written after its registration; they may have been drafted before. For P1
(a mechanical agreement test against brute force) this does not change the result, but the wording was wrong.

### 2026-12-07 08:59 (+1300) · a33a943 · deviation
Corrects the headers of every 2026-12-06 entry: they are **not** wall-clock times. Each is later than the commit that
contains it: 14:30 registration in 68b8095 (committed 14:23:09); 14:45 observation in 59cde45 (14:24:56; the scan itself
started 01:24:15 UTC = 14:24:15 NZDT); 17:30 registration in a609987 (17:26:19); 17:28 observation in fe4a79e (17:27:21);
17:33 registration in 2d290ef (17:28:02); 17:36 observation in d9ec157 (17:29:50); 17:40 deviation in 44283c3 (17:30:42).
Read those entries by commit time. The 2026-12-04 headers are all at or before their commit times (checked with git blame).

### 2026-12-07 08:59 (+1300) · a33a943 · deviation
Corrects 2026-12-06 17:36 observation: "in 9 rules" should be **8** (the entry's own list names eight). From
`results/oracle_method_b_a1.json` summary.by_rule, recounted today: RLRL 7, RLRLRL 11, RRLRRL 7, RRLRRLL 3, RRL 1,
RRLLRLR 1, RRLR 1, RRLRRLR 1 = 32 boards in 8 of 18 rules. 25 of the 32 come from the three rules that repeat a shorter
word (RLRL = (RL)^2, RLRLRL = (RL)^3, RRLRRL = (RRL)^2), where colour c and c + |word| always share a turn; 7 come from
the other five. The A1 rules have n = 3..7, so n = 12 (the transfer case) is not covered. The d9ec157 commit message also
says 9; commit messages are not rewritten. Provenance note: `oracle_method_b.log` records Python 3.13.5 and the A1 log
3.12.15 (CI uses 3.12); both scripts are stdlib only.

### 2026-12-07 09:00 (+1300) · 302a122 · registration
Review round 2 checks, registered before any of their code is committed or run (this commit holds only this entry; it is
pushed alone and its CI run IDs are recorded before the first run). Three small checks, stdlib Python, seconds to a few
minutes of one core. No decision rule of the original experiment, A1, or the frozen results files is changed; every
output goes to a new file in `results/`.

**H (oracle horizon independent of Method B; amendment A2 to the Method B oracle test).** Script
`scripts/oracle_method_b_a2.py`, log `results/oracle_method_b_a2.log`, output `results/oracle_method_b_a2.json`.
Rebuild the 1,116 A1 boards exactly as A1 does (same CSV selection, seed 20261206, same `add_debris`, same order) and
rerun brute-force `hwy.run` with a horizon that does not call `hwy._thresholds` or Method B's hit list: with
p(z) = (z - a)·v, |v|^2 = v·v, rho_min/rho_max = min/max of r[i]·v over the plan,
k_ext = max(0, ceil((max over non-zero z of D of p(z) - rho_min) / |v|^2)) + ceil((rho_max - rho_min) / |v|^2), and
H_ext = (k_ext + 40) * P (40-period margin). Comparison as in A1 (both verdicts and both first failures, normalised).
Predictions: (H0) every rebuilt board's rule, index, kind and debris list equals the A1 JSON row (else the run is
reported as not reproducing A1 and H1 is not scored); (H1) 0 disagreements between `method_b` and the extent-horizon
brute force on all boards, equivalently 0 changed brute-force results relative to A1 (p ~ 0.95; the reviewer's
(2 k_bp + 40) P rerun found 0); (H2) H_ext >= the A1 horizon (k_bp + 3) P on every board (expected by construction;
a violation means a breakpoint beyond the board's extent, i.e. a bug). Exit 1 on any failure; failures are reported, not
adjusted.

**G (anchor gated on Ke's witness; offline rerun path).** Code change in `scripts/anchor.py`: `anchor_pass` also
requires `ke_witness.sha_ok` and `ke_witness.embedded_equal`; the witness is read from $KE_WITNESS if set, else from
the scratch cache, and fetched over the network only when neither exists and ANCHOR_OFFLINE is unset (with
ANCHOR_OFFLINE=1 and no local copy the check records `missing` and the anchor fails). Runner `scripts/run_gate.sh`
(fresh CARGO_TARGET_DIR, stops on a failed build, logs UTC start, HEAD, binary sha256, exit statuses) to
`results/anchor_gate.log`. (G1) with the cached witness (sha256 440ef4af...), offline: exit 0, anchor_pass true, and the
output JSON byte-identical to the frozen `results/anchor.json` (copied to `results/anchor_gated.json`). (G2) negative
control: a copy of the witness with one trailing newline appended (sha changes, JSON still parses), offline: exit 1,
anchor_pass false, sha_ok false, all of A1-A5 still ok (the old `anchor_pass` would have passed this). (G3) offline with
KE_WITNESS pointing to a missing file and no network: exit 1, anchor_pass false, no network access attempted. G2/G3
outputs stay in scratch/; their summaries go in the log.

**L (position-aware T2 label).** Code change in `scripts/transfer.py`: add a key `verdict_position_aware` after
`verdict` ("colour word refused; motion certified (position-only)" when colour-exact refuses and position-only
accepts; "witness: true obstruction (motion refused)" when both refuse; the two certified cases keep their wording); the
existing colour-exact `verdict` key is unchanged. Rerun `transfer.py` on the existing scratch dumps after checking their
sha256 against `results/transfer.log` (ad39b3b9..., 4213ce00...); output `results/transfer_labelled.json`. (L1) dumps
match; the output equals `results/transfer.json` except for the one added key, whose value is "colour word refused;
motion certified (position-only)". If the dumps do not match, regenerate them with the unchanged dumper first.

Not registered and not done today: the reviewer's question whether Method B's earliest colour-exact certificate from
K = 3 is about K = 34 (a new measurement; left open).

### 2026-12-07 09:03 (+1300) · 79aba8f · observation
CI on the registration push b1d8583, run IDs listed at 20:00:47 UTC before any of the three checks ran (first run started
20:02:12 UTC): pull_request runs CUDA 47694886622, Small reproducibility 47694886727, Simulator 47694886754, Portable GPU
47694886757, Research blog 47694886752 (all later success), Rust correctness 47694886734 (cancelled by the instrument
push); push runs CUDA 47694876239, Simulator 47694876294, Small reproducibility 47694876262 (success), Rust correctness
47694876242 (cancelled). The registration changed no code. Instruments committed alone in 79aba8f (09:02:02 NZDT),
drafted after the registration push in this session; all three checks ran at 79aba8f (rustc 1.98.1, fresh
CARGO_TARGET_DIR, build exit 0, trace binary sha256 ffd253d1...; Python 3.12.15).
- **H (A2)**: as registered, all held. (H0) all 1,116 rebuilt boards equal A1's rows (rule, index, kind, debris).
  (H1) 0 disagreements between `method_b` and the extent-horizon brute force, and 0 brute-force results changed
  relative to A1. (H2) H_ext >= the A1 horizon on every board; k_ext from 3 to 26 periods, max H_ext 21,504 updates
  (A1 max 6,912), smallest ratio H_ext / H_A1 3.1. 2 s; a second run gave a byte-identical JSON.
  (`results/oracle_method_b_a2.{json,log}`.)
- **G**: as registered, all held. (G1) cached witness offline: exit 0, anchor_pass true, output byte-identical to the
  frozen `results/anchor.json` (copied to `results/anchor_gated.json`). (G2) tampered witness: exit 1, anchor_pass
  false, sha_ok false, A1-A5 all still ok, so the gate is what fails it (the old anchor_pass would have passed).
  (G3) missing witness offline: exit 1, anchor_pass false, recorded as missing, no fetch. (`results/anchor_gate.log`.)
- **L**: as registered. Dumps match `transfer.log`; `results/transfer_labelled.json` equals `results/transfer.json`
  except the added key, verdict_position_aware = "colour word refused; motion certified (position-only)".
  (`results/transfer_labelled.log`.)
Interpretation: the Method B oracle agreement does not depend on Method B's own breakpoint list for its horizon, on
these boards (n = 3..7, synthetic debris); it says nothing new about n = 12. No result of the original experiment changes.

### 2026-12-07 09:04 (+1300) · b9e9543 · decision
Write-up. notebook.ipynb rebuilt by `scripts/build_notebook.py` with a "Review responses and corrections" section and
executed from a clean kernel by the new `scripts/execute_notebook.py` (its nbconvert/ipykernel/nbformat come from its
PEP 723 header, not uv.lock); the provenance cell shows b9e9543. (build_notebook.py and execute_notebook.py were
committed in b9e9543 with the results; they are write-up tools, not instruments of H, G or L.) Homepage evidence link
repinned to b9e9543, which holds both dated corrections. A short draft post in `blog/_drafts/` (not published; drafts
are public source). Still open: the K ~ 34 colour-exact question, the oracle test at n = 12 and on non-repeated words.

### 2026-12-08 08:54 (+1300) · 11c4521 · intent
Session start, consolidation (review round 3 of PR #46, automated review of head 11c4521 posted 2026-12-07T17:48Z =
2026-12-08 06:48 NZDT). Written after read-only inspection (the review, this folder, AGENTS.md, notes/ACTIVE.md, the
archived `decide_all.csv` row counts by n). Plan: small separate commits for Should-fix 1 and Minors 1, 2, 3, 5, 7;
verify that the script fixes do not change committed outputs; then, if time allows, register (alone, pushed, CI run ID
recorded) and only then implement and run an oracle check of Method B at n >= 8 (the review's question). Minor 4
(registration text or pointer in the README inside the registration commit) applies from today. Minor 6 (1.08 MB JSON):
not rewritten; future result files stay compact.

### 2026-12-08 08:54 (+1300) · 11c4521 · deviation
Corrects 2026-12-07 09:03 observation: "Instruments committed alone in 79aba8f (09:02:02 NZDT), drafted after the
registration push in this session" should read: committed after the registration push; drafting time not recorded.

### 2026-12-08 08:56 (+1300) · 5795912 · observation
Review round 3 fixes, one commit each: Should-fix 1 (dated correction above, 098af04); Minor 1 `scripts/anchor.py`
returns sha_ok false before parsing when the witness sha differs, and a parse failure of a correct-sha file is caught
(ValueError, KeyError, TypeError) and recorded, so a failed-gate JSON is always written (3427771); Minor 2
`scripts/execute_notebook.py` pins nbformat 5.11.1, nbconvert 7.17.2, ipykernel 7.4.0, the versions in the uv cache
environment created 2026-12-07 09:03:53 NZDT, 33 s before the notebook commit 11c4521 (so very likely the one that
executed the committed notebook); `execute_notebook.py.lock` (uv lock --script) resolves to the same versions as that
environment's freeze (`execute_notebook.versions.txt`, 49 packages) plus 4 platform-only packages; uv.lock untouched;
the notebook was not re-executed (9f0d71c); Minor 3 `scripts/run_gate.sh` builds in a fresh `mktemp -d` target when
CARGO_TARGET_DIR is unset, refuses a given one that already holds the example, and replaces
`results/anchor_gated.json` only when G1 exits 0 (de8abf3); Minor 5 appended README correction, ratio range 3.1 to
11.0 (37c17be); Minor 7 blog draft now says "the position-only test certifies..." (25d41bc, a draft, edited directly).
Minor 4 adopted from today; Minor 6 left as is (file not rewritten).
Check (`scripts/check_review3.sh`, committed in 5795912 before it ran; `results/review3_checks.log`): first and only
run started 19:55:54 UTC (08:55:54 NZDT), exit 0, 42 s wall, in a throwaway worktree of 5795912, offline, rustc 1.98.1.
R1 run_gate.sh in a fresh target: build 0, G1 0 and anchor_gated.json byte-identical to the frozen anchor.json, G1-G3
log lines identical to the committed anchor_gate.log, trace binary sha256 ffd253d1... (same as 2026-12-07). R2 the
populated target is refused (exit 2). R3 well-formed non-Ke JSON, R4 missing file, R5 non-JSON file: each exit 1 with
the output JSON written, sha_ok false, anchor_pass false (R4 records `missing`). R6 no CARGO_TARGET_DIR: mktemp build,
non-Ke witness, G1 exit 1 and anchor_gated.json left as committed. No committed result changed. Not re-run: run_review2.sh
(H/L), whose scripts were not touched.

### 2026-12-08 08:58 (+1300) · eefb75c · registration
**N8: Method B oracle check at n >= 8 (review round 3 question), registered before any of its code is committed or
run.** This commit holds only this entry and a README pointer; it is pushed alone and its CI run IDs are recorded before
the first run. What I looked at before writing this: the archived `decide_all.csv` (sha256 d8eff1e3...) row counts and
the P values of eligible rules by n (pool sizes below; every eligible P <= 1,968), and that the archival transfer case
RRLLRRLLLRLR (n = 12) is in the CSV only at t >= 38,965,020. No Method B or brute-force output at n >= 8 has been
computed. Script `scripts/oracle_method_b_n8.py` (stdlib, imports `hwy`, `add_debris`, `norm` and A2's `k_ext` and
`brute_h` unchanged), log `results/oracle_method_b_n8.log` (UTC start, HEAD, input sha256s, exit status), output
`results/oracle_method_b_n8.json` kept compact (summary, failures and one short row per board; Minor 6).

Stratum S (sample of archived certified highways). Eligibility exactly as A1 except n: rows with t and P present,
ok True, oracle True, t <= 300,000, 8 <= n <= 12; per rule the smallest such t with its P and drift. Pool: n = 8: 16
rules, 9: 24, 10: 54, 11: 98, 12: 197. Selection, fixed here: for each n in 8..12, sorted(eligible rules of length n),
then `random.Random(20261208 + n).sample(pool, min(6, len(pool)))`, sorted; at most 30 rules. Per rule, as A1: blank
run to t, `plan_from_board`; a rule whose plan does not close or whose drift differs from the archive is skipped and
recorded. Boards as A1: C (the blank-start board at t), R (`required_initial`, if consistent and finite) and 60
debris boards from `add_debris` (alternating C/R base as in A1), one `random.Random(20261208)` stream over the
selected rules in sorted order. Cap: 30 x 62 = 1,860 boards.
Stratum T (the archival n = 12 case itself). From the hash-checked dumps in `scratch/tdumps` (sha256 ad39b3b9...,
4213ce00..., as `results/transfer.log`): the K = 100 board with its own plan (T1's plan), the K = 3 board with that
plan moved to the K = 3 pose (T2's plan3), R = `required_initial(plan100)` if built, and 60 debris boards on the
K = 100 board, `random.Random(20261208 + 100)`. If a dump hash differs, T is not run (reported uninformative; no
regeneration in this check).
Horizon rule (as A2): brute-force `hwy.run` for H_ext = (k_ext + 40) P, k_ext from the board's extent along v and the
plan's offsets only (no `_thresholds`, no Method B hit list). Comparison as A1/A2: both verdicts and both normalised
first failures.

Predictions. (N1) 0 disagreements between `method_b` and the extent-horizon brute force on every tested board of S
and T (p ~ 0.9). (N2) every C and R board of S, and the K = 100 and R boards of T, certified colour-exact (p ~ 0.9).
(N3) the K = 3 board of T: `method_b` colour-exact refused with first failure (1982, 16, 94, (-66, -198), 1, 0) and
position-only certified, as in `results/transfer.json`, and brute force agrees (p ~ 0.9). (N4, coverage, not a pass
condition) at least one S board refused colour-exact but certified position-only (p ~ 0.6), and 0 boards certified
colour-exact but refused position-only (any is a bug). Reported descriptively: classes by n, distinct colours read by
each plan's word (an n-colour rule whose highway reads few colours tests less than its n suggests), max H_ext, time.
Pass: N1, N2 and N3 hold. Fail: any of them fails; a failure is reported as a failure, not adjusted, and the instrument
exits 1. Uninformative: the script crashes before the comparisons, or fewer than 3 rules are tested at some n (that n is
reported uninformative; the rest still scored), or the run exceeds 15 min wall at RAYON_NUM_THREADS=2-scale compute
(killed, reported incomplete). A first failed attempt (crash) is kept in scratch/ and disclosed; a fix is committed
alone before the logged run. No census, no reserved input, no confirmation; nothing here changes A1, A2 or a frozen
result.

### 2026-12-08 09:01 (+1300) · 9a9a2ec · observation
N8 as registered (9ffda72, committed 08:58:08 NZDT and pushed alone). CI run IDs on 9ffda72, listed 19:58:37 UTC
(08:58:37 NZDT) before the instrument was committed: push runs Rust correctness 47905838453, CUDA 47905838666, Simulator
47905838441, Small reproducibility 47905838230; pull_request runs Small reproducibility 47905853381, Portable GPU
47905853264, Simulator 47905853060, Research blog 47905853315, CUDA 47905853107, Rust correctness 47905853103 (all
in progress or pending at listing). Instrument committed alone in 9a9a2ec (08:59:58 NZDT), after the registration
push; drafting time not recorded. Two tool-call slips before the run, neither executed the instrument: one call failed
to spawn (nothing written), and the next tried to run `run_n8.sh` before the files existed ("cannot open", exit 2,
no log). Logged run (`results/oracle_method_b_n8.log`): start 20:00:01 UTC (09:00:01 NZDT) at 9a9a2ec, exit 0, 29.5 s,
Python 3.12.15; dumps' sha256 matched. A second run gave identical JSON apart from the `seconds` field.
- Selection: pools n = 8..12: 16, 24, 54, 98, 197; 30 rules drawn (6 per n), none skipped, R built for all; boards
  1,923 (S 1,860, T 63).
- (N1) held: 0 disagreements between `method_b` and the extent-horizon brute force on all 1,923 boards (max H_ext
  78,876 updates in S, 18,644 in T).
- (N2) held: every C and R board in S, and the K = 100 and R boards in T, certified colour-exact.
- (N3) held: on the K = 3 transfer board `method_b` refuses colour-exact at (1982, 16, 94, (-66, -198), 1, 0) and
  certifies position-only, and brute force gives exactly the same.
- (N4) coverage: 54 boards refused colour-exact but certified position-only (S: n = 8: 6, 9: 11, 10: 4, 11: 9, 12: 23;
  T: 1); 14 of the S ones come from RLRLRLRLRLRL = (RL)^6, a repeated word; 0 boards certified colour-exact but refused
  position-only. Classes overall: both ok 64, colour refused / position ok 54, both refused 1,805.
- Caveat on n: 14 of the 30 S plans read all n colours; the others read 6 to 11 (e.g. five rules share a P = 18
  highway reading 6 colours). In T the plan reads all 12 colours.
Interpretation: on these plans and boards Method B agrees with brute force at n = 8..12, including the conclusion's own
n = 12 board, whose position-only verdict is now checked directly by brute force over (k_ext + 40) P updates (a finite
horizon chosen from the board's extent, not a proof of "forever" beyond what Method B's argument gives). Same limits:
the oracle is the Python `hwy.run`, debris is synthetic, plans come from certified blank-start highways with t <= 300,000.

### 2026-12-09 08:49 (+1300) · a659b33 · intent
Session start, consolidation (review round 4 of PR #46, automated review of head a659b33 posted 2026-12-08T17:47Z =
2026-12-09 06:47 NZDT). Written after read-only inspection (the review, notes/ACTIVE.md, the 4 December summary, open
PRs, this folder). No new experiment and no new registration of a risky prediction. Plan, one commit each: Should-fix 3
(`oracle_method_b_n8.py` reports a three-valued verdict, exit 3 when stratum T is not run) with Minor 2 (wall time out
of the result JSON, into the log); Minor 1 (`run_gate.sh` removes the mktemp target it created); Should-fix 2 (README
and NOTEBOOK: for a plan reading all 12 colours, the position-only certificate is oracle-checked on one board, with
class counts by kind); Should-fix 1 (notebook N8 cell, re-executed with the pinned script; draft post's "unsure"
section). The review's question (how many of the 1,805 both-refused boards fail colour and position at the same
update) needs first failures that the committed JSON does not store: answered by a post hoc descriptive script,
committed before it runs, with no prediction and no effect on any verdict. Committed results are not rewritten; a rerun
of N8 with the edited script goes to scratch/ and is compared with the committed JSON (expected identical apart from
`seconds` and the verdict field's wording).

### 2026-12-09 08:52 (+1300) · d679fe9 · observation
Review round 4 fixes and checks. Should-fix 3 + Minor 2 (52e23f3): `oracle_method_b_n8.py` now writes verdict
"pass" / "fail" / "uninformative_T" and exits 0 / 1 / 3; wall time goes to stderr (so into run_n8.sh's log), not the
JSON. Check, run 2026-12-09 08:50:01-08:50:58 NZDT by file mtimes (not logged to results/; outputs in
scratch/r4/): rerun with the hash-checked dumps exit 0 in 29.5 s, JSON equal to the committed
`results/oracle_method_b_n8.json` with its `seconds` field removed; rerun with a missing dump directory exit 3,
verdict "uninformative_T", N1 and N2 true, N3 null (previously "fail", exit 1). Committed result file not rewritten (it
keeps its `seconds` field). Minor 1 (d6b34b4): `run_gate.sh` sets an EXIT trap that removes the mktemp target only
when the script created it; checked with the same snippet on a stub (directory gone after exit 5); the full gate (a
release build) was not rerun.
Should-fix 2, coverage of N8, counted from the committed rows: certified and required boards (S C/R 60, T K100/R 2)
62, all certified both ways; T K3 board 1, colour refused / position certified; S debris 1,800: both refused 1,745,
colour refused / position certified 53, both certified 2; T debris 60: 60 / 0 / 0. Of the 6 sampled n = 12 plans only
RRRLLLRRLRRL reads all 12 colours, and none of its boards is colour-refused but position-certified; the 23 such S
boards at n = 12 come from plans reading 10 ((RL)^6, 14 boards), 11 (2), 8 (2) and 6 (5) colours. So for a plan that
reads all 12 colours, a position-only certificate that differs from the colour-exact verdict is checked against brute
force on exactly **one** board, the K = 3 transfer board (N3). That is a direct check of the conclusion's own case, but
n = 1; N8 does not show that the position-only path is oracle-tested at n = 12 in general. Most of N8's agreement (1,805
of 1,923 boards, 94%) is agreement on refusals.
Question 1 (post hoc, descriptive; script d679fe9 committed before it ran; `results/posthoc_n8_failure_timing.{json,log}`,
run 19:51:30-19:52:00 UTC = 08:51-08:52 NZDT, exit 0; it reran N8 and its rows equal the committed rows): of the 1,805
both-refused boards, **803 (44%)** have their first colour-exact and first position-only failure at the same update
(S 779, T 24; always the same cell), and **1,002 (56%)** fail colour-exact first (S 966, median gap 20 updates, range 1
to 1,307; T 36, median 68, range 4 to 196), 129 of them at a different cell. So on just over half of the
refusals N1 compared two distinct first failures; on the rest it was one comparison. No verdict changes.

### 2026-12-09 08:53 (+1300) · f03f0ca · decision
Write-up of review round 4. `scripts/build_notebook.py` gained an N8 section (2b: coverage by kind, the full-colour
n = 12 plan, the post hoc timing table); notebook rebuilt and executed from a clean kernel with the pinned
`execute_notebook.py` (13 cells, 0 errors). The draft post's "What I am unsure about" now says the n = 12 split case has
been checked by brute force once. The draft stays unpublished until Tim decides on the PR. Homepage card and atlas
unchanged (they make no N8 claim). Review Minor 3 (a debris variant that places only turn-neutral substitutions on the read
path, to exercise the position-only certify branch at n >= 8) is not started; if wanted it needs its own registration.
Nothing here is new data on any rule; no census, no reserved input, no confirmation.

### 2026-12-10 08:48 (+1300) · 5ec5e71 · intent
Session start, consolidation (review round 5 of PR #46, automated review of head 5ec5e71 posted 2026-12-09T17:46Z =
2026-12-10 06:46 NZDT; no blocking or should-fix items). Written after read-only inspection (the review, AGENTS.md,
notes/ACTIVE.md, this folder; clone clean and equal to origin at 5ec5e71). No new experiment, registration,
confirmation, census or check. Plan, small commits: Minor 1 (`posthoc_n8_failure_timing.py`: when the N8 rerun exits 3
because stratum T was not run, compare and tabulate S rows only, record T "not run", exit 3); Minor 2 (gap median via
`statistics.median`, the old upper median kept as `upper_median` so the change is visible); Minor 3 (`run_posthoc_n8.sh`
mirroring `run_n8.sh`, logging command, arguments, output locations, UTC start, HEAD, sha256s and exit status; README
note that "the committed results did not change" for the round-4 N8 rerun rests on an unlogged rerun). The review's
question (are the 129 colour-first refusals at a different cell concentrated in a few plans?) is answered by a per-plan
tabulation added to the same post hoc script: post hoc, descriptive, no prediction, script committed before its logged
run. Runs: (a) a fresh clone without scratch/ (expect exit 3 and the committed S figures 779 / 842 / 124, n = 966,
median 20); (b) this clone with the hash-checked scratch/tdumps (expect exit 0 and the committed T figures 24 / 31 / 5).
New outputs get new file names; the committed `results/posthoc_n8_failure_timing.{json,log}` are not rewritten.

### 2026-12-10 08:55 (+1300) · f1f5543 · observation
Review round 5 fixes and runs. Times: the script edits (e872f4b, committed 08:49 NZDT) and `run_posthoc_n8.sh`
(f505274, committed 08:49 NZDT, pushed before any run) were drafted in this session after the 08:48 entry; neither was run
on data before its commit. Logged runs, both at head f505274:
- Fresh clone of the pushed branch, no `scratch/` (command and paths in
  `results/posthoc_n8_failure_timing_r5_fresh_noT.log`; `sh experiments/active/2026-12-highway-exact-footprint/scripts/run_posthoc_n8.sh experiments/active/2026-12-highway-exact-footprint/scratch/tdumps posthoc_n8_failure_timing_r5_fresh_noT`):
  start 19:49:51 UTC (08:49:51 NZDT), N8 rerun exit 3, all 1,860 S rows identical to the committed ones, script exit 3,
  T "not run". S: same update / same cell 779, colour earlier / same cell 842, colour earlier / other cell 124; gaps
  n = 966, min 1, median 20.0 (upper median 20), max 1,307. Matches the committed round-4 S figures. The two output files
  were copied unchanged into this clone's `results/`.
- This clone, dumps sha256-matched (`sh experiments/active/2026-12-highway-exact-footprint/scripts/run_posthoc_n8.sh`,
  `results/posthoc_n8_failure_timing_r5.log`): start 19:49:44 UTC (08:49:44 NZDT), N8 rerun exit 0, all 1,923 rows
  identical, script exit 0. T: 24 / 31 / 5, gaps n = 36, min 4, median 68.0 (upper median 68), max 196. No committed
  number changes (Minor 2: both medians equal their upper medians). S per-plan rows identical between the two runs.
Question (post hoc, descriptive, no prediction): the 129 colour-first refusals at another cell are spread across plans:
28 of 31 plans have at least one; max 12 per plan (RRLRRLLRRL, reading 6 colours); top three 32 of 129; (RL)^6 6 of 46;
plans starting RLRLRL 33 of 220 both-refused; T rule 5 of 60. Interpretation: no plan family dominates, so this does not
point to a short list of plans for exercising the position-only path. A future registered position-only check is only a
possibility; nothing is registered, run, or scheduled.

### 2026-12-10 08:52 (+1300) · cba4457 · decision
Notebook re-executed from a clean kernel with the pinned `scripts/execute_notebook.py` (`uv run --script
experiments/active/2026-12-highway-exact-footprint/scripts/execute_notebook.py`) so the provenance cell lists the four
new result files; apart from execution timestamps, only the provenance cell's output changed (4 new hashes, git
cba4457). The notebook's N8 timing cell still reads the round-4 `posthoc_n8_failure_timing.json` (its figures are
unchanged); the per-plan table is in the README only, not added to the notebook. Draft post unchanged and unpublished.
End of the round-5 chunk: no new registration, confirmation, census or check; nothing run beyond the two post hoc runs.

### 2026-12-10 08:53 (+1300) · 7791e40 · deviation
Correction to the 2026-12-10 "08:55" observation entry above (not edited): its timestamp is wrong. It was written and
committed at about 08:51 NZDT (commit cba4457), before the 08:52 decision entry; "08:55" was an estimate entered
before writing.

### 2026-12-10 08:51 (+1300) · 5c7e0de · deviation
Further timestamp correction (entries above not edited; header time here taken from `date`). By commit times, the
round-5 entries were written: "08:48" intent (correct, commit a015866 08:49:35 NZDT); "08:55" observation at about
08:51 (cba4457, 08:51:12); "08:52" decision at about 08:51 (7791e40, 08:51:27); "08:53" deviation at about 08:51
(5c7e0de). The headers' minutes were estimates written ahead of time; commit times are authoritative. Order of events
is unchanged: scripts committed and pushed (08:49) before both logged runs (start 19:49:44 and 19:49:51 UTC = 08:49:44
and 08:49:51 NZDT).

### 2026-12-11 08:55 (+1300) · 33fbc6f · observation
Review round 6 (no blocking or should-fix items). Minor 1: the round-5 phrase "spread across plans" could read as
homogeneous. Post hoc, descriptive, no prediction: `scripts/posthoc_plan_heterogeneity.py` (stdlib only) was committed
and pushed (33fbc6f, 08:55 NZDT) before its one logged run (start 19:55:40 UTC = 08:55:40 NZDT, exit 0,
`results/posthoc_plan_heterogeneity_r6.{json,log}`) on the committed `results/posthoc_n8_failure_timing_r5.json`.
Pooled rate 129 / 1,805 = 7.1%; Pearson χ² of the 2 × 31 table 77.0 on 30 df (71.5 over the "yes" cells only, matching
the review); χ²(30) 99.9th percentile 59.7. By colours read: 6 8.8%, 8 7.9%, 9 6.0%, 10 4.7%, 11 7.9%, 12 5.0%, so a
lean towards plans reading fewer colours, not monotone. Interpretation unchanged (no short list of plans), now stated as
broad but uneven; a README paragraph is appended. Minor 2 noted: this header's time is from `date` at write time.
No new registration, check, census or confirmation; no committed number changes; notebook not re-executed.

### 2026-12-14 08:57 (+1300) · 5b77903 · observation
Review round 7 (automated, posted 2026-12-12 06:41 NZDT, reviewing e56a649...1663f6a; no blocking or should-fix
items). Minor 1: every plan's expected "yes" count is < 5 (min 3.29; all 31 plans), so the χ²(30) reference is weak.
Minor 2: the script docstring said `python3`; it now says `uv run --frozen python`. Post hoc, descriptive, not a
registered test: `scripts/posthoc_plan_heterogeneity.py` gained optional `<draws> <seed>` arguments (permutation of the
129 "yes" labels over the 1,805 boards, plan sizes fixed, `random.Random(seed).shuffle`, stdlib only; p =
(count + 1) / (draws + 1)); without them its output is the round-6 output byte for byte (checked against
`results/posthoc_plan_heterogeneity_r6.json` with `cmp`, scratch output). New wrapper `scripts/run_plan_heterogeneity.sh`
logs UTC start, HEAD, sha256s, git status, Python version and exit status. Both committed and pushed alone as 5b77903
(08:56:10 NZDT); CI run IDs on that push, listed before the run: push 49156345991 (Rust correctness), 49156345814
(Small reproducibility checks), 49156345852 (Simulator checks), 49156345804 (CUDA compilation); pull_request
49156349713, 49156349708, 49156349668, 49156349637, 49156349646, 49156349685. One logged run (start 19:56:37 UTC =
08:56:37 NZDT, exit 0, `results/posthoc_plan_heterogeneity_r7.{json,log}`): 20,000 draws, seed 20261214, **0** draws
with χ² ≥ observed 76.989871 (max draw 74.67), p = 1 / 20,001 ≈ 5.0e-5. Same count as the reviewer's 0 / 20,000 with
their seed. χ² fields identical to r6; a rerun with PYTHONHASHSEED=7 to scratch was byte-identical. Interpretation
unchanged (broad but uneven); README paragraph appended. No new registration, check, census or confirmation; no
verdict or committed number changes; notebook not re-executed.

### 2026-12-16 08:50 (+1300) · d4b931e · observation
Review round 8 (automated, posted 2026-12-15 06:42 NZDT, reviewing 1663f6a...2ab5868; no blocking or should-fix
items). Minor 1: `scripts/run_plan_heterogeneity.sh` used repo-relative paths, so a run from another directory failed
after starting to write its log. Fixed in d4b931e: the wrapper now resolves the repo root from its own location
(`git -C "$(dirname "$0")" rev-parse --show-toplevel`) and changes there before anything else, exiting 1 if that fails;
the usage comment says so. (A plain `cd "$(git rev-parse --show-toplevel)"` was tried first and does not work outside
the repo, because `cd ""` succeeds in dash.) Checked by two scratch runs (name `zz_scratch_r8`, 20,000 draws, seed
20261214), one from `/tmp` and one from `scripts/`: both exit 0 and their JSON is byte-identical to the committed
`results/posthoc_plan_heterogeneity_r7.json`; the scratch outputs were deleted and not committed. The wrapper's sha256
changes (`7242c1e7…` → `7c184cd4…`), so the sha in `results/posthoc_plan_heterogeneity_r7.log` is that of the version at
5b77903, which is the version that produced it. Gap in the 2026-12-14 entry (not edited): the Rust correctness runs
listed for 5b77903 (push 49156345991, pull_request 49156349713) were **cancelled** when 2ab5868 was pushed, not passed;
Rust correctness passed on 2ab5868 and no Rust changed between them. No new registration, check, census or
confirmation; no verdict or committed number changes; notebook not re-executed.

### 2026-12-17 08:55 (+1300) · d0452d5 · observation
Review round 9 (automated, posted 2026-12-17 06:42 NZDT, reviewing 2ab5868...3d3de95; no blocking or should-fix
items). Minor 1: after the round-8 `cd` to the repo root, `sha256sum "$0"` failed when the wrapper was started by a
relative path, so the log silently lost the wrapper's own hash (stderr only; exit 0). The run from `scripts/` reported
in the 2026-12-16 entry presumably hit this; nothing from it was committed. Fixed in d0452d5: the wrapper takes an absolute
path of itself (`SELF`) before the `cd`, hashes and logs `$SELF`, and stops with exit 1 (after a log line) if
`sha256sum` fails. Checked by three scratch runs (names `zz_r9a`-`c`, 20,000 draws, seed 20261214) at 3d3de95 plus the
uncommitted edit: from `scripts/` with `sh run_plan_heterogeneity.sh`, from `results/` with `sh ../scripts/...`, and
from `/tmp` with an absolute path. All exit 0, all logs hold three sha256 lines, and all JSON is byte-identical to the
committed `results/posthoc_plan_heterogeneity_r7.json`; the scratch outputs were deleted and not committed. The
failure branch was not exercised. Wrapper sha256 `7c184cd4…` → `dd4469d4…`. No new registration, check, census or
confirmation; no verdict or committed number changes; notebook not re-executed.
### 2026-12-18 08:55 (+1300) · 0d789c6 · observation
Review round 10 (automated, posted 2026-12-18 06:42 NZDT, reviewing 3d3de95...f5d89f5; no blocking or should-fix
items). Minor 1: the `|| exit 1` on the `SELF=...` line never fired, because an assignment takes the status of its last
command substitution (`basename`); a failed `cd` only stopped the run one line later, with nothing logged. Fixed in
0d789c6: the directory is taken on its own line (`DIR=$(cd "$(dirname "$0")" && pwd) || exit 1`), so a failed `cd`
exits there. Minor 2: the log's `invocation` and first sha256 lines carried an absolute, machine-specific path. Fixed in
0d789c6: after the `cd` to the repo root, `SELF` is the repo-relative `$E/scripts/run_plan_heterogeneity.sh`, which is
what is logged and hashed. Checked by three scratch runs (names `zz_r10a`-`c`, 20,000 draws, seed 20261214) on
f5d89f5 plus the uncommitted edit: from `scripts/`, from `results/` with `sh ../scripts/...`, and from `/tmp` with an
absolute path. All exit 0, every log holds three sha256 lines and no `/home` path, and all JSON is byte-identical to the
committed `results/posthoc_plan_heterogeneity_r7.json`; the scratch outputs were deleted and not committed. The failed-`cd`
branch was exercised by running the script text with `$0=/nonexistent/x` from `/tmp`: exit 1 at the `DIR` line, no log
written. Wrapper sha256 `dd4469d4…` → `b1f8baa3…`. No new registration, check, census or confirmation; no verdict or
committed number changes; notebook not re-executed.

### 2026-12-25 12:21 (+1300) · de818dd · intent

Reconcile the position and pose clocks in the shared RL format, using the nine published
certificates, blank and Cai's spiral as fixed regression cases. Answers known from the
sources before drafting. No change to the pilot, transfer verdict or reserved data.

Index at `de818dd1d193580089bdfe5ceeb354ad03c3d71e`. Listed the entries, checked membership and ran
`rg -il 'interop|Cai|period.?104|spiral|footprint|RRRLL\b|ising model' notes/pruning-index/entries`.
Only `NR-20261026-wall-vs-memory-no-wall-porous` matched (a longer word ending in RRRLL).
Its 48 fresh-turn noise runs have a different model and objective. No match for certificate
interoperability or Cai's spiral. Run all fixed fixtures, exclude none. No rule search or new fit.

### 2026-12-25 12:23 (+1300) · 1ec3703 · observation

After registration 9d0234e, ran `uv run --frozen experiments/active/2026-12-highway-exact-footprint/scripts/test_rl_certificate.py -v`.
All five tests passed. All nine T values and T+105 gave the expected onsets, as did blank.
The distant obstacle failed at the future-read test. Cai's entry and next two endpoints
matched. These are external regression targets. Neither that prefix nor certificate rejection
establishes aperiodicity.

### 2026-12-25 12:24 (+1300) · 1ec3703 · decision

Extend the regression to the finite obligations in Cai's written proof. The two lap endpoints
have already been tested. Label sets and discrepancies have not been evaluated here.
Index `1ec3703939d2dfb39ccf62f4f0d77ed8920946a9`, query `rg -il 'Cai|spiral|fold|double lap' notes/pruning-index/entries`.
Incidental matches NR-20261022-additive-laws-order-blind, NR-20261025-crawler-window-single-letter,
NR-20261028-excursion-score-compact-d-calibrators, NR-20261218-bounded-passage-delays,
NR-20261224-contour-traffic and NR-20261224-fixed-exit-disk. None covers a growing RL double lap
(checks of additive laws, blob mutants, calibrators, uniformly bounded passages or boundary statistics).
Run the single published seed, no exclusions.

### 2026-12-25 12:25 (+1300) · dbeba6a · observation

After registration 7d9e308, `uv run --frozen experiments/active/2026-12-highway-exact-footprint/scripts/check_cai_fold.py`
gave 2,264 labels, 1,600 sites, 283 differences and 361 positive images with no intersection.
The seventh-turn and heading checks passed. The existing check_atlas_onsets.py also passed
with (501869307, 501869308, 501869324) and (126542106, 126542107, 126542108).
Same uv command with the script name replaced. No upstream Lean build.

### 2026-12-25 12:30 (+1300) · 1702048 · decision

Close the literature and regression update here. Verification on this branch used
`uv sync --frozen` (Python 3.12.11), both amended notebooks executed in memory with
`nbclient.NotebookClient` from each experiment directory, and `cargo test --release --locked -j 3`
(rustc 1.99.1, PROPTEST_RNG_SEED=20261225, RAYON_NUM_THREADS=2, RUST_TEST_THREADS=2).
Both notebooks and the release suite passed. Only markdown cells were appended.
Atlas validation, experiment rendering and the strict Jekyll build with base URL
`/turmite-autoresearch` passed. The site checker passed. Two unrelated source references
remain unavailable in the tiled-grid and kappa-rule-space pages. No new sweep or fit.
The individual CLI replay of the nested stride-18-exception certificate printed
`P104 position=87518 pose=87519` with the README command. The Git blobs for
fixtures/seed.json and fixtures/samples.json match the pinned upstream inputs exactly.

### 2026-12-29 06:50 (+1300) · ac0e793 · intent

Take the second of the two optional follow-ups under Current focus in
notes/ACTIVE.md. Can a finite list of exceptional reads certify all colours
from a fixed checkpoint? Keep to the existing transfer and controls, with no
census, reserved starts or confirmation. Inspect the previous definitions and
receipts before registering a separate test. No runs yet.

### 2026-12-29 06:52 (+1300) · b572382 · decision

Pruning index at b57238262f8128e2b80f03a9d81a8bd6370bbee1, files and
membership predicates reviewed. Ran `rg -il 'RRLLRRLLLRLR|colour.exact|exact footprint|highway persistence|phase.dependent exception' notes/pruning-index/entries`
(no matches), then added `|\bRLRL\b|\bRL\b` for controls.
NR-20261022-additive-laws-order-blind concerns additive invariants,
NR-20261028-wall-vs-memory-bounded-random-fresh-compact concerns random
fresh turns (timing amendment only). Neither covers exact deterministic
reads. Run all listed cases, exclude none. No family pruning.

Freeze the RL and RLRL calibration and single-case replay in the README.
Six known mismatches are regression targets. The new test is completeness
including multiplicity and distant edits, with a verifier independent of
the generator. The old transfer result stands. No execution yet.

### 2026-12-29 06:55 (+1300) · 29743c3 · observation

Registration committed at 3efeb2b before code. Fresh target on a second
drive because checkout storage is tight. cargo build --release --locked
-j 2 --example highway_decider_dump succeeded, rustc 1.99.1, SHA-256
3135d1ad423d310e5610d0e1ac164e2e878938d68577cb86f91785453bb2bfa3.
The generator ranks visits within each coset of the drift. Verification
uses the earlier threshold code on an ideal board. No data run yet.

### 2026-12-29 06:56 (+1300) · b4bf7e3 · observation

Ran check_exceptions.py with uv run --frozen at 17:55:53 UTC 28 Dec
(06:55:53 local 29 Dec), after registration and code commits. Exit 0.
Ke RL had no substitutions. Its literal lift to four colours had 11.
All 40 single edits matched 32 periods of plain replay and a strict
tail, including 34 sites with multiple visits. The distant +2 edit
produced five extra reads, three in the preceding period. Parity
change refused. Both archival dump hashes matched. The six expected
triples were the whole list, ten forgeries refused, 97 periods matched
through the full K=100 board and strict tail. Copied the new JSON and
provenance to results/exceptions without changing the old receipts.
Unrelated fixed-exit work appears in the status capture.

### 2026-12-29 06:56 (+1300) · b4bf7e3 · interpretation

Last mismatch 33 × 118 + 94 = 3988. The read there differs from
its successor at lag 118, so the exact P-periodic suffix begins at
38953574 + 3989 = 38957563. This is conditional on the specified
checkpoint. T2 still failed. No reason to exclude a family or launch
a census.

### 2026-12-29 06:58 (+1300) · 5158826 · observation

cargo test --release --locked -j 2 passed (PROPTEST_RNG_SEED=20261229,
RAYON_NUM_THREADS=2, RUST_TEST_THREADS=2). Updated the notebook builder
and appended three cells to the saved notebook. A local execution helper
initially passed JSON line arrays to nbclient and failed before the first
cell. Loading via nbformat.reads fixed it. The whole notebook executed
in a clean kernel under uv run --frozen with nbclient from repo root.
Retained old cell metadata and outputs. New cell reproduced the committed
JSON hash, substitutions and time 38957563.

### 2026-12-29 07:02 (+1300) · 5158826 · decision

Close the registered follow-up here. Updated ACTIVE, the persistence
note, notebook, homepage and the post “Five reads of one square”.
Under Ubuntu with the blog README environment and base URL
/turmite-autoresearch, atlas.py --check and experiments.py (uv run
--frozen --only-group blog) passed. The two old missing source references
remain in the tiled-grid and kappa-rule-space records. Production
Jekyll with --strict_front_matter built successfully and scripts/check.rb
passed. Checked the rendered post and notebook section. No census,
reserved inputs, confirmation or new pruning signature.

### 2026-12-29 11:35 (+1300) · 1533c44 · intent

The user requests registration and execution of the comparison in
notes/ACTIVE.md. First establish the archived population and a feasible
exact per-K comparison from the documentation and existing code. No
census data opened or run in this session yet. Keep all starts and
stopping conditions explicit, report gaps and distinguish pose from
strict colour and finite exceptions. No reserved starts.

### 2026-12-29 11:36 (+1300) · 1533c44 · decision

Pruning preflight at 1533c445f0ad9df7df4472f76e591773f5267311.
Read notes/pruning-index/README.md, listed entries and checked titles and
membership predicates, including the two new driven-square exclusions.
`rg -il 'RRLLRRLLLRLR|colour.exact|exact footprint|strip refusal|highway persistence|confirmed_v2|confirmed_1B|translated.cycler|census highway' notes/pruning-index/entries`
gave no matches, hence no candidate IDs. The broad bounded-passage and
positive-speed exclusions concern nonperiodic escapes. The additive-law,
forced-row, growth and forecast tests do not address persistence from
these specific boards. Run every confirmed_v2 highway in the archived
decider frame, no equivalence or outcome filter. The unconfirmed rows,
separate 1B and later panels are outside that frame.

Register the comparison before opening the CSVs. The panel is the 571
archived decider rules. Include K=0 to expose heading mismatches and K=1
to avoid saturation at K=3. The earlier README already gives coarse
acceptance counts. Exclude the known transfer only from P1 and P2.
Require per-K scans, oracle agreement and a proof back from the first
successful rectangle.

### 2026-12-29 11:36:55 (+1300) · c62d62b · observation

Registration committed 11:36:39 NZDT before reading the CSVs. Get-FileHash
matches the original confirmed_v2 SHA-256. Import-Csv, Group-Object and
Measure-Object give 571 true and five false rows, maximum P 4970.
Total onset work 3,044,959,172 steps. No replay yet. Use a fresh target
on F: given just over 1 GB free in the checkout. No competing sweeps seen.

### 2026-12-29 11:38 (+1300) · c62d62b · decision

Fresh CARGO_TARGET_DIR on F:, cargo build --release --locked -j 2
--example highway_decider_dump exited 0, binary SHA-256
c2cde8d60b652b2dddc8487d7d8be0fb59c50fa5ef8613727553943d2be42e7a.
The driver uses separate coset generation and comparison with the
strip-certified suffix. It validates each saved transition against
the next dump and the archived one-period oracle. Method B uses the
local first word, so a turn-preserving substitution in that period
still precludes strict repetition. No new trajectory has run yet.

### 2026-12-29 11:40 (+1300) · 6f75925 · observation

Started 11:39:15 NZDT with no cached markers. RL/RLRL and edit controls
passed. Known transfer passed at 11:39:50. The per-period scan gives
K=0 for positions, 1 for pose, 37 for strict colour and 38 for rectangle.
This changes the comparison origin, preserving the pilot's 38−3 gain.
Proceeding automatically under the registered gates. Full commands
in the README, logs under scratch/census pending completion.

### 2026-12-29 11:42:49 (+1300) · 6f75925 · observation

Driver finished 11:42:41, exit 0. All 571 rules, 2324 tested checkpoints,
587 Method B checks, no disagreements. All position K=0, all pose K=1.
At K=1, 53 rectangle refusals, 49 strict and four with exceptions.
P1 and P2 held on the other 570 (52 winners, 49 strict at first pose).
Inspected paired.csv, strata.csv, exceptions.csv and grouped rules by
the four first K columns. RLRLLLRLL, RRLLRRRLRLL and RRRRRLLRLLRL
have one exception each. The old transfer contributes six reads but
36 of the 39 pose-only refusal checkpoints. Separate rules from pairs.
No added runs or exclusions.

### 2026-12-29 11:43 (+1300) · 6f75925 · observation

Reassembled manifest and outputs with census.manifest and census.publish
in a temporary directory from the ordered 571 .done records, asserting
each file is byte-identical to the driver output. Copied that output
unchanged to results/census. This tests checkpoint aggregation without
repeating the simulations. The three old K=3 refusals pass first at
4, 7 and 38. All four exception rules read every colour, but so do 351
others. Total 49 of 355 full and 4 of 216 partial gain a pose certificate.
The release suite passed 237 tests with PROPTEST_RNG_SEED=20261229,
RAYON_NUM_THREADS=2, RUST_TEST_THREADS=2, cargo test --release --locked -j 2.

### 2026-12-29 11:44 (+1300) · a290612 · observation

Added the census section to build_notebook.py and the saved notebook.
Executed top to bottom with nbclient in a clean kernel under uv run
--frozen. The hash, onset, per-K monotonicity, exception, denominator
and paired-count checks passed. Counts in the notebook agree with
the tables. K=0's missing heading lasts just one move, by the unit
step geometry once all translated positions agree.

### 2026-12-29 11:48 (+1300) · a290612 · observation

Ubuntu atlas check and generation, experiment rendering and strict
production Jekyll build with /turmite-autoresearch passed. Site checker
verified 365 HTML pages, 128 redirects. The two previous unrelated
unavailable sources remain in tiled-grid and kappa-rule-space.
Inspection showed that stdout split the count 571 from the rest of the
line into a separate output block. Re-executed the notebook with
nbclient coalesce_streams=True. All checks passed again. No measurement
changed. Added the local visit-rank constraint and open question to Q24.

### 2026-12-29 11:48:44 (+1300) · a290612 · decision

Compared the final notebook HTML in memory with the notebook included
in the checked build using the basic nbconvert exporter. Text and links
match, and the count now renders in one block. Close the registered
comparison. Both predictions held. No negative family signature or
additional panel is justified. The four full-alphabet examples motivate
the open question in ACTIVE and Q24, without a new registration.
