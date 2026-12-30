# Does RLRLRLLL's downward drift continue at larger areas?

## Question and registered prediction

Registered 2026-12-31T08:52:42+13:00, starting git revision `17547617e488f7d7831a2b47b575991ff7f408a3`. Drafted before committing; to be committed before implementation and measurement. Not run on data before registration. Commit and first-execution times are recorded separately in git and provenance logs.

The [30 December study](../../active/2026-12-ranked-local-times/README.md#completed-study--30-december-2026) found that RLRLRLLL's normalized departure counts fell between area bands A=2^12 and 2^17. It is the clearest outlier from that panel against a uniform lower bound on local times. This follow-up tests whether the decline persists at areas up to 16 times larger than the previous final band, which bears directly on whether cube-root growth is common to these rules.

Let τ(A) be the first arrival at the A-th distinct cell. During [τ(A), τ(2A)), count departures at each of the 2A discovered cells, exactly as in the previous study. G = [τ(2A)−τ(A)] / A^(3/2); B = D_(A/2)/√A; U₀ = max D/√A; O = mean departures of the first A/4 cells divided by the mean over all 2A cells. Record A=2^k for k=10, …, 21; stop at 2^22 discovered cells.

**Competing explanations.** Previously, G and B fell together while the oldest cells stayed active and the territory stayed compact. A plausible mechanism is that the ant remains mixed but the probability of reaching fresh ground per step rises very slowly with size, as occurs logarithmically in planar recurrence. Alternatively, RLRLRLLL obeys a genuinely different power law, in which case its growth exponent differs from the cube root. A third possibility is that G approaches a positive constant and the earlier decline was a transient. The logarithmic explanation is phenomenological; it is not derived here.

**Frozen forecasts.** Fit to RLRLRLLL mean G over k=12..17 in `experiments/active/2026-12-ranked-local-times/results/target_summary.csv` (SHA-256 `7f567c9cf4ce36bf41a3dafd723e1a124dc5ace18311a304f3b2a65d5b8be6bf`). For the single-amplitude models, fit the amplitude by least squares on log G.
- F-flat: G = 0.236605425212, the previous mean at k=17.
- F-power: log₂ G = −0.160023188820 − 0.112096318366 k.
- F-log: G = 4.176898129034 / k.
- F-correction (descriptive): G = 0.1567901 + 1.59819499 × 2^(−k/4), fitted by least squares on relative errors. Its forecasts nearly coincide with F-log over this range, so this experiment does not claim to separate those two.

**Estimator.** For each metric, S is the ordinary least-squares slope of log₂ of the equal-start mean against k over the late window k=17,18,19,20,21. The early window is k=12..17. Forecast error is the root-mean-square of log(observed mean G / forecast) over the four previously unmeasured bands k=18,19,20,21.

**Primary classification** of RLRLRLLL late G slope S:
- S ≥ −0.035: **flattened**;
- −0.095 ≤ S < −0.035: **slowing decline**;
- S < −0.095: **steep continuing decline**.

Report a percentile 95% bootstrap interval from 4,000 resamples of starts (whole trajectories), using NumPy `default_rng(20261231)`, with each walker resampled independently in specs order. The classification is called resolved only if the entire interval lies in the same category; otherwise it is uncertain across categories.

**Predictions**, for RLRLRLLL:
- **P1, decline continues:** late G slope S < −0.035, and at least six of eight individual starts have a negative late G slope. This count remains six if one start is censored.
- **P2, slowing logarithmic forecast:** F-log has strictly lower forecast error than F-flat and than F-power.
- **P3, broad decline without abandoning the interior:** late slopes of B and U₀ are both < 0, and mean O at k=21 ≥ 1/2.
- **P4, specific to RLRLRLLL:** late G slope of RLRLRLLL minus that of the comparator RLRLRRL is ≤ −0.02, and late G slope of RLRLRLLL is less than that of the rotor.

Each prediction is scored pass or fail independently. Undefined (zero or nonfinite) logarithms fail the affected prediction. If fewer than seven of eight starts of an ant rule complete, predictions requiring that rule are inconclusive. Score only complete starts and retain every partial run. Report every start, between-start sample SD, and early-window results descriptively.

**Starts.** RLRLRLLL and RLRLRRL: PatchedAnt, radius 2, seeds 20261231201..20261231208, origin facing north, no noise. Patched cells count as discovered on first arrival. RLRLRRL was chosen because the previous study found it closer to stable scaling. Calibration: rotor and simple random walk, seeds 20261231101..20261231106. No blank or highway controls.

Before registration, `uv run --frozen --offline experiments/_lib/lawmod.py RLRLRLLL RLRLRRL --family F2` found zero free dimension for both rules; the additive laws are modular parity, colour-clock and heading constraints and imply none of the forecasts.

**Gates, in order.**
1. Oracle: the fast tiled walker matches reference ant, rotor and random-walk implementations step by step on small cases, and independent reconstruction gives identical band statistics; synthetic departure profiles and capped runs behave as expected. Use PROPTEST_RNG_SEED=20261231.
2. Analytic calibration: synthetic constant, power-law, inverse-logarithmic and random-walk-like curves recover their slopes to within 10⁻⁹ for the power-law and constant cases, and the classifier assigns each to its expected category. The frozen forecasts computed from the previous summary match the coefficients above to 10⁻⁹ relative tolerance.
3. Walker calibration: all six rotor and six random-walk runs complete. Rotor late G slope ∈ [−0.06, 0.06]; random-walk late G slope ≤ −0.30.
Report the effective area exponent log(2^(21−17))/log(τ(2^21)/τ(2^17)) per run, its between-seed SD, and the rotor's bias from 2/3. If any gate fails, stop. Commit passing calibration before starting target runs.

Finite windows cannot establish or refute asymptotic behaviour. No classification as chaotic or as a highway is claimed.

## Pruning-index preflight

- Index revision and search commands: `17547617e488f7d7831a2b47b575991ff7f408a3`; `git rev-parse HEAD`, `rg --files notes/pruning-index/entries` (39 entries; inspected all titles and membership predicates, including the nonstandard cup calibrator), and `rg -n -i -F -e 'RLRLRLLL' -e 'RLRLRRL' -e 'local time' -e 'local-time' -e 'departure counts' -e 'logarithmic correction' -e '20261231' -e 'rotor' notes/pruning-index/entries`. Searches for `20261231` in the working tree and remote branches found no prior use.
- Candidate signature IDs: NR-20261025-kappa-exposure-classes-exposed-edge, NR-20261026-wall-vs-memory-no-wall-porous, NR-20261028-excursion-score-compact-d-calibrators, NR-20261218-interior-area-spread, NR-20261224-contour-traffic, NR-20261224-fixed-exit-direction, NR-20261224-fixed-exit-disk, NR-20261225-phase-one, NR-20261230-ranked-local-times.
- Scope comparison: the first eight concern other objectives (exposure, perturbed turns, excursion calibrators, interior spread, contour or fixed-exit forecasts) and other seeds or walkers. NR-20261230-ranked-local-times covers only the failed predictions on its 30 December seeds and windows up to A=2^17; it permits reopening for different starts and a registered larger horizon. Proved entries concern bounded passages, driven RRLLR squares or specific asymptotic orbit conditions, none of which excludes this panel.
- Decision: run all 28 specs; reopen NR-20261230-ranked-local-times only for this new panel (without changing that record); skip none.
- Run spec and exclusions: [specs.csv](specs.csv). Included: RLRLRLLL and comparator RLRLRRL on fresh radius-two patches, plus rotor and random-walk controls. Excluded: the rules and seeds reserved by open PR #57 (seeds 202612257…) and all other reserved confirmation cohorts. Those exclusions protect reserved inputs and are not pruning-index exclusions.
- Compute/stopping budget: 28 runs, four worker threads, cap 4,000,000,000 steps per run; stop on discovering 2^22 cells or at the cap. Expected cost from the previous run's throughput is a few minutes. No replacements, extensions or tuning after seeing target data. Stop after scoring this single panel; any further run needs a new registration. If any oracle or calibration gate fails, stop before target data.

## Reproduction

Planned: release Rust example `2026-12-rlrlrlll-large-area`, a copy of the previous sampler with only the horizon, cap and oracle seed settings adapted; analysis driver `scripts/study.py` run under locked uv. Bands A=2^10 through 2^21; stop at 2^22 cells or 4,000,000,000 steps. Output: `results/`, with per-run checkpoints.

## Results, uncertainty and limitations

Not run.

## Pruning-index outcome and next question

Pending.


## Completed study · 31 December 2026

The sections above preserve the registration and its original placeholders. Drafted at 2026-12-31T08:52:42+13:00, committed and pushed at 08:52:52 NZDT in `972294d9`. First oracle execution 08:54:01 NZDT; first calibration 08:54:13 NZDT; first target execution 08:54:37 NZDT, after calibration was committed in `e73784c2`. Oracle was accidentally run a second time before calibration; both logs are retained.

### Reproduction commands

From the repository root, with Rust, Python 3.12+ and the locked environments:

~~~sh
P=experiments/active/2026-12-rlrlrlll-large-area
uv run --frozen --offline "$P/scripts/study.py" oracle
uv run --frozen --offline "$P/scripts/study.py" calibration
uv run --frozen --offline "$P/scripts/study.py" target
uv run --frozen --offline "$P/scripts/tables.py"
uv run --frozen --offline "$P/scripts/replay.py"
uv run --frozen --offline "$P/scripts/notebook.py"
~~~

Inputs: [specs.csv](specs.csv), SHA-256 `9b6cdddbdfbd433f13ef106df9ac7c5f10672968201ad5885dd48d24f879bbf6`, and the previous summary cited in the registration. Sampler: [examples/2026-12-rlrlrlll-large-area.rs](../../../examples/2026-12-rlrlrlll-large-area.rs). Four rayon workers; bands A=2^10 through 2^21; stop at 2^22 cells or 4,000,000,000 steps. Commands, commits, source and binary hashes, UTC times and git status are in `results/*.provenance.txt` and `results/*.log`. Per-run `.done` markers permit resumption. For a completely fresh reproduction use a fresh checkout with result files absent.

### Observed results

All 16/16 ant starts completed, eight per rule, with no censoring. **P1, P3 and P4 passed; P2 failed.** Evidence: [predictions](https://github.com/timClicks/turmite-autoresearch/blob/8a81f6f07d4a90d156ecee8c9ee4f688fceda24c/experiments/active/2026-12-rlrlrlll-large-area/results/target_predictions.csv), [verdicts](https://github.com/timClicks/turmite-autoresearch/blob/8a81f6f07d4a90d156ecee8c9ee4f688fceda24c/experiments/active/2026-12-rlrlrlll-large-area/results/target_verdicts.csv), [band summaries](https://github.com/timClicks/turmite-autoresearch/blob/8a81f6f07d4a90d156ecee8c9ee4f688fceda24c/experiments/active/2026-12-rlrlrlll-large-area/results/target_summary.csv), [individual starts](https://github.com/timClicks/turmite-autoresearch/blob/8a81f6f07d4a90d156ecee8c9ee4f688fceda24c/experiments/active/2026-12-rlrlrlll-large-area/results/target_individual.csv), [contrast](https://github.com/timClicks/turmite-autoresearch/blob/8a81f6f07d4a90d156ecee8c9ee4f688fceda24c/experiments/active/2026-12-rlrlrlll-large-area/results/target_contrast.csv). Generated by `scripts/tables.py` into [tables.md](results/tables.md).

| Walker | Complete | G early slope | G late slope | 95% bootstrap interval | SD of individual late G slopes | B late slope | U₀ late slope | Late area exponent ± SD |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| rotor | 6/6 | -0.0661 | -0.0236 | [-0.0310, -0.0160] | 0.0110 | -0.0187 | -0.0331 | 0.6807 ± 0.0049 |
| rw | 6/6 | -0.3804 | -0.4437 | [-0.4747, -0.4150] | 0.0402 | -0.4628 | -0.3450 | 0.9470 ± 0.0451 |
| RLRLRLLL | 8/8 | -0.1119 | -0.0535 | [-0.0731, -0.0327] | 0.0329 | -0.0615 | -0.1577 | 0.6997 ± 0.0114 |
| RLRLRRL | 8/8 | -0.0642 | -0.0186 | [-0.0255, -0.0120] | 0.0109 | -0.0187 | -0.0967 | 0.6776 ± 0.0049 |

RLRLRLLL across recorded bands (mean ± between-start SD, eight starts):

| k, A=2^k | G observed | F-flat | F-power | F-log | F-correction | B | U₀ | O |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 17 | 0.2572 ± 0.0332 | 0.2366 | 0.2389 | 0.2457 | 0.2408 | 0.179 ± 0.025 | 0.507 ± 0.045 | 1.235 ± 0.189 |
| 18 | 0.2337 ± 0.0260 | 0.2366 | 0.2210 | 0.2320 | 0.2274 | 0.161 ± 0.019 | 0.431 ± 0.028 | 1.246 ± 0.097 |
| 19 | 0.2331 ± 0.0101 | 0.2366 | 0.2045 | 0.2198 | 0.2162 | 0.160 ± 0.008 | 0.404 ± 0.032 | 1.293 ± 0.094 |
| 20 | 0.2273 ± 0.0093 | 0.2366 | 0.1892 | 0.2088 | 0.2067 | 0.156 ± 0.007 | 0.356 ± 0.024 | 1.292 ± 0.092 |
| 21 | 0.2167 ± 0.0091 | 0.2366 | 0.1751 | 0.1989 | 0.1988 | 0.147 ± 0.007 | 0.323 ± 0.015 | 1.283 ± 0.052 |

RLRLRLLL forecast error over k=18..21 (RMSE of log ratios):

| F-flat | F-power | F-log | F-correction |
|---:|---:|---:|---:|
| 0.0493 | 0.1577 | 0.0671 | 0.0756 |

Individual RLRLRLLL starts:

| Seed | G early slope | G late slope | B late slope | U₀ late slope | Final G | Final O |
|---:|---:|---:|---:|---:|---:|---:|
| 20261231201 | -0.0905 | -0.0638 | -0.0740 | -0.1817 | 0.2098 | 1.2683 |
| 20261231202 | -0.1343 | -0.0467 | -0.0575 | -0.1736 | 0.2176 | 1.3433 |
| 20261231203 | -0.0474 | -0.1039 | -0.1137 | -0.1578 | 0.2112 | 1.3402 |
| 20261231204 | -0.0743 | -0.0621 | -0.0670 | -0.2079 | 0.2259 | 1.2649 |
| 20261231205 | -0.1740 | 0.0076 | -0.0003 | -0.1645 | 0.2133 | 1.2463 |
| 20261231206 | -0.0556 | -0.0476 | -0.0577 | -0.1487 | 0.2074 | 1.2125 |
| 20261231207 | -0.0946 | -0.0663 | -0.0739 | -0.1126 | 0.2345 | 1.3428 |
| 20261231208 | -0.2227 | -0.0227 | -0.0225 | -0.1089 | 0.2137 | 1.2465 |

- **P1 passed:** RLRLRLLL late G slope −0.0535; seven of eight individual starts were negative. The point estimate is in the **slowing decline** category, but the 95% bootstrap interval [−0.0731, −0.0327] crosses −0.035, so the category is **unresolved** between flattening and slowing decline.
- **P2 failed:** the flat forecast had the smallest absolute error, 0.0493, followed by inverse-log 0.0671, the descriptive correction 0.0756 and power law 0.1577. This does not mean G was flat: its fitted slope remained negative. The fresh cohort already had a higher mean G at k=17 than the preceding cohort (0.2572 versus 0.2366), which penalized the declining forecasts. The measured late slope was nevertheless between the flat slope (0) and the inverse-log slope (−0.0762).
- **P3 passed:** late slopes of B and U₀ were −0.0615 and −0.1577; final mean O was 1.283 ± 0.052.
- **P4 passed:** RLRLRLLL minus RLRLRRL late G slope was −0.0349, independent-bootstrap 95% interval [−0.0556, −0.0130]; the difference from the rotor was −0.0298.

Forecasts were constructed only for RLRLRLLL. The verdict files also contain the same error calculation for the other walkers; those columns are not comparisons for those walkers.

**Interpretation and limits.** The decline slowed on fresh starts: RLRLRLLL's slope changed from −0.1119 in its early window to −0.0535, and the constant power-law extrapolation was the worst absolute forecast. RLRLRLLL still declined faster than the comparator and the rotor. The normalized maximum kept falling more steeply, a descriptive observation noticed after scoring. The oldest cells remained active. These finite windows do not establish an asymptotic exponent or a classification; no falsification harness was run.

### Calibration and verification

Four Rust oracle tests and the analytic fixtures passed ([oracle log](results/oracle-1.log)). All six rotor and six random-walk runs completed and the calibration gate passed ([calibration](results/calibration_verdicts.csv)). Late G slopes were −0.0236 for the rotor and −0.4437 for the random walk. Late effective area exponents: rotor 0.6807 ± 0.0049 (bias +0.0141 from 2/3), random walk 0.9470 ± 0.0451, RLRLRLLL 0.6997 ± 0.0114, RLRLRRL 0.6776 ± 0.0049; uncertainties are between-start sample SDs. Target measurement and scoring took 105 seconds on four worker threads. A single-thread replay reproduced one run of each of the four walkers byte for byte ([replay](results/replay.log)).

### Pruning outcome and next question

[NR-20261231-rlrlrlll-log-forecast](../../../notes/pruning-index/entries/NR-20261231-rlrlrlll-log-forecast.md) records only the failed frozen forecast on this panel. No rule is excluded.

Open, unregistered: does the busiest cell's normalized count keep decreasing faster than the bulk, and can a forecast that fits only its amplitude on an early window separate a positive limiting value of G from a slowly vanishing one? The previous question about predicting RLLRRLLLLLLL starts individually also remains open.

Reflection: [The flat forecast won without the curve being flat](../../../blog/_posts/2026-12-31-the-flat-forecast-won.md).
