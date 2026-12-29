# Do ants need a heavy tail in their departure counts?

## Question and registered prediction

Registered 2026-12-30T08:53:22+13:00, starting git revision `6c0d87c942c51828ff31647ab75e5a8447cfa66f`. Drafted and to be committed before implementation and measurement; not run on data before registration. Commit and first-execution times are recorded separately in git and provenance logs.

[The 29 December note](../../../notes/cube-root-hypothesis.md#29-december-2026--a-ceiling-on-width) proposes a sufficient pair of bounds for area growing as t^(2/3). Let τ(A) be the first arrival at the A-th distinct cell, counting the origin at time zero. During [τ(A), τ(2A)), count departures D at each of the 2A cells discovered by the end. The final newly discovered cell has zero departures. The proposed bounds are: at least δA cells have at least c√A departures, and the j-th largest count D_(j) ≤ C√A (A/j)^p for some p<1. The upper envelope allows a few extremely busy cells. Does that extra freedom appear necessary for ants, and do the oldest cells continue to receive visits?

Mechanism: a well-mixed, compact territory spreads departures over old and new cells. Both typical and extreme departure counts then scale as √A, which would make the simpler p=0 envelope the natural proof target. Competing explanations: a few hotspots accumulate a growing share (requiring p>0), or activity moves outward and abandons the oldest interior (the bulk still grows, but old cells go quiet).

Define ranked counts over all 2A cells, including zero counts:
- B = D_(A/2) / √A: at least A/2 cells, have at least B√A departures.
- U_p = max over 1≤j≤2A of [D_(j)/√A] / (A/j)^p, for p = 0, 1/4, 1/2, 3/4.
- G = [τ(2A)−τ(A)] / A^(3/2).
- O = (mean departures of the first A/4 discovered cells) / (mean departures of all 2A cells). Uniform occupation gives O=1.
- Z = fraction of cells with zero departures; N = fraction of time spent on cells discovered during this band; top = fraction of time on the A/64 busiest cells; box = max bounding-box width and height divided by √(2A). These and intermediate bands are descriptive.

Record every band A = 2^10, 2^11, …, 2^17. Compare early A=2^12 with late A=2^17, a 32-fold increase. For each target rule use equal-start means over starts that complete the whole run. For each rule:
- **P1, bulk:** B_late/B_early ∈ [2/3, 3/2].
- **P2, strong upper bound:** U_0,late/U_0,early ≤ 3/2.
- **P3, oldest cells remain active:** O_late ≥ 1/2 and O_late/O_early ≥ 2/3.
- **P4, consistent total time:** G_late/G_early ∈ [2/3, 3/2].

Each prediction is supported for the panel only if it holds for at least five of the six target rules. If fewer than five starts per rule finish, that rule is inconclusive; if fewer than five rules are supported, the panel verdict is inconclusive unless even counting all inconclusive rules as passes could not reach five. Otherwise a prediction that misses its threshold fails. Report every rule, sample SD between starts at each band, SD of paired per-start ratios, and the number of individual starts satisfying each criterion. Bands within a start are dependent. Undefined ratios (zero denominators) fail.

If P2 fails, report descriptively whether the p=1/2 envelope ratio stays ≤3/2; this does not rescue P2. Finite windows cannot establish or refute asymptotic bounds. No classification as chaotic or highway is claimed.

Targets: the six rules in `experiments/active/2026-12-fixed-exit/rules.txt`: `RLLLLRLLRLRL`, `RLLLRRLRRRLR`, `RLLRRLLLLLLL`, `RLRLLLLLLRLR`, `RLRLRLLL`, `RLRLRRL`. Each uses `PatchedAnt`, radius 2, seeds 20261230201..20261230206, starting at the origin facing north. Patched cells count as discovered only on first arrival. Controls: rotor and simple random walk, seeds 20261230101..20261230106; descriptive blank north starts of RL and RRLLR. The slow RRLLR control is expected to hit the cap; retain its partial bands. No noise.

The additive F2 conservation laws were checked before registration with `uv run --frozen experiments/_lib/lawmod.py RLLLLRLLRLRL RLLLRRLRRRLR RLLRRLLLLLLL RLRLLLLLLRLR RLRLRLLL RLRLRRL RRLLR RL --family F2`. All eight have zero free dimension; the laws are modular parity, colour-clock and heading constraints. No departure-count bound follows from assuming one of them.

Calibration gates, before any target or descriptive ant control:
1. The fast tiled walker matches the reference ant, rotor and random-walk implementations at every step on small oracle cases, and an independent reconstruction of departure maps gives identical band statistics. Include patched ants using a separate sparse map. Run with PROPTEST_RNG_SEED=20261230 where property tests are used.
2. Synthetic fixtures distinguish uniform counts, a single concentrated cell, p=1/2 and p=1 rank profiles, and abandonment of old cells, matching hand-calculated values.
3. All six rotor and six random-walk runs complete all bands. Rotor G_late/G_early ∈ [1/2, 2]; random-walk G_late/G_early ≤ 1/2.
For calibration bias, compute for each run the effective area exponent between the starts of the early and late bands, log(2^17/2^12)/log(τ(2^17)/τ(2^12)), and its bias from 2/3, with between-seed SD. If any gate fails, stop before target data.

## Pruning-index preflight

- Index revision and search commands: `6c0d87c942c51828ff31647ab75e5a8447cfa66f`; listed all 38 entries and inspected titles and membership predicates. Query: `rg -l -i -e 'RLLLLRLLRLRL|RLLLRRLRRRLR|RLLRRLLLLLLL|RLRLLLLLLRLR|RLRLRLLL|RLRLRRL|RRLLR|ranked|local.time|departure counts|rotor|20261230' notes/pruning-index/entries`. A broader query adding `RL$` was discarded because it matched short substrings broadly. No hits for `20261230` in experiments, notes or blog.
- Candidate signature IDs: NR-20261025-kappa-exposure-classes-exposed-edge,NR-20261026-wall-vs-memory-no-wall-porous,NR-20261028-excursion-score-compact-d-calibrators,NR-20261218-interior-area-spread,NR-20261224-contour-traffic,NR-20261224-depth-shuffle,NR-20261224-fixed-exit-direction,NR-20261224-fixed-exit-disk,NR-20261224-later-phase,NR-20261224-profile-forecast,NR-20261224-shallow-score,NR-20261225-boundary-counts,NR-20261225-driven-rows,NR-20261225-first-contact,NR-20261225-high-frequency-stays,NR-20261225-phase-one,NR-20261225-rrllr-local-matching,NR-20261225-shift-crossings,NR-20261228-colour-gain,NR-20261228-driven-crossing-excess,NR-20261228-early-miss,NR-20261228-lr-deadline,NR-20261228-repeated-misses,NR-20261229-driven-layer-excess,NR-20261229-lr-crossing.
- Scope comparison: these records concern boundary exposure, perturbed fresh-ground turns, excursion scores, interior-area spread, fixed-exit forecasts and writes, or RRLLR crossing bounds. Their membership is limited to specified panels or driven constructions. None measures ranked departures across area-doubling intervals. The seeds here are new. RL is a blank-start highway control; no blanket exclusion of RL was found.
- Decision: run all specs; skip none; reopen none.
- Run spec and exclusions: [specs.csv](specs.csv). Included: six previously studied fixed-exit rules, with fresh radius-two patches, and controls. Excluded before any run: the six fresh rules and seeds reserved by open PR #57, and other reserved confirmation cohorts. These exclusions protect reserved inputs; they are not pruning-index exclusions.
- Compute/stopping budget: 50 runs, at most 2^29 steps each, four worker threads; stop at 262,144 discovered cells or the cap. Target runs only after every calibration gate passes. No replacements, no extension or tuning after seeing target data. Stop after scoring this single panel.

## Reproduction

Planned: release Rust example `2026-12-ranked-local-times`, reading `specs.csv`; per-run data and `.done` markers; analysis with polars under `uv`. Exact commands will be appended with the results. Output directory: `results/`.

## Results, uncertainty and limitations

Not run.

## Pruning-index outcome and next question

Pending.


## Completed study · 30 December 2026

The sections above preserve the registration and its original placeholders. The registration was drafted at 08:53:22 NZDT and committed at 08:53:37 NZDT in \`89b488f3\`, and pushed before implementation. First oracle execution: 08:55:29 NZDT. First calibration: 08:56:05 NZDT. First target execution: 08:56:22 NZDT, after calibration was committed in \`2c97845a\`.

### Reproduction commands

From the repository root, with Rust (local 1.98.1), Python 3.12+ and the locked environments. If local storage requires it, set \`UV_PROJECT_ENVIRONMENT\` and \`UV_LINK_MODE\`.

~~~sh
P=experiments/active/2026-12-ranked-local-times
uv run --frozen --offline "$P/scripts/study.py" oracle
uv run --frozen --offline "$P/scripts/study.py" calibration
uv run --frozen --offline "$P/scripts/study.py" target
uv run --frozen --offline "$P/scripts/tables.py"
uv run --frozen --offline "$P/scripts/replay.py"
uv run --frozen --offline "$P/scripts/notebook.py"
~~~

The driver runs the oracle tests, builds the [Rust sampler](../../../examples/2026-12-ranked-local-times.rs), and runs four rayon workers. Inputs: [specs.csv](specs.csv), SHA-256 \`728af9237e62dcfb187d2546af1c2cfefaa00dab723c71f6d6c51b69c35a418e\`. Bands begin at A=2^10 through 2^17; stop on discovering 2^18 cells or after 2^29 steps. Per-run CSV files and integrity-checked \`.done\` markers allow resumption. Commands, commits, source and binary hashes, and UTC start/end times are in \`results/*.provenance.txt\` and \`results/*.log\`. For a completely fresh reproduction, use a fresh checkout with the result files absent; the replay script refuses to overwrite its existing log.

To repeat the F2 check:
\`uv run --frozen experiments/_lib/lawmod.py RLLLLRLLRLRL RLLLRRLRRRLR RLLRRLLLLLLL RLRLLLLLLRLR RLRLRLLL RLRLRRL RRLLR RL --family F2\`.

### Observed results

All 36/36 target starts completed, six per rule. All four registered panel predictions **passed at the minimum threshold, five of six rules each**. These are comparisons of ratios of means between A=4096 and A=131072. Evidence: [target verdicts](https://github.com/timClicks/turmite-autoresearch/blob/682494bf8911069b9169d60b9d10876a117bcfd6/experiments/active/2026-12-ranked-local-times/results/target_verdicts.csv), [band means and sample SDs](https://github.com/timClicks/turmite-autoresearch/blob/682494bf8911069b9169d60b9d10876a117bcfd6/experiments/active/2026-12-ranked-local-times/results/target_summary.csv), [individual bands](https://github.com/timClicks/turmite-autoresearch/blob/682494bf8911069b9169d60b9d10876a117bcfd6/experiments/active/2026-12-ranked-local-times/results/target_bands.csv), [coverage](https://github.com/timClicks/turmite-autoresearch/blob/682494bf8911069b9169d60b9d10876a117bcfd6/experiments/active/2026-12-ranked-local-times/results/target_runs.csv). Generated by \`scripts/tables.py\` into [tables.md](results/tables.md).

| Walker | Complete | B ratio | U₀ ratio | G ratio | O early → late | O late SD | P1/P2/P3/P4 |
|---|---:|---:|---:|---:|---:|---:|---|
| rotor | 6/6 | 0.771 | 0.737 | 0.808 | 1.144 → 1.327 | 0.007 | ✓/✓/✓/✓ |
| rw | 6/6 | 0.212 | 0.321 | 0.219 | 0.327 → 0.142 | 0.234 | ✗/✓/✗/✗ |
| RLLLLRLLRLRL | 6/6 | 0.967 | 0.737 | 1.049 | 1.508 → 1.356 | 0.075 | ✓/✓/✓/✓ |
| RLLLRRLRRRLR | 6/6 | 1.038 | 0.756 | 1.018 | 1.906 → 1.752 | 0.117 | ✓/✓/✓/✓ |
| RLLRRLLLLLLL | 6/6 | 0.879 | 0.522 | 0.787 | 1.754 → 1.013 | 1.122 | ✓/✓/✗/✓ |
| RLRLLLLLLRLR | 6/6 | 0.917 | 0.721 | 0.975 | 1.491 → 1.384 | 0.057 | ✓/✓/✓/✓ |
| RLRLRLLL | 6/6 | 0.635 | 0.473 | 0.652 | 1.056 → 1.269 | 0.169 | ✗/✓/✓/✗ |
| RLRLRRL | 6/6 | 0.809 | 0.651 | 0.839 | 1.353 → 1.326 | 0.098 | ✓/✓/✓/✓ |
| blank:RL | 1/1 | 0.177 | 0.177 | 0.177 | 0.000 → 0.000 | — | ✗/✓/✗/✗ |
| blank:RRLLR | 0/1 | nan | nan | nan | nan → nan | — | ?/?/?/? |

Individual starts satisfying each criterion (out of completed starts):

| Walker | P1 | P2 | P3 | P4 | SD of paired B ratios | SD of paired U₀ ratios | SD of paired G ratios | SD of paired O ratios |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| rotor | 5 | 6 | 6 | 5 | 0.153 | 0.046 | 0.116 | 0.075 |
| rw | 0 | 6 | 1 | 0 | 0.077 | 0.070 | 0.067 | 27.350 |
| RLLLLRLLRLRL | 6 | 6 | 6 | 6 | 0.180 | 0.153 | 0.206 | 0.139 |
| RLLLRRLRRRLR | 6 | 6 | 6 | 6 | 0.261 | 0.141 | 0.256 | 0.167 |
| RLLRRLLLLLLL | 0 | 6 | 3 | 1 | 2.366 | 0.513 | 1.180 | 1.145 |
| RLRLLLLLLRLR | 6 | 6 | 6 | 6 | 0.039 | 0.103 | 0.037 | 0.114 |
| RLRLRLLL | 4 | 6 | 6 | 4 | 0.160 | 0.075 | 0.150 | 0.234 |
| RLRLRRL | 6 | 6 | 6 | 6 | 0.079 | 0.062 | 0.068 | 0.108 |
| blank:RL | 0 | 1 | 0 | 0 | — | — | — | — |
| blank:RRLLR | 0 | 0 | 0 | 0 | — | — | — | — |

Post hoc description of every start of RLLRRLLLLLLL in the final band A=131072:

| Seed | Duration | B | U₀ | G | O | Zero-departure fraction | Box side / √(2A) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 20261230201 | 275165 | 0.006 | 0.064 | 0.006 | 0.000 | 0.494 | 1.004 |
| 20261230202 | 466239 | 0.006 | 0.064 | 0.010 | 0.000 | 0.472 | 1.004 |
| 20261230203 | 34390595 | 0.663 | 1.624 | 0.725 | 2.073 | 0.004 | 1.010 |
| 20261230204 | 441353 | 0.006 | 0.064 | 0.009 | 0.000 | 0.460 | 1.004 |
| 20261230205 | 29204374 | 0.572 | 1.732 | 0.615 | 2.261 | 0.016 | 1.008 |
| 20261230206 | 32703199 | 0.588 | 1.301 | 0.689 | 1.741 | 0.000 | 1.023 |

RLRLRLLL across all recorded bands (mean ± between-start SD, six starts):

| A | B | U₀ | G | O |
|---:|---:|---:|---:|---:|
| 1024 | 0.344 ± 0.112 | 1.276 ± 0.232 | 0.475 ± 0.144 | 1.186 ± 0.575 |
| 2048 | 0.295 ± 0.041 | 1.016 ± 0.089 | 0.412 ± 0.056 | 1.347 ± 0.257 |
| 4096 | 0.260 ± 0.054 | 0.948 ± 0.152 | 0.363 ± 0.064 | 1.056 ± 0.225 |
| 8192 | 0.228 ± 0.035 | 0.755 ± 0.099 | 0.321 ± 0.049 | 1.118 ± 0.175 |
| 16384 | 0.212 ± 0.023 | 0.674 ± 0.053 | 0.300 ± 0.032 | 1.182 ± 0.263 |
| 32768 | 0.181 ± 0.021 | 0.582 ± 0.043 | 0.261 ± 0.028 | 1.222 ± 0.180 |
| 65536 | 0.194 ± 0.025 | 0.555 ± 0.073 | 0.277 ± 0.032 | 1.325 ± 0.157 |
| 131072 | 0.165 ± 0.012 | 0.448 ± 0.010 | 0.237 ± 0.018 | 1.269 ± 0.169 |

SD is the sample standard deviation between starts. The last control, blank RRLLR, is a single deterministic run, as is blank RL. Control verdicts apply the same formulas descriptively.

**Failures and limits.**
- RLRLRLLL failed P1 (B ratio 0.635) and P4 (G ratio 0.652), both below 2/3. Four of its six individual starts nevertheless met each criterion. Its oldest cells remained active: O rose from 1.056 ± 0.225 to 1.269 ± 0.169.
- RLLRRLLLLLLL failed P3. Its registered mean-based P1 and P4 passed, although only 0/6 and 1/6 individual starts, respectively, satisfied those criteria. Post hoc inspection shows two groups in the final band: seeds ending 201, 202 and 204 left nearly half of all cells without a departure and did not visit the oldest quarter, while still having a compact bounding box. The other three kept revisiting old cells and spent far longer doubling. This is not a classification of either behaviour; no falsification harness was run. All six starts remain in the registered analysis.
- P2 is a one-sided upper-drift test. The normalized maximum decreased on every target rule, but random walk and blank RL also passed P2 for the trivial reason that their normalized counts fell. Passing P2 alone is therefore weak evidence.
- Blank RRLLR hit the cap at 1,945 discovered cells, before completing the first band (which ends at 2,048). It supplied no band data. No target was censored or replaced.

Interpretation: in these windows, five rules continued to revisit their oldest cells at least as often as the territory as a whole, so a model in which the interior generally freezes is not supported for them. The data do not show growing normalized maxima, making a uniform (p=0) upper envelope a plausible proof target. They establish neither bound asymptotically. Compactness also did not distinguish the three fast RLLRRLLLLLLL starts from the others.

### Calibration and verification

All four oracle tests passed on the corrected implementation: 24 ant cases (eight rules, blank and two patched starts), three rotor and three random-walk seeds, step-by-step reference comparison, independent departure reconstruction, synthetic profiles and capped runs. The first attempt failed because the sampler re-triggered its initial boundary; [that failure](https://github.com/timClicks/turmite-autoresearch/blob/682494bf8911069b9169d60b9d10876a117bcfd6/experiments/active/2026-12-ranked-local-times/results/oracle-1.log) was fixed before calibration. Two earlier driver invocations failed on script-metadata handling before any measurement.

Calibration passed with 6/6 rotor and 6/6 random-walk starts ([calibration](https://github.com/timClicks/turmite-autoresearch/blob/682494bf8911069b9169d60b9d10876a117bcfd6/experiments/active/2026-12-ranked-local-times/results/calibration_verdicts.csv)). Rotor and random-walk G ratios were 0.808 and 0.219. The rotor's effective area exponent was 0.7128 ± 0.0146, a finite-window bias of +0.0461 relative to 2/3; the random walk gave 0.9041 ± 0.0228. The same drift appears in rotor B (ratio 0.771). Thus some decrease over these finite windows also occurs in a walker known to have cube-root growth. Thresholds were not changed after calibration.

A fresh single-thread replay of one start for each of the six target rules, rotor, random walk and blank RL reproduced all nine files byte for byte ([replay](results/replay.log)). The capped RRLLR control was not replayed.

### Pruning outcome and next question

The panel contains mixed results. See [NR-20261230-ranked-local-times](../../../notes/pruning-index/entries/NR-20261230-ranked-local-times.md) for the narrow empirical record concerning the failed predictions on RLRLRLLL and RLLRRLLLLLLL; no rule family is excluded.

Next, unregistered question: can the pattern of colours at an early area predict which RLLRRLLLLLLL starts later stop revisiting old cells? Register a per-start decision rule before testing fresh starts. Another distinct question is whether RLRLRLLL's decline flattens at larger areas. Stop here; no extension was run.

Reflection: [The average that described none of the starts](../../../blog/_posts/2026-12-30-the-average-that-described-none.md).
