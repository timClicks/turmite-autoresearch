# Does RLLRRLLLLLLL crystallise into a compact two-write front?

## Question and registered prediction

Registered 2027-01-01T08:55:11+13:00, starting git revision `8aaefa04fc0117e5cde8f42054b0b6cfd5808ab9`. Drafted before committing; to be committed and pushed before implementation and measurement. Not run on data before registration. Commit and first-execution times are recorded separately in git and provenance logs.

The [30 December study](../../../active/2026-12-ranked-local-times/README.md#completed-study--30-december-2026) found, post hoc, that three of six RLLRRLLLLLLL starts abruptly stopped revisiting old cells and crossed into a compact regime using about two to four steps per new cell, while the other three kept revisiting. The [31 December study](../../../active/2026-12-rlrlrlll-large-area/README.md#completed-study--31-december-2026) followed RLRLRLLL and left this per-start question open. One rule showing both behaviours is a direct test of what is needed for cube-root growth.

**Mechanism, H-crystal.** The fast mode is an outward-moving front that writes each newly discovered cell twice and lays down a spatially repetitive colour field. The field guides the front, so once the ant enters this mode it usually stays there, and a small defect is repaired by the surrounding ordered field. The mixed mode maintains cube-root growth by repeatedly rewriting the interior. The switch can occur at widely different areas, so an early colour field should predict the eventual mode less well than observing the switch itself.
**Competing explanations.** The fast mode may be intermittent (the ant returns to the interior); it may be a highway that escapes along a line; it may use more than two writes or leave a disordered field; or a single defect may destroy it and restore mixed growth. Alternatively, the colour field at an early area may already determine which starts later switch.

**Definitions.** As before, τ(A) is the first arrival at the A-th distinct cell. Record bands [τ(A), τ(2A)) for A=2^k, k=10, …, 18; stop at 2^19 cells. S = [τ(2A)−τ(A)]/A; G = S/√A; O = mean departures of the first A/4 cells divided by the mean over all 2A cells; Z = fraction of the 2A cells with no departure; N = fraction of departures made from cells discovered during the band; box = larger bounding-box side divided by √(2A).
A band is **compact-fast** (F) if S ≤ 4, Z ≥ 0.30 and box ≤ 1.25. Random walks can also satisfy the first two conditions, which is why compactness is included.
At the end of each band, V2 is the fraction of the A cells discovered during that band that had exactly two departures in the band. On the same A cells, for each shift (dx,dy) in {(1,0), (2,0), (3,0), (0,1), (0,2), (0,3), (1,1), (1,−1), (2,1), (2,−1), (1,2), (1,−2)}, count pairs whose other cell (x+dx, y+dy) has been discovered by the snapshot. Q is the maximum, over shifts with at least one pair, of the fraction of pairs with equal colours. The two largest colour fractions among these A cells, and the shift attaining Q, are descriptive.

**Starts.** RLLRRLLLLLLL: PatchedAnt, radius 2, seeds 20270101201..20270101216. Comparator RLRLRRL, same patch type, seeds 20270101301..20270101308; this comparator stayed mostly mixed previously. Origin facing north, no noise. Calibration: rotor and simple random walk, seeds 20270101101..20270101106.
Before registration, `uv run --frozen --offline experiments/_lib/lawmod.py RLLRRLLLLLLL RLRLRRL --family F2` found zero free dimension for both rules; the additive modular laws do not imply any prediction below.

**Paired interventions, RLLRRLLLLLLL only.** A defect changes the colour of the cell under the ant, before its next step, so that the next turn reverses: if the current turn is R set colour 1 (L); if it is L set colour 0 (R). Position and heading are unchanged. Each branch replays its baseline from the start, applies one defect, and continues to the same horizon.
- **Fast-defect branch:** apply the defect at the end of the first F band, if that band has k ≤ 16.
- **Mixed-defect branch:** apply the defect at the end of band k=12 (8,192 cells), if none of bands k=10..12 is F.

**Predictions**, for baseline RLLRRLLLLLLL unless stated otherwise:
- **P1, persistent abandonment:** at least four starts enter F by k=17; at least 90% of all F bands in k=10..17 are immediately followed by an F band; and at least 90% of established F bands have O ≤ 0.10. An established F band is any F band after the first F band of that start.
- **P2, two-write ordered front:** at least 80% of established F bands satisfy all three: V2 ≥ 0.70, N ≥ 0.80 and Q ≥ 0.50.
- **P3, specificity:** at most one of eight RLRLRRL starts enters F in any recorded band, and the fraction of RLLRRLLLLLLL starts that enter F is strictly larger.
- **P4, observing the switch predicts better than early colours:** predict whether the final band k=18 is F. Early predictor E, using data through the end of k=11 (4,096 cells), predicts F if band 10 or 11 is F or Q at that snapshot is ≥ 0.50. Later predictor L predicts F if any band k=10..15 (through 65,536 cells) is F. L has strictly higher balanced accuracy (mean of sensitivity and specificity) than E, and L makes at most one false-positive prediction.
- **P5, self-healing front:** at least two thirds of eligible fast-defect branches end with F in k=18, and the fraction of fast-defect branches ending in F exceeds the fraction of mixed-defect branches ending in F.

Each prediction is scored pass or fail independently. If fewer than 14 of 16 RLLRRLLLLLLL baselines, or fewer than seven of eight comparator starts, complete, predictions requiring that rule are inconclusive. Score only complete baseline starts for P1–P4. P1 and P2 are inconclusive if there are no eligible F bands; P4 is inconclusive if final outcomes contain only one class. For P5, require at least three eligible starts in each branch type, and at least 80% of that type's branches and their baselines complete; score completed branch/baseline pairs, otherwise inconclusive. Retain every capped or partial execution. Pooled bands are dependent; also report per-start results.

Report every start, counts with Wilson 95% intervals, and between-start sample SDs for S, G, O, V2, N, Q and box at each band (descriptively also separated by F status). Bootstrap whole RLLRRLLLLLLL starts 4,000 times with NumPy `default_rng(20270101)` for percentile 95% intervals of the P1 persistence fraction, the P2 fraction and the P4 balanced-accuracy difference, omitting undefined resamples and reporting their count. These intervals do not change the point-estimate verdicts.

**Gates, in order.**
1. Oracle: the fast tiled walker matches reference ant, rotor and random-walk implementations step by step on small cases, including an edited ant cell, and independent reconstruction gives identical band statistics; synthetic profiles and capped runs behave as expected. An unedited branch reproduces the baseline. Use PROPTEST_RNG_SEED=20270101.
2. Analytic calibration: synthetic F and non-F bands are classified as expected, including each threshold boundary; synthetic colour fields give the expected V2 and Q.
3. Walker calibration: all six rotor and six random-walk runs complete. Neither control has any F band in k=12..18. Rotor late G slope (OLS of log2 equal-start mean G against k over k=12..18) ∈ [−0.15, 0.10]; random-walk late G slope ≤ −0.30; random-walk mean box at k=18 > 1.25.
Report the effective area exponent log(2^6)/log(τ(2^18)/τ(2^12)) per run, its between-seed SD, and the rotor's bias from 2/3. Early control bands k=10 and 11 are reported but do not gate. If any gate fails, stop. Commit passing calibration before starting target runs.

Finite windows cannot establish or refute asymptotic behaviour. No classification as chaotic, crystallised for all time, or as a highway is claimed.

## Pruning-index preflight

- Index revision and search commands: `8aaefa04fc0117e5cde8f42054b0b6cfd5808ab9`; `git rev-parse HEAD`, `rg --files notes/pruning-index/entries` (40 entries; inspected all titles and broader membership predicates), and `rg -l -i -F -e 'RLLRRLLLLLLL' -e 'RLRLRRL' -e 'crystallisation' -e 'crystallization' -e 'two-write' -e 'switching' -e 'colour pattern' -e 'departure counts' -e 'rotor' -e '20270101' -e 'filler' notes/pruning-index/entries`. Searches of the working tree and local and remote git branches for `20270101` found no prior use.
- Candidate signature IDs: NR-20261025-crawler-window-single-letter, NR-20261025-kappa-exposure-classes-exposed-edge, NR-20261026-wall-vs-memory-no-wall-porous, NR-20261028-excursion-score-compact-d-calibrators, NR-20261028-wall-vs-memory-bounded-random-fresh-compact, NR-20261218-bounded-passage-delays, NR-20261218-interior-area-spread, NR-20261224-contour-traffic, NR-20261224-fixed-exit-direction, NR-20261224-fixed-exit-disk, NR-20261225-phase-one, NR-20261230-ranked-local-times, NR-20261231-rlrlrlll-log-forecast.
- Scope comparison: wall-vs-memory entries concern perturbed or randomised fresh-ground turns on other rules; the crawler, exposure, interior-spread and contour records concern other boundary or edge-birth observables; the excursion-calibrator record concerns a different instrument. The fixed-exit and phase-one records concern other cohorts and depth or exit forecasts. NR-20261218-bounded-passage-delays is a proved exclusion only for a specific bounded passage construction. NR-20261231-rlrlrlll-log-forecast concerns only RLRLRLLL. NR-20261230-ranked-local-times covers the failed 30 December predictions on earlier seeds through A=2^17, and its discriminating next test asks for a fresh per-start prediction.
- Decision: run all 36 baseline specs and the prescribed intervention branches; reopen NR-20261230-ranked-local-times only for this new question, fresh seeds and instrument (without changing that record); skip none.
- Run spec and exclusions: [specs.csv](specs.csv). Included: RLLRRLLLLLLL with its paired intervention branches, comparator RLRLRRL, and rotor and random-walk controls. Excluded: the rules and seeds reserved by open PR #57 (seeds 202612257…) and all other reserved confirmation cohorts. These exclusions protect reserved inputs and are not pruning-index exclusions.
- Compute/stopping budget: 36 baseline executions and at most 32 intervention executions, four worker threads, cap 1,000,000,000 steps per execution (including the replayed prefix of an intervention). Stop at 2^19 discovered cells or the cap. Yesterday's throughput suggests a few minutes. No replacements, extensions or tuning after seeing target data. Stop after scoring this single panel; any further run needs a new registration. If any oracle or calibration gate fails, stop before target data.

## Reproduction

Planned: release Rust example `2027-01-rllrrlllllll-fast-front`, based on `examples/2026-12-rlrlrlll-large-area.rs`, adding colour, write-count and intervention measurements; analysis driver `scripts/study.py` run under locked uv. Bands A=2^10 through 2^18; stop at 2^19 cells or 1,000,000,000 steps. Output: `results/`, with per-run checkpoints.

## Results, uncertainty and limitations

Not run.

## Pruning-index outcome and next question

Pending.
