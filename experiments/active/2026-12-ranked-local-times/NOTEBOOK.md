# Lab notebook: ranked departure counts across area doublings

Append-only. Newest entry last.

### 2026-12-30 08:53:22+13:00 · 6c0d87c9 · intent

Session start, before the first experiment command. Registered a test of the
29 December local-time bounds, with competing hypotheses about hotspots and
abandonment of the old interior. No implementation or measurement yet.

### 2026-12-30 08:53:22+13:00 · 6c0d87c9 · decision

- Index revision and search commands: `6c0d87c942c51828ff31647ab75e5a8447cfa66f`; listed all 38 entries and inspected titles and membership predicates. Query: `rg -l -i -e 'RLLLLRLLRLRL|RLLLRRLRRRLR|RLLRRLLLLLLL|RLRLLLLLLRLR|RLRLRLLL|RLRLRRL|RRLLR|ranked|local.time|departure counts|rotor|20261230' notes/pruning-index/entries`. A broader query adding `RL$` was discarded because it matched short substrings broadly. No hits for `20261230` in experiments, notes or blog.
- Candidate signature IDs: NR-20261025-kappa-exposure-classes-exposed-edge,NR-20261026-wall-vs-memory-no-wall-porous,NR-20261028-excursion-score-compact-d-calibrators,NR-20261218-interior-area-spread,NR-20261224-contour-traffic,NR-20261224-depth-shuffle,NR-20261224-fixed-exit-direction,NR-20261224-fixed-exit-disk,NR-20261224-later-phase,NR-20261224-profile-forecast,NR-20261224-shallow-score,NR-20261225-boundary-counts,NR-20261225-driven-rows,NR-20261225-first-contact,NR-20261225-high-frequency-stays,NR-20261225-phase-one,NR-20261225-rrllr-local-matching,NR-20261225-shift-crossings,NR-20261228-colour-gain,NR-20261228-driven-crossing-excess,NR-20261228-early-miss,NR-20261228-lr-deadline,NR-20261228-repeated-misses,NR-20261229-driven-layer-excess,NR-20261229-lr-crossing.
- Scope comparison: these records concern boundary exposure, perturbed fresh-ground turns, excursion scores, interior-area spread, fixed-exit forecasts and writes, or RRLLR crossing bounds. Their membership is limited to specified panels or driven constructions. None measures ranked departures across area-doubling intervals. The seeds here are new. RL is a blank-start highway control; no blanket exclusion of RL was found.
- Decision: run all specs; skip none; reopen none.
- Run spec and exclusions: [specs.csv](specs.csv). Included: six previously studied fixed-exit rules, with fresh radius-two patches, and controls. Excluded before any run: the six fresh rules and seeds reserved by open PR #57, and other reserved confirmation cohorts. These exclusions protect reserved inputs; they are not pruning-index exclusions.
- Compute/stopping budget: 50 runs, at most 2^29 steps each, four worker threads; stop at 262,144 discovered cells or the cap. Target runs only after every calibration gate passes. No replacements, no extension or tuning after seeing target data. Stop after scoring this single panel.

### 2026-12-30 08:53:22+13:00 · 6c0d87c9 · assumption

Visited area counts every cell on its first arrival, including initially coloured
patch cells. Departures are reads. Compare per-cell counts with an independent
reference reconstruction. Status: untested.

### 2026-12-30 08:55:09 (+1300) · 89b488f3 · intent

Registration was pushed as 89b488f3. Implemented the tiled sampler, reference
comparisons and analysis driver. Committing implementation before oracle tests
and calibration. Pruning revision and decision remain those recorded above.

### 2026-12-30 08:56:00 (+1300) · f838e5da · deviation

The first oracle log (oracle-1) failed: the initial-band condition also fired
when the ant remained at the starting area after beginning the band. Fixed it
to apply only before the first band. No calibration or target run had started.
Two earlier driver invocations failed before execution because of script
metadata; the driver now uses the locked project dependencies.

### 2026-12-30 08:56:05 (+1300) · 89c0f9a3 · observation

oracle-2 passed all four tests: ant and control trajectories match the sparse
references step for step, departure maps reconstruct the same statistics,
synthetic profiles and capped-run retention pass. Starting control calibration.

### 2026-12-30 08:56:19 (+1300) · 19755cc6 · observation

calibration-1: all six rotor and six random-walk runs completed. Gate passed:
results/calibration_gate.txt. Rotor effective area exponent was 0.712764
(between-seed SD 0.01461), bias +0.046097 from 2/3; see calibration_verdicts.csv.
Rotor normalized bulk decreased over this finite window but remained within
the registered range. The random walk also passes the one-sided P2 because its
normalized maximum decreases; P2 alone cannot establish cube-root scaling.
No thresholds changed. Added non-functional attributes for coordinates read
only by oracle tests. Proceeding to the frozen target panel.

### 2026-12-30 08:57:18 (+1300) · 2c97845a · observation

target-1 completed all 36 target starts with no censoring. Blank RL completed;
blank RRLLR reached the 2^29 cap at 1,945 cells, before completing the first
band ending at 2,048. Each of P1–P4 passed on exactly five of six target rules.
RLRLRLLL failed P1 and P4. RLLRRLLLLLLL failed P3; its mean-based P1 and P4
passed while, respectively, zero and one of its six individual starts passed.
Three of that rule's starts ended with about half the cells unvisited during
the final band. Retain all starts and the registered verdicts.
Tables generated by uv run --frozen --offline experiments/active/2026-12-ranked-local-times/scripts/tables.py.
Stopping at the registered single panel; only verification replays follow.

### 2026-12-30T08:59:30+13:00 · 682494bf · observation

Fresh single-thread replay reproduced nine runs byte for byte; see results/replay.log.
The skipped replay was the capped descriptive RRLLR control.

### 2026-12-30T08:59:30+13:00 · 682494bf · interpretation

The mixed result favours trying a simple upper envelope, but does not prove one.
RLLRRLLLLLLL shows why future tests should score individual trajectories:
its averaged P1 passed and none of its individual starts passed.
The split into three and three starts was noticed after scoring.

### 2026-12-30T08:59:30+13:00 · 682494bf · decision

Recorded the narrow empirical signature NR-20261230-ranked-local-times.
Updated scientific notes, active index, atlas, reader guide, homepage and blog.
No change to registration, rule family or conditions. Stop after this panel.

### 2026-12-30T08:59:40+13:00 · 682494bf · observation

Full locked release suite: 237 passed, 0 failed. See results/full-tests.log.
The four example-specific oracle tests also passed separately.
