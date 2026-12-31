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

## Completed study · 1 January 2027

The sections above preserve the registration and its original placeholders. Drafted at 2027-01-01T08:55:11+13:00; committed at 08:55:29 NZDT in `6039e747` and pushed before implementation. CI run IDs for that commit were recorded before checks (see NOTEBOOK.md). First oracle attempt 08:57:55 NZDT; first calibration 08:58:26 NZDT; first target execution 08:58:38 NZDT, after calibration was committed in `9c7b9cdb`.
Deviations, all retained: oracle-1 stopped on an incorrect synthetic fixture, which was corrected without changing any registered rule; oracle-3 was an accidental repetition; target-1 measured every execution but stopped while writing the intervention table because of an indexing error; target-2 hit the remaining instances of the same error. target-3 scored the saved checkpoints. No registered decision rule changed.

### Reproduction commands

From the repository root, with Rust, Python 3.12+ and the locked environments. If local storage requires it, set `UV_PROJECT_ENVIRONMENT` and `UV_LINK_MODE`.

~~~sh
P=experiments/active/2027-01-rllrrlllllll-fast-front
uv run --frozen --offline "$P/scripts/study.py" oracle
uv run --frozen --offline "$P/scripts/study.py" calibration
uv run --frozen --offline "$P/scripts/study.py" target
uv run --frozen --offline "$P/scripts/tables.py"
uv run --frozen --offline "$P/scripts/replay.py"
uv run --frozen --offline "$P/scripts/notebook.py"
~~~

Inputs: [specs.csv](specs.csv), SHA-256 `1e4ffd3129dba31ec72b824880e3e05520cae5d323c0c6ce2fc27997fc71ec10`. Sampler: [examples/2027-01-rllrrlllllll-fast-front.rs](../../../examples/2027-01-rllrrlllllll-fast-front.rs). Four rayon workers; bands A=2^10 through 2^18; stop at 2^19 cells or 1,000,000,000 steps per execution. Commands, commits, source and binary hashes, UTC times and git status are in `results/*.provenance.txt` and `results/*.log`. Per-start files contain the baseline and each eligible intervention branch; `.done` markers permit resumption. For a completely fresh reproduction use a fresh checkout with result files absent.

### Observed results

All 16/16 RLLRRLLLLLLL baselines, 8/8 RLRLRRL baselines and 18/18 intervention branches completed, with no censoring. **P1, P2, P3 and P4 passed; P5 was inconclusive.** Evidence: [predictions](https://github.com/timClicks/turmite-autoresearch/blob/787aacb5b6eb1f1c82d6ddae9f2febc5bb4f207d/experiments/active/2027-01-rllrrlllllll-fast-front/results/target_predictions.csv), [measurements](https://github.com/timClicks/turmite-autoresearch/blob/787aacb5b6eb1f1c82d6ddae9f2febc5bb4f207d/experiments/active/2027-01-rllrrlllllll-fast-front/results/target_measurements.csv), [bootstrap intervals](https://github.com/timClicks/turmite-autoresearch/blob/787aacb5b6eb1f1c82d6ddae9f2febc5bb4f207d/experiments/active/2027-01-rllrrlllllll-fast-front/results/target_bootstrap.csv), [individual bands](https://github.com/timClicks/turmite-autoresearch/blob/787aacb5b6eb1f1c82d6ddae9f2febc5bb4f207d/experiments/active/2027-01-rllrrlllllll-fast-front/results/target_bands.csv), [interventions](https://github.com/timClicks/turmite-autoresearch/blob/787aacb5b6eb1f1c82d6ddae9f2febc5bb4f207d/experiments/active/2027-01-rllrrlllllll-fast-front/results/target_interventions.csv). Generated by `scripts/tables.py` into [tables.md](results/tables.md).

- **P1 passed:** four starts entered F by k=17, exactly the registered minimum; two more entered in the final band k=18. Thus 6/16 ended in F (Wilson 95% interval [0.185, 0.614]). All 8/8 F bands with a following observed band were followed by another F band (bootstrap 95% interval [1, 1]); the oldest cells had O ≤ 0.10 in 8/8 established F bands, and in fact O=0 in each. These eight bands come from only four starts.
- **P2 passed:** 7/8 established F bands (0.875) met all three conditions V2 ≥ 0.70, N ≥ 0.80 and Q ≥ 0.50. The bootstrap 95% interval is [0, 1], reflecting how few starts contributed. The exception, seed 20270101202 at k=18, had V2=0.688 while its Q was 0.966. In the final band, the six F starts used 2.443 ± 0.480 steps per new cell, compared with 271.927 ± 144.480 for the other ten; their Q was 0.972 ± 0.004 versus 0.665 ± 0.179 (between-start sample SD).
- **P3 passed:** 0/8 RLRLRRL starts entered F (Wilson 95% interval [0, 0.324]), against 6/16 RLLRRLLLLLLL starts.
- **P4 passed narrowly:** balanced accuracy was 0.5833 for L and 0.5667 for E. The difference, 0.0167, has bootstrap 95% interval [−0.2273, 0.2833]. E predicted F for 12 of 16 starts, detecting five of six final F starts but giving seven false positives among ten non-F starts. L never gave a false positive, but detected only one of six final F starts, because the other five switched after its checkpoint. Neither predictor is reliable.
- **P5 inconclusive:** only two starts were eligible for the fast-defect branch; the registration required at least three. Both ended in F (2/2), compared with 4/16 mixed-defect branches.

Bootstrap resampling: 38 of 4,000 resamples were undefined for persistence and ordering, and one for the balanced-accuracy difference.

Generated tables (the last two descriptive comparisons were added after scoring):

| Walker | Complete | Starts entering F | Wilson 95% interval | G slope, k=12..18 | Final box | Area exponent ± SD |
|---|---:|---:|---:|---:|---:|---:|
| rotor | 6/6 | 0/6 | [0.000, 0.390] | -0.0562 | 1.225 | 0.7091 ± 0.0142 |
| rw | 6/6 | 0/6 | [0.000, 0.390] | -0.4454 | 2.850 | 0.9344 ± 0.0293 |
| RLLRRLLLLLLL | 16/16 | 6/16 | [0.185, 0.614] | -0.1660 | 1.006 | 0.8618 ± 0.2431 |
| RLRLRRL | 8/8 | 0/8 | [0.000, 0.324] | -0.0563 | 1.217 | 0.6960 ± 0.0074 |

Every RLLRRLLLLLLL baseline start. F marks a compact-fast band, dots mark other bands, from k=10 to k=18. Remaining columns describe the final band.

| Seed | Bands k=10..18 | E | L | S | O | Z | V2 | N | Q | Box | Area exponent |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 20270101201 | `.........` | 0 | 0 | 458.949 | 1.753 | 0.000 | 0.160 | 0.180 | 0.436 | 1.010 | 0.714 |
| 20270101202 | `.......FF` | 0 | 0 | 3.348 | 0.000 | 0.476 | 0.688 | 0.949 | 0.966 | 1.003 | 0.944 |
| 20270101203 | `.........` | 1 | 0 | 310.386 | 1.823 | 0.001 | 0.461 | 0.129 | 0.619 | 1.008 | 0.679 |
| 20270101204 | `.........` | 1 | 0 | 287.010 | 2.122 | 0.000 | 0.318 | 0.110 | 0.690 | 1.004 | 0.704 |
| 20270101205 | `.........` | 0 | 0 | 323.164 | 2.115 | 0.000 | 0.249 | 0.138 | 0.598 | 1.011 | 0.742 |
| 20270101206 | `.........` | 1 | 0 | 383.016 | 1.974 | 0.000 | 0.205 | 0.137 | 0.533 | 1.011 | 0.704 |
| 20270101207 | `........F` | 1 | 0 | 2.164 | 0.000 | 0.494 | 0.951 | 0.987 | 0.976 | 1.004 | 0.776 |
| 20270101208 | `.......FF` | 1 | 0 | 2.219 | 0.000 | 0.494 | 0.932 | 0.987 | 0.968 | 1.003 | 1.111 |
| 20270101209 | `.........` | 1 | 0 | 83.394 | 3.036 | 0.038 | 0.902 | 0.034 | 0.949 | 1.005 | 0.696 |
| 20270101210 | `.........` | 1 | 0 | 5.990 | 0.000 | 0.480 | 0.033 | 0.977 | 0.971 | 1.001 | 1.062 |
| 20270101211 | `........F` | 1 | 0 | 2.617 | 0.000 | 0.470 | 0.884 | 0.916 | 0.971 | 1.001 | 0.846 |
| 20270101212 | `.........` | 1 | 0 | 371.127 | 1.821 | 0.000 | 0.298 | 0.154 | 0.495 | 1.014 | 0.664 |
| 20270101213 | `......FFF` | 1 | 0 | 2.215 | 0.000 | 0.495 | 0.933 | 0.993 | 0.973 | 1.008 | 1.038 |
| 20270101214 | `....FFFFF` | 1 | 1 | 2.093 | 0.000 | 0.496 | 0.965 | 0.995 | 0.976 | 1.001 | 1.577 |
| 20270101215 | `.........` | 0 | 0 | 150.699 | 2.817 | 0.013 | 0.547 | 0.150 | 0.747 | 1.007 | 0.870 |
| 20270101216 | `.........` | 1 | 0 | 345.532 | 1.851 | 0.000 | 0.388 | 0.118 | 0.612 | 1.008 | 0.661 |

Final band k=18, RLLRRLLLLLLL baseline, mean ± between-start SD:

| Final group | Starts | S | O | V2 | N | Q | Two largest colour fractions |
|---|---:|---:|---:|---:|---:|---:|---:|
| all | 16 | 170.870 ± 175.158 | 1.207 ± 1.151 | 0.557 ± 0.333 | 0.497 ± 0.434 | 0.780 ± 0.207 | 0.792 ± 0.191 |
| fast | 6 | 2.443 ± 0.480 | 0.000 ± 0.000 | 0.892 ± 0.104 | 0.971 ± 0.032 | 0.972 ± 0.004 | 0.967 ± 0.008 |
| not_fast | 10 | 271.927 ± 144.480 | 1.931 ± 0.808 | 0.356 ± 0.242 | 0.213 ± 0.271 | 0.665 ± 0.179 | 0.686 ± 0.166 |

Paired interventions:

| Seed | Branch | Edit after k | Baseline final F | Branch final F | Baseline final S | Branch final S |
|---|---|---:|---:|---:|---:|---:|
| 20270101213 | fast_defect | 16 | 1 | 1 | 2.215 | 2.215 |
| 20270101214 | fast_defect | 14 | 1 | 1 | 2.093 | 2.093 |
| 20270101201 | mixed_defect | 12 | 0 | 0 | 458.949 | 396.626 |
| 20270101202 | mixed_defect | 12 | 1 | 0 | 3.348 | 280.445 |
| 20270101203 | mixed_defect | 12 | 0 | 1 | 310.386 | 2.090 |
| 20270101204 | mixed_defect | 12 | 0 | 1 | 287.010 | 2.145 |
| 20270101205 | mixed_defect | 12 | 0 | 0 | 323.164 | 106.392 |
| 20270101206 | mixed_defect | 12 | 0 | 0 | 383.016 | 407.396 |
| 20270101207 | mixed_defect | 12 | 1 | 0 | 2.164 | 310.055 |
| 20270101208 | mixed_defect | 12 | 1 | 0 | 2.219 | 394.771 |
| 20270101209 | mixed_defect | 12 | 0 | 0 | 83.394 | 110.752 |
| 20270101210 | mixed_defect | 12 | 0 | 0 | 5.990 | 5.971 |
| 20270101211 | mixed_defect | 12 | 1 | 1 | 2.617 | 2.080 |
| 20270101212 | mixed_defect | 12 | 0 | 0 | 371.127 | 328.964 |
| 20270101213 | mixed_defect | 12 | 1 | 0 | 2.215 | 335.035 |
| 20270101214 | mixed_defect | 12 | 1 | 1 | 2.093 | 2.197 |
| 20270101215 | mixed_defect | 12 | 0 | 0 | 150.699 | 229.405 |
| 20270101216 | mixed_defect | 12 | 0 | 0 | 345.532 | 446.076 |

Mixed-defect pairs, descriptive: both final F 2; baseline only 4; branch only 2; neither 8.

Post hoc difference between each fast-defect branch and its baseline after the edit:

| Seed | k | Baseline duration | Branch duration | Difference | Baseline box | Branch box |
|---|---:|---:|---:|---:|---:|---:|
| 20270101213 | 17 | 303337 | 303429 | 92 | 1.011719 | 1.011719 |
| 20270101213 | 18 | 580653 | 580653 | 0 | 1.008180 | 1.008180 |
| 20270101214 | 15 | 74280 | 74277 | -3 | 1.007812 | 1.015625 |
| 20270101214 | 16 | 143028 | 143033 | 5 | 1.005417 | 1.008180 |
| 20270101214 | 17 | 279625 | 279625 | 0 | 1.003906 | 1.005859 |
| 20270101214 | 18 | 548668 | 548668 | 0 | 1.001274 | 1.004036 |


**Interpretation and limits.** On these fresh starts, the compact fast mode of RLLRRLLLLLLL persisted whenever it had been observed, abandoned the oldest cells, and mostly wrote each new cell twice while leaving a highly repetitive colour field. The final two largest colour fractions were 0.967 ± 0.008 in F starts, so a high Q can largely reflect concentration on two colours rather than a more complex periodic pattern. Compactness alone does not identify cube-root growth: both modes produced nearly square bounding boxes.

The two fast-defect branches made measurable small changes and then returned to the baseline duration in later bands, while branching mixed starts changed the final mode in six of sixteen pairs (descriptive). This is consistent with a stable fast mode and a mixed mode whose switching time is sensitive to small changes, but two fast branches cannot establish self-healing.

Post hoc, seed 20270101210 also abandoned its oldest cells in the final band (O=0, Z=0.480, Q=0.971) but used 5.990 steps per new cell and had V2=0.033, so it was not classified as F. Its mixed-defect branch ended similarly. This suggests another ordered, interior-abandoning mode with a different number of writes.

A finite window cannot show that the fast mode lasts forever. The registered F definition was chosen from the six starts studied on 30 December. No falsification harness was run, and no rule is classified as chaotic or as a highway.

### Calibration and verification

Six Rust oracle tests and the analytic fixtures passed ([oracle log](results/oracle-2.log)). All six rotor and six random-walk runs completed and the [calibration gate](results/calibration_verdicts.csv) passed. Neither control had an F band. Descriptively, 19 of 54 random-walk bands met the S and Z conditions but not the compactness condition. G slopes over k=12..18 were −0.0562 for the rotor and −0.4454 for the random walk. Effective area exponents: rotor 0.7091 ± 0.0142 (bias +0.0425 from 2/3), random walk 0.9344 ± 0.0293, RLLRRLLLLLLL 0.8618 ± 0.2431, RLRLRRL 0.6960 ± 0.0074; uncertainties are between-start sample SDs.

The first target invocation took 14 seconds on four worker threads, with 3,617,681,508 steps across baseline and intervention executions. A fresh single-thread replay reproduced one complete file of each walker byte for byte, including both intervention branches of RLLRRLLLLLLL seed 20270101214 ([replay](results/replay.log)).

### Pruning outcome and next question

No new pruning signature is added: P1–P4 passed and P5 was inconclusive under the registered criteria. The weak performance of both fixed predictors is recorded here as a limitation; repeating those same predictors on this panel would not add evidence.

Open, unregistered: what local event at the boundary triggers the switch, and is seed 20270101210's slower interior-abandoning mode a distinct stable front? The earlier RLRLRLLL question about whether its normalized doubling time approaches a positive limit also remains open.

Reflection: [The ant that stopped coming back](../../../blog/_posts/2027-01-01-the-ant-that-stopped-coming-back.md).
