# What carries the interior time budget? Diffusive depth, directed transit, or rim-running

Created 2026-10-24 09:58 +13:00, base `11994d0397612939d1c8afd7e93c920a0bd2e94d`.
Status: **REGISTERED, nothing measured yet.** Everything under "Registered predictions" is fixed before any
statistic below is computed from the development data.

## Question

Boundary access in the blob regime is `kappa ~ const`, equivalently `E[T] ~ L` for the interior return time
(`L = A/P`) with flat boundary dwell. The evidence ledger (`notes/evidence-ledger.md`, BO-01, RD-02, RD-04) is
clear that this is *accounting*: any walker with roughly uniform occupation has `E[T] ~ A/P` (Kac), so the
constraint cannot tell a diffusive walker from a ballistic one. The time-weighted shuffle reach is also about `L`
(RD-04) and does not say what kind of motion crosses that distance. The open question here is the **kind of
motion that makes up the long interior excursions**, which carry the time budget.

## Three explanations

Write `h` for the maximum BFS depth reached in an excursion (depth = shortest path through visited cells to a
boundary cell), `T` for its duration, `P(h' >= h) ~ h^(-theta_h)` and `T | h ~ h^nu`. The identity
`E[T] ~ L` forces `nu - theta_h = 1` for **every** explanation below. That relation is a consistency check on
the estimator, not evidence for anything; the exponents separate the explanations only through `nu` itself.

* **H-D (diffusive depth).** Depth is a recurrent, roughly unbiased walk. Given that depth `h` is reached the
  excursion takes `~h^2`: `nu = 2` (so `theta_h = 1`). The disorder is carried by depth-class colour statistics,
  not by specific ordered structure.
* **H-B (directed transit).** Long excursions run along ordered tracks at a constant speed: `nu = 1`
  (`theta_h = 0`, the tail is a plateau up to `~L`). Ordered channels carry the time, so destroying them shortens
  the journey.
* **H-R (rim-running).** Long journeys run *parallel* to the rim at shallow depth. The shuffle reach `~L` of
  RD-04 is a Chebyshev distance from the departure cell, not a depth, and cannot exclude this. Then `h` is not
  the relevant length and `nu` read against `h` is not interpretable.

## Registered observables

All on the **development cohort**: the existing `2026-10-21-boundary-return-map` confirmation runs (36 rules,
12 families, seeds 202610208001-2, 72 runs, 8252 sampled departures, bands A0 = 2^15, 2^17), read from that
experiment's gitignored `scratch/confirm/` (regenerable with its `scripts/run_confirm.sh`). **No new simulation.**

The sampler stratifies departures by baseline `T` (`T<=3`, `4..31`, `32..511`, `>=512`). Every population
statistic below uses Horvitz-Thompson weights `w = N_stratum / n_stratum` per (rule, band), with `N_stratum` from
the all-departure `hist.csv`. Fitting `T` on `h` inside `T`-stratified samples without these weights is biased
and is not done. If the `hist.csv` bucket edges do not align with the stratum edges, the analysis stops and the
misalignment is reported.

* **O1: `nu`.** Weighted mean of `log2 T` in log2-bins of `h`, over `h` in `[4, L/2]` (`L` at the band's lower
  edge), bins with at least 30 sampled departures pooled over the cohort; `nu` is the least-squares slope on
  `log2 h`. Capped (`base_cens = 1`) departures are excluded and their weighted share reported (direction of the
  bias: `nu` too small). Interval: cluster bootstrap over the 12 families, 2000 resamples, seed 2026102401.
  Both bands separately and pooled; the pooled value is the primary.
* **O2: `theta_h`.** Weighted survival of `h` over the same range, slope of `log2 P(h' >= h)`; same bootstrap.
  Used only for the identity check `|nu - theta_h - 1| <= 0.3` (flagged, not scored, if violated).
* **O3: lateral ratio `rho = (|dx| + |dy|) / h`**, `(dx, dy)` the displacement between departure and arrival
  cells, on departures with `T >= 512`. Weighted median, same bootstrap. Does not separate H-D from H-B (a
  radial transit and a depth walk both give `rho` of order 1); it targets H-R only.
* **O4: shuffle mean-preservation `Q(r)`.** `Q(r) = M_r / M_base`, with `M_base` the weighted population mean of
  baseline `T` and `M_r` the weighted population mean over departures of the replica-mean `T` under the
  within-depth-class colour shuffle outside Chebyshev radius `r`, from `rep.csv`. Primary `r = 0`. This is a
  population mean over all four strata, not a time-weighted or within-stratum one (a within-stratum comparison
  regresses to the mean for any mechanism). Capped replicas enter at the cap `2^22`, a lower bound. Direction
  of the known bias: shuffle-induced trapping lengthens replicas, so `Q` is biased **upward**; this protects a
  claim of `Q` below 1 and weakens a claim of `Q` near 1. Reported also at `r = 8, 32`, with no verdict.

## Controls and calibration (run before the cohort statistics)

Per `notes/calibration.md` practice, the estimators are first run on walkers with a known answer, from the
boundary-return-map pilot scratch (`scratch/pilot/rw_301.*`, `rotor_301`, `rotor_302`):

* **Random walk `rw:301`** ignores colours, so `Q(r) = 1` exactly at every `r` (identity, no tolerance) and the
  depth walk gives `nu` in `[1.7, 2.3]`. If either fails, the instrument or estimator is biased and no cohort
  verdict is reported. If the single rw run has too few departures for a bootstrap interval half-width below
  0.3, more `rw:` seeds (301-308) are generated with the same sampler and recorded as a deviation.
* **Rotor `rotor:301-302`**: reported, no prediction (arrows are hidden state rewritten on every visit).

## Registered predictions and decision rules

Intervals are 95% family-bootstrap intervals. "Within" means the whole interval lies inside the range.

| Verdict | Condition (all required) |
|---|---|
| **H-D supported** | O1 pooled `nu` within [1.7, 2.3], **and** O4 `Q(0)` within [0.7, 1.4]. |
| **H-B supported** | O1 pooled `nu` within [0.8, 1.3], **and** O4 `Q(0)` upper bound <= 0.6. |
| **H-R supported** | O3 median `rho` lower bound >= 5. (Then O1 is not read against depth.) |
| **H-R excluded** | O3 median `rho` upper bound <= 3. |
| **Mixed / neither** | Any other outcome, reported as such. Two named cases decided now: `nu` in the H-D range with `Q(0) <= 0.6` reads "diffusive depth statistics that nevertheless need ordered structure", not H-D; `nu` in (1.3, 1.7) reads "intermediate (Levy-like or tortuous transit)", not a blend of H-D and H-B. |

My expectation, recorded so it can be wrong: H-D is the favourite on prior grounds (the repo's own
`(theta, z) = (1/2, 2)` candidate), but BO-02 says the ants sit at 0.81 x uniform, which an unmodified reversible
depth walk does not give. I expect `nu` between 1.3 and 1.8 and `Q(0)` below 0.7. That is the case where this
experiment is most informative, and it is why none of the three explanations is pre-declared a winner.

**Kappa-level obligation (not tested here).** Whichever explanation survives still has to account for the 19%
deficit against uniform occupation. An unmodified H-D predicts none. A surviving explanation that cannot say
where the deficit sits (boundary dwell `E[D]`, entry flux, or `E[T]`) has not explained boundary access.

## What this stage does and does not license

This is a Stage-1 *discrimination* test on development data. A pass for H-D, H-B or H-R would be an
observation of which kind of motion carries the long excursions at `A0 <= 2^17`, in the 36 blob rules of one
cohort. It would **not** be a prediction of occupation or drift on separate trajectories, which is the phase
completion criterion in `notes/ACTIVE.md` (Priority 1) and must beat geometry-conditional kappa persistence
(median relative error 0.097, post hoc, first-passage README). Stage 2 will:

1. derive from the surviving explanation a quantity measurable on an **early band** that predicts late-band
   kappa or drift;
2. freeze it, the baselines and the allowed inputs in a new registration;
3. test it on fresh seeds and whole families not used in either earlier cohort (the count of such families
   is to be verified from the census file before freezing; seeds 202610208001-8 and 202610209001-8 are taken).

If Stage 1 gives "mixed / neither", the likely outcome is that no single cheap observable carries the budget and
Stage 2 is not launched.

## Pruning-index preflight

- Index revision: `11994d0397612939d1c8afd7e93c920a0bd2e94d` (`git rev-parse HEAD`, 2026-10-24 09:55 +13:00).
- Commands: `rg --files notes/pruning-index/entries`; `rg -n -i -e "return" -e "boundary" -e "excursion" -e "transit" -e "diffus" -e "ballistic" -e "kappa" -e "occupation" notes/pruning-index/entries`.
- Candidates: `NR-20261022-additive-laws-order-blind` (matched only on the word "transitions" in its extractor
  description). Its membership predicate concerns additive local conservation laws and its objective is a law
  group, not excursion kinematics; no overlap with this objective or observable.
- Decision: **run** (analysis of existing data; no sweep).
- Compute: analysis only, a few minutes on one core.

## Reproduction

(Filled in as scripts are written. Analysis will run under `uv run --frozen` in WSL; input file hashes and the
commit of the analysis script go in `results/` with the outputs.)

## Results, uncertainty and limitations

(Appended after the run. Registered text above is not edited.)

Known limitations stated in advance:

* Development cohort only; the same 36 rules produced the earlier `r*` and P5 analyses, and the pilot-informed P5
  and the deep/shallow split were looked at. `nu`, `theta_h`, `rho` and `Q(r)` have **not** been computed.
* `h` is the maximum depth of baseline-path cells inside the interior at the *departure-time* territory.
* One census, blob stationary and drifting rules mixed; the 26% large-drift rules (possible regime changes, RG-01)
  are not separated here, and are examined as a post hoc stratum only.
* `h` spans roughly one to one-and-a-half decades (`L` about 45 at 2^15), so `nu` is a finite-range slope.

## Amendment 1 (2026-10-24 10:40 +13:00, after the controls ran, before the cohort statistics or the calibration below were run)

**Deviation.** The registered `rw:301` control for `nu` cannot be evaluated in this instrument. Facts from
`results/ctl_analysis.json` and `ctl_rw_dep.csv`: the identity part passed exactly (`Q(r) = 1.000` at r = 0, 8, 32,
0 violations in 89 departures), but the colour-blind walker grows a ragged cluster with `L = A/P` about 2.6 and
maximum interior depth 7, so there are no departures in `h` in [4, L/2] and no strata-3 departures at all.
Generating more `rw:` seeds (the registered contingency) cannot fix this; it is a property of the walker's territory.
So the control is *not evaluable*, which is neither a pass nor a failure of the estimator. The rotor controls were
run too (no prediction was registered; point values are in the JSON and are not used for any decision).

**Replacement known-answer calibration of the estimator, registered now.** Script `scripts/calibrate.py`,
seed 2026102402. Two synthetic worlds, both stratified by `T` with the sampler's rule (first 48 per stratum,
weights `N_s/n_s`) and pooled over 72 simulated runs per replicate, 200 replicates:

* **C-A planted exponents.** `h = ceil(U^(-1/theta))`, `theta = 1`; `T = max(1, round(2 h^nu * LogNormal(0, 0.7)))`;
  `L = 100`; `nu` in {1.0, 1.5, 2.0}. Prediction: the weighted estimator's mean `nu_hat` is within 0.15 of the planted
  value for each. A *naive* estimator (same bins, weights set to 1 inside the stratified sample) is also computed;
  the stratification trap is real only if the naive estimator is off by more than 0.2 for at least one planted `nu`
  (if it is not, the trap is moot here and that is reported).
* **C-B simple random walk in a disc.** Territory: all lattice cells within radius 102 of the origin (area about
  2^15); boundary cells = disc cells with a 4-neighbour outside the disc; depth = BFS distance to the boundary;
  episodes start at depth-1 cells (uniform) and run until a boundary cell is entered, cap 2^20 steps. Truth =
  the same `nu` estimator applied to **all** episodes unweighted, in the same range. Predictions: (i) the truth
  `nu` is in [1.6, 2.4] (a physical sanity check on the H-D bracket [1.7, 2.3]; if it is outside, the H-D bracket was
  mis-specified for this finite range and will be re-registered as a dated amendment before any cohort verdict, with
  this null as the new reference); (ii) the stratified-weighted estimator has mean bias |nu_hat - truth| <= 0.2.

**Amended gate for the cohort verdict.** The cohort verdict table is produced only if the rw identity passed (done),
C-A passes, and C-B (ii) passes. A failure of C-B (i) triggers the re-registration above, not a silent change.

*Correction (2026-10-24 09:59 (+1300)): the heading time of Amendment 1 ("10:40") was not read from the clock; the commit 67c3e2f was made at about 09:59 +13:00. Order of events is as described there.*

## Results (appended 2026-10-24 10:02 +1300; registered text above is unedited; data: `results/dev_analysis.json`, `calibration_all.json`, `ctl_analysis.json`)

Commands (WSL, repository root, scripts have inline dependencies; git HEAD recorded in `results/*_inputs.json`):
`build.py RAW dev`, `build.py PILOT ctl_rw --only rw`, `build.py PILOT ctl_rotor --only rotor`, `analyze.py controls`,
`calibrate.py all`, `analyze.py cohort`. Cohort: 36 rules, 12 families, 144 runs (72 spec files x 2 bands), 8252 sampled
departures, seeds 202610208001-2, bootstrap over the 12 families, 2000 resamples, seed 2026102401.

**Gate (Amendment 1): met.** rw identity `Q = 1` exactly (0/89 violations); C-A weighted bias +0.002/+0.003/+0.008 against planted 1.0/1.5/2.0 (naive
estimator off by 0.065-0.075, below the 0.2 line, so the stratification trap is moot for this binned estimator); C-B simple
random walk in a disc: unstratified truth `nu` 1.957, `theta_h` 1.07, weighted bias -0.002. The rw `nu` control as originally
registered remained not evaluable (territory too ragged). Diagnostics: no stratum with population but no sample; 2 of 19928
stratum-3 departures (0.01%) have T >= 2^22 and cannot be sampled; baseline censored weighted share 0; replica cap-censoring 0
at r = 0, <= 1% of the mass at r = 8, <= 6% at r = 32 (so Q(32) is a lower bound by up to ~6%).

| Quantity (pooled, 95% family-bootstrap interval) | Value | Band 0 / Band 1 |
|---|---|---|
| O1 `nu` (T given max depth h) | **1.91** [1.76, 2.17] | 1.86 [1.66, 2.20] / 1.91 [1.77, 2.16] |
| O2 `theta_h` | 0.86 [0.76, 1.21] | 0.97 / 0.87 |
| `nu - theta_h` (identity check) | 1.04 [0.87, 1.21] | 0.90 / 1.04 |
| O3 `rho` = (\|dx\|+\|dy\|)/h, T >= 512 | 0.82 [0.74, 1.09] | 0.83 / 0.82 |
| O4 `Q(0)` (shuffle everything but the departure cell) | **0.32** [0.21, 0.52] | 0.33 / 0.32 |
| O4 `Q(8)` | 0.53 [0.38, 0.78] | 0.79 / 0.50 |
| O4 `Q(32)` | 0.85 [0.68, 1.19] | 1.17 / 0.82 |

Post hoc sensitivity (every run weighted equally rather than by departure count): `nu` 1.95 [1.78, 2.18], `Q(0)` 0.27 [0.18, 0.41],
`Q(8)` 0.55, `Q(32)` 1.04, `rho` 0.78. Same reading.

**Registered verdict.** H-D: **not supported** (`nu` is in range, but `Q(0)` is far below [0.7, 1.4]). H-B: **not supported** (`nu` far
from [0.8, 1.3]). H-R: **excluded** (`rho` upper bound 1.09 <= 3). The result falls in the registered named case
"diffusive depth statistics that nevertheless need ordered structure": `nu` within [1.7, 2.3] and `Q(0)` upper bound 0.52 <= 0.6.
The identity check passes, as it must.

**Against my recorded expectation:** I expected `nu` in 1.3-1.8 (wrong: 1.91, interval [1.76, 2.17]) and `Q(0)` below 0.7 (right: 0.32).

### What this shows and does not show

* Observation: in depth, the ants' interior excursions are statistically indistinguishable from a **simple random walk in a disc of the
  same size** (calibration: `nu` 1.96, `theta_h` 1.07): T grows as about h^2, the probability of reaching depth h falls as about 1/h, lateral
  displacement is of order h. Directed transit and rim-running are not what carries the time budget at A0 <= 2^17 in this cohort.
* Observation: the within-depth-class shuffle shortens the population-mean excursion time by a factor of about three at `r = 0`
  (the trapping bias acts the other way, so the effect is at least this large), about two at `r = 8`, and not at all at `r = 32`
  (comparable to L = 45-100). The colour *multiset* at each depth does not fix the mean excursion time; the spatial arrangement of the
  colours out to a fraction of L does.
* Together: **the exponent of the diffusive law is not what the structure sets; its amplitude is.** The ants look like depth
  diffusers whose effective diffusivity (or entry probability) is set by the arrangement of the field out to about L/2. That is a
  reading, not a test: the simple random walk comparison is for `nu`, `theta_h` and `rho` only. The mean time itself was not compared
  with a random walk on the *same* territories (a random-walk interior inside the ant sampler would do that).
* Not shown: *which* structure (stripes, crystal regions, sparse gates; RD-04/RD-05 still apply), any statement about occupation
  prediction, kappa level (the 0.81 x uniform deficit is untouched), drift, or the 26% large-drift rules; nothing about larger A0.
  This is a development cohort that had been inspected in other respects; a fresh-seed and fresh-family confirmation has not
  been run. `nu` is a finite-range slope over about one decade of h.

## Amendment 2 (POST HOC, 2026-10-24 10:06 +1300; nothing here was registered; data `results/posthoc_range.json`, script `scripts/posthoc_range.py`)

**Why.** Review of the Results above raised a possibility I could check from the committed table: the registered range
(4 <= h <= L/2) might not contain the excursions that carry the time. It does not. Weighted share of interior time
`sum(w T)` by maximum depth, all runs: h < 4: **0.6%**; 4 <= h <= L/2 (the registered fit range): **4.9%**; L/2 < h <= L: **6.9%**;
h > L: **87.5%** (bands 0/1: 85%/88% in h > L). Departures with h > L/2 are 1.7% of all. The registered verdict table above is
unchanged as computed, but "what carries the time budget" is **not answered by the registered `nu`**, which describes 5% of it.
Also: H-R ("excluded") was excluded only for h >= 4, and a rim-runner at h < 4 is outside the filter; but h < 4 holds 0.6% of
the time, so rim-running at shallow depth cannot be what carries the budget in this cohort.

**Post hoc extension** (same estimator, bins to 512, range h <= fac x L; the disc column applies the identical estimator
unstratified to the simple-random-walk-in-a-disc world, L = 56.7, max depth 1.80 L; the disc's `rho` of 0 is an artefact, its
displacement is not recorded):

| range | cohort `nu` (95% family bootstrap) | cohort `theta_h` | disc `nu` | disc `theta_h` | cohort `rho` |
|---|---|---|---|---|---|
| fac 0.5 (registered, reproduced) | 1.91 [1.76, 2.17] | 0.86 | 1.96 | 1.06 | 0.82 [0.74, 1.09] |
| fac 1 (h <= L) | 1.84 [1.70, 2.13] | 0.82 | 2.00 | 1.09 | 0.78 [0.71, 0.88] |
| fac 2 (h <= 2L, about everything) | 1.86 [1.82, 2.18] | 0.80 | 2.04 | 1.16 | 0.80 [0.72, 0.94] |

Reading (post hoc): where the time actually is, the ants' T given h still scales like h^2 within the interval of the random-walk-in-a-disc
value. The ants' `theta_h` is lower (0.80 against 1.1-1.2 for the disc): deep excursions are somewhat more probable than for a
random walk. Not tested: whether that difference is real (no interval was computed for `theta_h` at the extended ranges),
and the deepest bins hold few departures (148 in the top fac-2 bin).

### Corrections to the Results interpretation above (appended; the earlier text is left unedited)

1. **"The ants are depth diffusers" is too strong.** Anything that covers an h-sized patch with O(1) visits per cell gives
   T ~ h^2, P(reach h) ~ 1/h and rho ~ 1. The rotor (the project's own t^(1/3) reference) is such a compact explorer, and its `Q(0)` (0.26,
   too few departures for `nu`) is close to the ants' 0.32. Existing frontier notes also record that a memoryless walker does not
   reproduce the cube-root growth. Correct reading: the ants are **random-walk-like on these three summaries** (`nu`, `theta_h`,
   `rho`); compact rotor-like exploration is not excluded.
2. **"Structure sets the amplitude, not the exponent" (Results, third bullet) was not measured.** The replica files carry no
   replica depth (their `h` column is arrival heading), so no exponent was ever measured for shuffled fields. `Q(0)` cannot tell
   "same h^2 law with a smaller amplitude" from "a different law under the shuffle". The sentence is a **hypothesis** for Stage 2.
3. **"Not at all at r = 32"** should read: within error of no change (95% interval 0.68-1.19; a lower bound by up to ~6% because of capping).
4. The ant-versus-simple-random-walk comparison covers `nu`, `theta_h` and `rho` only; mean excursion time was not compared with a random
   walk on the same territories.

## Additional provenance and inference corrections — 2026-10-25T19:28:47+13:00

Append-only audit during `../2026-10-25-replica-depth/` (registration `67837a8`). Actual original
scratch/confirm `.done` markers and `scripts/run_confirm.sh` specify cap=2^20, K=16, gap=64,
eight replicas. The cap=2^22 and K=48 diagnostic descriptions above and in the analysis code do
not describe those files. In particular, bucket>=23 is not the actual cap diagnostic; the actual
threshold T>=2^20 starts at bucket21. Existing generated files are retained unchanged.

The first-K/gap sampler is deterministic, not a probability sample. N_s/n_s weighting therefore
requires within-stratum exchangeability; it is not design-unbiased Horvitz–Thompson estimation.
Overflow baselines have no chance of selection. Their small departure count cannot bound their
missing time. Similarly, a 6% capped replica fraction does NOT mean a mean-time lower bound is
within 6% of the uncapped mean; that bias is unbounded without further assumptions. Thus the
"lower bound by up to ~6%" statements above are withdrawn. Capped times identify restricted
means only. These corrections change the scope of interpretation, not the stored observations.
