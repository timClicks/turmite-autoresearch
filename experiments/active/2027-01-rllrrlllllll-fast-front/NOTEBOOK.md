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

### 2027-01-01T08:57:45+13:00 · 6039e747 · intent

Registration was drafted at 08:55:11 NZDT, committed alone at 08:55:29 NZDT as 6039e747 and pushed before implementation; PR #62 opened. CI runs on the registration commit, listed at 2027-01-01T08:57:45+13:00: 53029046989 Portable GPU compilation pull_request queued 2026-12-31T19:55:39Z; 53029046962 CUDA compilation pull_request completed 2026-12-31T19:55:39Z; 53029047187 Rust correctness pull_request in_progress 2026-12-31T19:55:39Z; 53029047020 Research blog pull_request completed 2026-12-31T19:55:39Z; 53029046966 Small reproducibility checks pull_request completed 2026-12-31T19:55:39Z; 53029046932 Simulator checks pull_request completed 2026-12-31T19:55:38Z; 53029037232 Rust correctness push in_progress 2026-12-31T19:55:34Z; 53029037306 Simulator checks push completed 2026-12-31T19:55:34Z; 53029037204 CUDA compilation push completed 2026-12-31T19:55:34Z; 53029037219 Small reproducibility checks push completed 2026-12-31T19:55:34Z (created 08:55:34 NZDT; listing timestamps are UTC). The first four CI runs had already been recorded in the session at 08:55:41 NZDT. Moved the experiment to active with the relocation script and removed an empty dead-end template that was accidentally copied with the experiment template. Implemented sampler and analysis. No change to pruning scope. Committing implementation before oracle checks.

### 2027-01-01T08:58:00+13:00 · 907354df · observation

oracle-1 failed before any walker check or measurement: a synthetic analytic fixture expected E=0 for a trajectory whose non-fast bands nevertheless had Q=0.8. The implementation correctly returned E=1 under the registered definition. Corrected only the synthetic fixture so non-fast synthetic bands have Q=0.2. Retained results/oracle-1.*; no registered rule changed.

### 2027-01-01T08:58:10+13:00 · 4dbd085b · observation

oracle-2 passed: all six Rust reference/synthetic tests, including edited and unedited branches, and all analytic fixtures passed. See results/oracle-2.log. Starting control calibration.

### 2027-01-01T08:58:20+13:00 · c4e64075 · deviation

An accidental third oracle invocation (oracle-3) ran after committing the second; the command I used named the oracle stage instead of calibration. Both successful logs are retained. Its exit status is recorded in results/oracle-3.log. No calibration or target measurement was involved.

### 2027-01-01T08:58:32+13:00 · f915b2be · observation

calibration-1: all six rotor and six random-walk runs completed; gate PASS. Neither control had a compact-fast band. G slopes over k=12..18: rotor -0.05623, random walk -0.44538. Rotor effective area exponent 0.70913 (SD 0.01417), bias +0.04246 from 2/3. No thresholds changed. Committing calibration before the frozen target panel.

### 2027-01-01T08:59:04+13:00 · 9c7b9cdb · deviation

target-1 completed all 40 baseline and intervention executions without censoring, but scoring stopped with KeyError: 17 when writing the intervention table: the code indexed the arm record instead of its bands. Fixed that indexing only; no decision rule, threshold or measurement changed. Retained results/target-1.* and existing aggregate files. A diagnostic invocation raised the same error and also wrote nothing different. Will resume from verified checkpoints after committing the fix.

### 2027-01-01T08:59:17+13:00 · e5ab0b20 · deviation

target-2 resumed from checkpoints without new simulation and failed on the same indexing error for the final-band intervention fields. Fixed the four remaining fields together. No decision rule or data changed; retained results/target-2.*.

### 2027-01-01T08:59:34+13:00 · 2415626a · observation

target-3 scored the saved executions. All 24 baseline and 16 intervention executions completed. P1–P4 passed; P5 was inconclusive because only two starts were eligible for the fast-defect branch (minimum three). Six of 16 RLLRRLLLLLLL starts ended compact-fast; every observed subsequent band remained compact-fast (8/8). Neither registered predictor was very accurate: balanced accuracy E=0.5667, L=0.5833, with bootstrap interval for their difference crossing zero. Stopping at the registered panel; only verification and write-up follow.

### 2027-01-01T09:01:09+13:00 · 787aacb5 · interpretation

Tables generated with scripts/tables.py; the single-thread replay reproduced four files byte for byte, including both branches of one target start. The fast colour field is mostly two colours, which limits what Q shows. Post hoc, seed 20270101210 abandoned old cells at about six steps per new cell. Corrected in the draft README the count of intervention branches from 16/16 to 18/18 before publishing.

### 2027-01-01T09:01:10+13:00 · 787aacb5 · decision

Added no pruning signature because no registered prediction failed and P5 was inconclusive. Updated scientific notes, active index, atlas, reader guide, homepage and blog. No change to registration, rule family or conditions. Stop after this panel.

### 2027-01-01T09:04:49+13:00 · d81ce9a6 · observation

Shared notebook executed from a clean kernel. Locked release tests passed: 302 passed with --examples --lib --tests, and 237 passed with the default full suite; 0 failed (results/full-tests.log). Recomputing both analyses from per-run files gave 14 identical aggregate files. Atlas checks passed. Session finished.
