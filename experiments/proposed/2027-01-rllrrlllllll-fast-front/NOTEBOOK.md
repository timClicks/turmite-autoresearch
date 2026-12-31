# Lab notebook: RLLRRLLLLLLL fast front

Append-only. Newest entry last.

### 2027-01-01T08:55:11+13:00 · 8aaefa04 · intent

Session start for this experiment, before its first command. Chose RLLRRLLLLLLL's abrupt switch between mixed and compact fast growth because the same rule shows two growth regimes, and the 30 December study left a per-start prediction open. Registered the test; no implementation or measurement yet.

### 2027-01-01T08:55:11+13:00 · 8aaefa04 · decision

- Index revision and search commands: `8aaefa04fc0117e5cde8f42054b0b6cfd5808ab9`; `git rev-parse HEAD`, `rg --files notes/pruning-index/entries` (40 entries; inspected all titles and broader membership predicates), and `rg -l -i -F -e 'RLLRRLLLLLLL' -e 'RLRLRRL' -e 'crystallisation' -e 'crystallization' -e 'two-write' -e 'switching' -e 'colour pattern' -e 'departure counts' -e 'rotor' -e '20270101' -e 'filler' notes/pruning-index/entries`. Searches of the working tree and local and remote git branches for `20270101` found no prior use.
- Candidate signature IDs: NR-20261025-crawler-window-single-letter, NR-20261025-kappa-exposure-classes-exposed-edge, NR-20261026-wall-vs-memory-no-wall-porous, NR-20261028-excursion-score-compact-d-calibrators, NR-20261028-wall-vs-memory-bounded-random-fresh-compact, NR-20261218-bounded-passage-delays, NR-20261218-interior-area-spread, NR-20261224-contour-traffic, NR-20261224-fixed-exit-direction, NR-20261224-fixed-exit-disk, NR-20261225-phase-one, NR-20261230-ranked-local-times, NR-20261231-rlrlrlll-log-forecast.
- Scope comparison: wall-vs-memory entries concern perturbed or randomised fresh-ground turns on other rules; the crawler, exposure, interior-spread and contour records concern other boundary or edge-birth observables; the excursion-calibrator record concerns a different instrument. The fixed-exit and phase-one records concern other cohorts and depth or exit forecasts. NR-20261218-bounded-passage-delays is a proved exclusion only for a specific bounded passage construction. NR-20261231-rlrlrlll-log-forecast concerns only RLRLRLLL. NR-20261230-ranked-local-times covers the failed 30 December predictions on earlier seeds through A=2^17, and its discriminating next test asks for a fresh per-start prediction.
- Decision: run all 36 baseline specs and the prescribed intervention branches; reopen NR-20261230-ranked-local-times only for this new question, fresh seeds and instrument (without changing that record); skip none.
- Run spec and exclusions: [specs.csv](specs.csv). Included: RLLRRLLLLLLL with its paired intervention branches, comparator RLRLRRL, and rotor and random-walk controls. Excluded: the rules and seeds reserved by open PR #57 (seeds 202612257…) and all other reserved confirmation cohorts. These exclusions protect reserved inputs and are not pruning-index exclusions.
- Compute/stopping budget: 36 baseline executions and at most 32 intervention executions, four worker threads, cap 1,000,000,000 steps per execution (including the replayed prefix of an intervention). Stop at 2^19 discovered cells or the cap. Yesterday's throughput suggests a few minutes. No replacements, extensions or tuning after seeing target data. Stop after scoring this single panel; any further run needs a new registration. If any oracle or calibration gate fails, stop before target data.

### 2027-01-01T08:55:11+13:00 · 8aaefa04 · assumption

Replaying a deterministic baseline and applying one colour edit gives a paired intervention with an identical prefix. Check against the reference ant and with an unedited branch. Status: untested.
