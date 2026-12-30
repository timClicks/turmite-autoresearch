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
