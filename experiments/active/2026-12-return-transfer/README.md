# Which trips break the return forecast?

Registration 2026-12-24 17:54 +1300, before new histogram analysis. Secondary analysis, prior aggregate outcomes and December quartile study known. See [original corrections](../../archive/2026-10-kappa-first-passage/README.md) and [ledger](../../../notes/kappa-mechanisms-2026-10-15.md).

Index at 7ee107391a15b6ab7bdd7b28ebbfd3288c4457c0. Listed all 16 titles and checked predicates. git grep -ilF -f rules.txt (path relative to experiment) against notes/pruning-index/entries returned none. git grep -ilE 'first.passage|kappa|boundary return|depth.64|excursion' returned NR-20261025-{crawler-window-single-letter,kappa-exposure-classes-exposed-edge}, NR-20261026-wall-vs-memory-no-wall-porous, NR-20261027-reflecting-cup-d-calibrator, NR-20261028-{excursion-score-compact-d-calibrators,wall-vs-memory-bounded-random-fresh-compact}, NR-20261205-excursion-linear-scale and NR-20261218-{bounded-passage-delays,interior-area-spread,nine-letter-swap,seven-slow-comparisons}. None cover this objective and manifest. Closest are six-rule time-weighted quartiles and area adjustment with December seeds. The others address mutants, edge exposure, different walkers, proofs or speed. Run all original eligible rows, no pruning or reopening.

Use original confirm_roles.csv and confirm_predictions_skipP3.csv eligibility, all 768 specifications (rules.txt in manifest order, kernel 202610208001..8, outcome 202610209001..8). Exclude RLRLLLL and RRRRRRLLLLLL for original cap gate and bands without reached_hi, including two escaped outcome starts. Pool completed entered interior trips exactly as original obs_ET. Compare kernel band 1 to outcome band 2 (area 131072 to 524288, each +1/16), control outcome band 1. Check original M2 pooled bands 0+1 separately. No new fit or tail extrapolation.

H1. At fixed threshold 4096 the growth in mean comes mainly from longer trips among those crossing that threshold. Split mean into short contribution plus p times m (long fraction times conditional mean). Allocate product difference symmetrically using midpoint weights. Predict duration term positive and larger than absolute frequency plus absolute short term on at least 70% of 46 rules. Sensitivity 1024 and 16384. Missing tail counts as no support. Compare same-size control and pre-existing strata.

H2. If macroscopic trips require surviving a walk to twice the distance, a fair interval walk from one site in hits the far side half as often, and a diffusive clock takes four times as long. Test this analogy without fitting an exponent. Moving threshold 4096 to 16384, predict p ratio 0.5 and m ratio 4 each within a factor 1.25 jointly in at least 70% of 46. Duration does not measure depth. This prediction is stronger than a doubled mean.

H3. Predict mean directly as twice kernel band 1 mean, using only planned area ratio. Require median absolute relative error <=20% and smaller than band 1 persistence and original M2. Separately score original B/S target (equal start weight), using band 1 pooled D and doubled T. Compare to scaling each start's B/S via f/(2-f) before averaging. Do not change P2. Report seed SD and whole-family bootstrap sensitivity (2000 draws, seed 20261224, percentile ranges without coverage claim). Verify synthetic pure shifts and reconstruction against archived totals before scoring. No new walker, law, classification or calibrated exponent. These tests locate predictive errors, causality remains open.

Post hoc diagnostic 2026-12-24 17:58 +1300. After seeing the pooled target oracle miss by 0.248 on RLLRRLLLLLLL, predict pooled in-band time weighting accounts for at least 90% of that absolute gap and of aggregate oracle MAE. Compare pooled D/(D+T) to sum(B)/sum(S) and to mean(B/S) on identical outcome starts. Record covariance and per-start data. Same manifest and index at 670ed29, additional grep 'pooling|time.weight|seed.weight|20261020900' hits NR-20261025-kappa-exposure-classes-exposed-edge, NR-20261028-excursion-score-compact-d-calibrators, NR-20261205-excursion-linear-scale and NR-20261218-interior-area-spread. These concern exposure classes or duration/area summaries, no matching test. Include all original eligible completed target rows.

## Results · 24 December 2026

H1 passed. At 4,096 steps, duration dominates on 45/46 rules (family resampling range for the fraction 0.935–1). The median within-rule ratio is 2.125 for conditional duration (2.061–2.651) and 1.053 for frequency (0.782–1.098). This does not establish constant frequency. The same-size control gives 9/46 and a median duration ratio of 1.004. Thresholds 1,024 and 16,384 give 45 and 42 wins. Pooling training bands as in M2 gives 45. The outcome-only band comparison gives 46, with two fewer starts at band 2. RLLLRRRLL reverses direction in the primary comparison. All thresholds had support. No unresolved interior entries in K1 or O2.

H2 failed. Moving the threshold gives median frequency ratio 0.480 and duration ratio 4.136. Only 30/46 meet both tolerances (needed 33, sensitivity range 0.521–0.773), 22/26 stationary and 8/20 drifting. The finite-panel decision does not exclude 70% in another population. No fitted exponents or inference of spatial diffusion.

H3 passed. M2 median ratio to pooled training T is 0.99996, to target T 0.453. Median O2/K1 is 1.9985 (1.923–2.082). Doubling K1 gives 7.68% median absolute relative error (3.95–12.46%) versus 50.13% unchanged and 54.83% M2. Stationary and drifting errors are 5.45% and 19.35%. Choice of doubling was informed by earlier aggregate results. This is a benchmark for another cohort, not independent confirmation.

| Boundary forecast | Median absolute relative error | Mean absolute fraction error |
|---|---:|---:|
| M2 |107.10%|0.03715|
| Persist band 1 |98.63%|0.02772|
| Double pooled T, hold D |11.57%|0.03429|
| Double each start's interior to boundary odds before averaging |10.11%|0.01888|

Post hoc check passed on 366 completed target starts. For start i, let f_i be boundary fraction and S_i steps spent in band. The step-weighted fraction minus the equal-start fraction equals population covariance(S,f)/mean(S). The pooled target D/(D+T) differs from the step-weighted fraction by just 3.16e-8 mean absolute error across rules, versus 0.03208 from the equal-start target. Finite-window fragments and unequal episode counts could break exact equality. This isolates the mismatch even with perfect pooled means. It does not attribute that much of M2's own error to weighting.

RLLRRLLLLLLL illustrates the distinction. Start 202610209006 spends 74,321 steps in band with 66.43% on the boundary. Start 202610209007 spends 45,308,407 with 0.113%. Across eight starts, the mean is 25.38% (between-start SD 28.09 percentage points), but the pooled value is 0.582%. Doubling predicts pooled T within 3.95%. No highway diagnosis follows. A fixed area band gives fast growers less time weight.

## Reproduction

From the repository root with locked dependencies, Windows, Python 3.12.11, Rust 1.99.1. Registration 95535d7, analysis 670ed29, diagnostic c6bb36e, inputs at 7ee1073. F2 wrapper only increases the prime 11 cap after the original solver assertion. No changes to shared code.

```powershell
uv sync --frozen
$env:PROPTEST_RNG_SEED=20261224
cargo test --release --locked
$p='experiments/active/2026-12-return-transfer'
uv run --frozen $p/scripts/laws.py
uv run --frozen $p/scripts/analyze.py
uv run --frozen $p/scripts/weights.py
uv run --frozen $p/scripts/notebook.py
uv run --frozen blog/scripts/atlas.py --check
```

[Summary](results/summary.json) contains the joint input SHA256 (relative filenames, NUL, LF-normalized bytes in read order), medians except wins/support/unresolved counts and B_abs means. [Rules](results/rules.csv) includes between-start sample SD for T and f per band, K for kernel and O for outcome. Pool SD mixes two bands. [Audit](results/audit.csv) covers band availability, [starts](results/starts.csv) and [weighting](results/weights.csv) reproduce the diagnostic. Original sampler, controls and seed provenance in the linked experiment. Analysis uses exact bin edges, synthetic accounting checks and agreement with original observations, no new walker or tail fit. The two cap failures, escaped runs, selected families and shared seed labels limit extrapolation. Growth history and size change together. Next measure depth reached and duration conditional on reaching it on fresh starts to distinguish deeper penetration from slower return at the same depth. Keep per-start forecasts through scoring.
