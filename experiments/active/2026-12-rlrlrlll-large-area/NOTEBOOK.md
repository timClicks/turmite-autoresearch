# Lab notebook: RLRLRLLL drift at larger areas

Append-only. Newest entry last.

### 2026-12-31T08:52:42+13:00 · 17547617 · intent

Session start, before the first experiment command. Chose the RLRLRLLL drift question over the per-start RLLRRLLLLLLL prediction question because the former directly tests whether a rule departs from cube-root growth, and yesterday's data already support competing quantitative forecasts. Registered the test; no implementation or measurement yet.

### 2026-12-31T08:52:42+13:00 · 17547617 · decision

- Index revision and search commands: `17547617e488f7d7831a2b47b575991ff7f408a3`; `git rev-parse HEAD`, `rg --files notes/pruning-index/entries` (39 entries; inspected all titles and membership predicates, including the nonstandard cup calibrator), and `rg -n -i -F -e 'RLRLRLLL' -e 'RLRLRRL' -e 'local time' -e 'local-time' -e 'departure counts' -e 'logarithmic correction' -e '20261231' -e 'rotor' notes/pruning-index/entries`. Searches for `20261231` in the working tree and remote branches found no prior use.
- Candidate signature IDs: NR-20261025-kappa-exposure-classes-exposed-edge, NR-20261026-wall-vs-memory-no-wall-porous, NR-20261028-excursion-score-compact-d-calibrators, NR-20261218-interior-area-spread, NR-20261224-contour-traffic, NR-20261224-fixed-exit-direction, NR-20261224-fixed-exit-disk, NR-20261225-phase-one, NR-20261230-ranked-local-times.
- Scope comparison: the first eight concern other objectives (exposure, perturbed turns, excursion calibrators, interior spread, contour or fixed-exit forecasts) and other seeds or walkers. NR-20261230-ranked-local-times covers only the failed predictions on its 30 December seeds and windows up to A=2^17; it permits reopening for different starts and a registered larger horizon. Proved entries concern bounded passages, driven RRLLR squares or specific asymptotic orbit conditions, none of which excludes this panel.
- Decision: run all 28 specs; reopen NR-20261230-ranked-local-times only for this new panel (without changing that record); skip none.
- Run spec and exclusions: [specs.csv](specs.csv). Included: RLRLRLLL and comparator RLRLRRL on fresh radius-two patches, plus rotor and random-walk controls. Excluded: the rules and seeds reserved by open PR #57 (seeds 202612257…) and all other reserved confirmation cohorts. Those exclusions protect reserved inputs and are not pruning-index exclusions.
- Compute/stopping budget: 28 runs, four worker threads, cap 4,000,000,000 steps per run; stop on discovering 2^22 cells or at the cap. Expected cost from the previous run's throughput is a few minutes. No replacements, extensions or tuning after seeing target data. Stop after scoring this single panel; any further run needs a new registration. If any oracle or calibration gate fails, stop before target data.

### 2026-12-31T08:52:42+13:00 · 17547617 · assumption

Extending the previous sampler to larger areas does not change its accounting. Per-cell departure counts fit in u32 because the run cap is below 2^32. Check with oracle tests and by asserting durations. Status: untested.

### 2026-12-31T08:54:01+13:00 · 972294d9 · intent

Registration was committed and pushed as 972294d9 at 08:52:52 NZDT. Moved the
experiment to active and implemented the sampler and analysis. The driver uses
full-precision versions of the frozen coefficients; the descriptive correction
coefficients in the registration were rounded to seven decimal places.
No change to pruning scope. Committing implementation before oracle checks.

### 2026-12-31T08:54:07+13:00 · 17e58d82 · observation

oracle-1 passed: four Rust reference/synthetic tests and all analytic slope and forecast fixtures passed. See results/oracle-1.log. Starting control calibration.

### 2026-12-31T08:54:13+13:00 · 905662b7 · deviation

An accidental second oracle invocation (oracle-2) ran after committing the first. Both logs are retained. No calibration or target measurement was involved.

### 2026-12-31T08:54:33+13:00 · ab9af33b · observation

calibration-1: all six rotor and six random-walk runs completed; gate PASS. Late G slopes: rotor -0.02363 (individual SD 0.01098), random walk -0.44367 (individual SD 0.04032). Rotor effective area exponent 0.68074, bias +0.01408 from 2/3 (between-seed SD 0.00488). No thresholds changed. Committing calibration before the frozen target panel.

### 2026-12-31T08:56:33+13:00 · e73784c2 · observation

target-1 completed all 16 ant starts without censoring, in 105 seconds wall time
(about 7 CPU minutes). P1, P3 and P4 passed; P2 failed. RLRLRLLL late G slope
was -0.0535, with 95% bootstrap interval [-0.0731, -0.0327], crossing the
flattened/slowing boundary. Forecast errors: flat 0.0493, log 0.0671,
correction 0.0756, power 0.1577. The fresh cohort was already above the previous
cohort at k=17 (0.257 versus 0.2366). Retain all registered verdicts.
The normalized maximum declined faster than total duration (late U0 slope
-0.1577). Forecast errors are defined for RLRLRLLL only; the same columns
computed for other walkers are not meaningful comparisons.
Stopping at the registered panel; only verification follows.

### 2026-12-31T08:58:04+13:00 · 4917daeb · observation

Tables generated with scripts/tables.py. Fresh single-thread replay reproduced
one start of each of the four walkers byte for byte; see results/replay.log.

### 2026-12-31T08:58:04+13:00 · 4917daeb · interpretation

The decline slowed, but the inverse-log forecast was not supported. The fresh
cohort's higher level at the start of the late window contributed to the absolute
errors; the fitted slope itself was also between the flat and inverse-log values.
The faster decline of the normalized maximum is a post hoc clue only.

### 2026-12-31T08:58:04+13:00 · 4917daeb · decision

Recorded the narrow empirical signature NR-20261231-rlrlrlll-log-forecast.
Updated scientific notes, active index, atlas, reader guide, homepage and blog.
No change to registration, rule family or conditions. Stop after this panel.

### 2026-12-31T09:00:05+13:00 · 6a364591 · observation

Shared notebook executed from a clean kernel. Full locked release suite: 237 passed,
0 failed (results/full-tests.log). Recomputing both analyses from per-run files
gave identical aggregate files. Session finished.
