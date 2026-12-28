# What could explain kappa? Mechanisms and discriminating experiments

## Evidence consolidation — 2026-10-23

The [claim ledger](evidence-ledger.md) reads the completed studies and their
corrections together. It separates calibrated occupation accounting, failed
out-of-sample closure, uninformative tail/context tests, shuffle reach and the
single-cell gate eligibility gap. No new measurements or predictions are added.
Use its pinned sources and next decisions before reading the historical plans
below as a current execution queue.

## Prospective first-passage follow-up — 2026-10-20 21:10 +13:00

[New scaffold](../experiments/archive/2026-10-kappa-first-passage/README.md), base
`44ed81f71f4bb1fdccdcdc1cbd586bc1b2eb5613`: compose depth-crossing kernels
into independent return and occupation predictions; test family transfer and
the conditional drift relation `1 + delta - z(1-theta)`. Instrument and all
measurements NOT RUN; confirmation manifest not yet frozen. This follows the
completed tail-budget T1 failure and T2 loss to persistence recorded in that
experiment's README, rather than treating its earlier pilot as the latest state.
It also separates true unseen-family transfer from new-start prediction using
the same rule's early kernel. Original historical entries below are preserved.

Written 2026-10-15 22:54 +13:00; base commit
`b3a0f762ac2230b5df92188206a4d3a1081897be`, dirty workspace.
Scope: brainstorming and prospective research plans, requested by the user.
No new measurement, literature review or claim of novelty. The numerical
thresholds in the linked plans are proposed design choices, not findings.
Plans are **drafts, not frozen preregistrations**.

## What needs explaining

With S steps, B boundary steps, visited area A and perimeter-cell count P,
the probe reports kappa = (B/S)/(P_end/A_end). The boundary is the visited
cells having an unvisited four-neighbour, including boundaries of holes.
It is not the convex hull. Explain both the rule-specific level and why it
stops drifting for some rules. These may be different problems.

The identity dA/dt = c kappa P/A does not predict kappa independently.
Nor does reconstructing B/S from the same trajectory's return times.
A useful explanation needs an independently measured mechanism, a quantitative
prediction on held-out rules or starts, and an intervention that can break it.
Keep three levels distinct: accounting, prediction, causal mechanism.

## Evidence we must not erase

- [Original mechanism tests](kappa-experiment-design.md): simple rule features,
  edge residence and matched-pair crust depletion did not explain kappa.
  Noisy-rotor kappa rose during crossover, contrary to the proposed monotone
  interpolation. Memory matters, but that does not identify its mechanism.
- [Excursion tomography corrections](excursion-tomography-2026-10-13.md):
  normalized short chords were a size artefact; rare-tail share and the
  early-to-late forecast failed their registered tests. A median excursion
  of one step gives little discrimination. Redoing these correlations is
  not a new mechanism.
- [Fixed-area cycles](../experiments/archive/2026-10-fixed-area-cycles/README.md):
  primary association failed its both-band criterion, secondary prediction
  passed, and the narrower-band sensitivity passed. The predictive feature
  was an extreme quantile, not the time mass in the tail. This is the main
  reason to pursue a time-budget model, not to call it established.
- [Prefix audit](../experiments/archive/2026-10-kappa-rule-space/README.md): prefix
  prediction survives flexible area adjustment within stationary rules;
  all-rules transfer is weak. The audit is on inspected data, and a single
  area measurement does not control field history. W5's short-lag bulk
  measures supplied too little predictive gain; long-lag reliability was
  inadequate. Do not call long-range transport ruled out.
- [Matched-area noise floor](../experiments/archive/2026-10-kappa-matched-area/README.md):
  its gate failed. These plans do not reopen a transplant on that selected
  pair set by silently changing the gate.

## 1. Tail mass, not just tail extent — first priority

Think of edge episodes of duration D alternating with interior episodes T.
For a stationary renewal approximation, boundary occupation is
E[D]/(E[D]+E[T]). No independence between successive cycles is required for
the long-run ratio, but existence of stable means and representative sampling
is essential. Clipped finite windows require explicit fragment accounting.

The useful unknown is what sets E[T]. For integer T,
E[T] = sum over u >= 0 of Pr(T > u). A cutoff alone omits the survival
amplitude and shape. A rare-trap mixture could have
E[T] = (1-p) mu_short + p mu_trap. Different rules could change p, trap
duration, or both, even when all have a similar top-percent time share.
This explains why a failed top-1% contrast need not kill a time-budget theory.

Test a compact survival model on separate seeds and predict occupation on
fresh ones. Then ask whether its parameters transfer across area bands.
Do not use a measured held-out E[T] to 'predict' its own kappa.
[Plan: tail budget](../experiments/archive/2026-10-kappa-tail-budget/README.md).

## 2. The prefix is a boundary preparation programme

A fresh cell encounters colours in their update order. Early rule letters
may therefore prepare local tracks before high colours are reached. The
relevant feature could be a first-return kernel over position, heading and
colour, rather than the frequency of L/R or a prefix lookup itself.
The prefix could set the probability of entering a long interior excursion
without changing the ordinary one-step return or edge dwell.

This is stronger than 'early letters matter': predict mutation effects from
how often the altered colour is actually read and what return transition
it changes. A late letter with comparable exposure is a useful control.
Compare birth-neighbourhood exposure with bulk exposure. Cyclic rotation
of a rule alone changes the physical initial background; joint rotation of
rule and colour labels is an exact relabelling control, not an intervention.
[Plan: prefix exposure](../experiments/archive/2026-10-kappa-prefix-exposure/README.md).

## 3. Sparse gates couple the active rim to interior traps

A depleted layer's average occupancy need not measure its permeability.
Two fields with the same depth profile could differ in the number and
direction of a few recurrent crossings. This suggests a rim/interior
transition model: rim-to-interior rate a, interior-to-rim rate b, with
rim occupation b/(a+b). A rim of depth more than zero is not the probe's
boundary; the model also needs independently measured within-rim boundary
occupation. Rates fitted to the same occupations merely restate the answer.

Look for spatial concentration and directional asymmetry of crossings,
then test whether disrupting observed gates changes return time more than
matched edits elsewhere. Geometry, colour phase and incoming heading could
all carry the gates; separating them is part of the experiment. This differs
from the failed crust-depth model and the failed angular-return statistic.
[Plan: return gates](../experiments/archive/2026-10-kappa-return-gates/README.md).

## 4. A slowly maturing field controls return hazards

Equal area need not imply equal age: cells can have different discovery
times, visit counts, colour phases and fractions of a completed colour cycle.
An apparent rule-specific kappa may partly reflect where each rule sits on
a slow maturation trajectory. Prefixes might predict that trajectory rather
than a permanent transport coefficient. A stationary occupation ratio could
arise when the age/phase distribution in the active layer becomes stationary.

Measure hazards conditional on cell age and visit count, using independent
seed groups and several fixed-area bands. Compare size/shape, age, and prefix
models on exactly the same held-out rules. Nonstationary rules are a declared
second stratum, not exclusions selected after inspecting target kappa.
[Plan: field age](../experiments/archive/2026-10-kappa-field-age/README.md).

## Other ideas worth retaining, but not launching yet

- **Finite-state scattering at a flat edge.** Enumerate a small strip's
  exit/return map under the rule; predict a launch probability for long
  excursions. Attractive route to a rule-only calculation, but a uniform
  distribution over edge states is unjustified. Prefix exposure should first
  reveal which states a real field supplies. Periodic strip cycles and
  artificial walls can dominate; report them instead of declaring a bulk law.
- **Effective accessible volume.** Uniform occupation on only a fraction of
  the visited field changes kappa even without edge attraction. Estimate
  accessibility on an earlier block and predict a later block. Same-window
  occupation-weighted volume risks an identity. Gates/age plans can test
  whether inactive cells are structurally inaccessible or simply slow.
- **Loop cancellation and directional balance.** A local imbalance accumulated
  across colour cycles could control persistence of traps. Derive a bound
  or invariant on signed exits, calibrated on the rotor, before another
  generic feature search. The ant reads heading as well as colour, so a
  rotor-style Eulerian identity cannot be assumed.
- **Outer edge versus internal holes.** Kappa could mix two boundary populations
  with different return hazards. Label both in the gate instrument and report
  their time budgets. This is a definition audit; do not replace P by hull
  perimeter and call the resulting quantity the old kappa.
- **Dynamic scaling of the entire return law.** If
  Pr(T>u|A) approximately equals a(A) F(u/tau(A)), then E[T] scales as
  a(A) tau(A) times the integral of F (with a separate short-time part).
  For stationary kappa, E[T]/E[D] should approach A/(kappa P)-1 under
  quasi-static geometry. A proposed collapse must predict this scaling,
  including amplitude; visually collapsing a quantile is insufficient.

## Order and stopping rules

Start with tail-budget accounting and field-age instrumentation; both extend
the existing fixed-area sampler without changing ant dynamics. Use a pilot
only for instrument reliability and cost, then freeze each confirmatory plan.
Next test prefix exposure with paired mutations. Gate edits are last, after
a gate statistic generalizes across seeds and above its noise floor.

The four directories are independent scopes, not permission to launch four
large sweeps. Each has a draft plan, schema, notebook and handoff. No runtime
estimate is claimed before profiling. A null prediction with adequate
reliability retires that mechanism at the tested scales; a failed reliability
gate means uninformative, not a scientific null. Preserve failures and regime
changes in the final accounting. A successful mechanism should eventually
predict kappa from rule and independently sampled field statistics, rather
than requiring the full target trajectory.

## Instrument/pilot continuation — 2026-10-15 23:38 +13:00

The first two plans now have shared observation-only instrumentation, independent
reference/property tests, synthetic calibration, and prospectively registered
feasibility pilots. These are **not scientific confirmation** of T1/T2 or A1/A2/A3.
Base b3a0f76, dirty source hashes recorded; later shared HEAD 3d00123 is unrelated.

Each pilot sampled 44 supported rules x four fresh starts at areas 32768, 131072
and 524288 (width A/16), cap 2^30, board 4096. Tail seeds 2026101501..1504; age
2026101511..1514. All starts reached both primary bands. Tail reached the third
band 176/176; age 168/176, with all eight misses in two preclassified drifting
rules. No escapes or unresolved in-band I time. Both pilots fail their quarter-
cap reserve gate. Age's original 48-rule cohort is unsupported: existing pool
has only 23 drifting rules, with 22 exact length/prefix-matched pairs.

Descriptive seed-half repeatability is high for tail probability >=64
(0.957/0.962/0.985) but lower for mean entry duration (0.656/0.635/0.847).
Median log age is weak at the smaller bands (0.413/0.321; 0.718 at the largest
among 42 complete-case rules); immature fraction and cycle-count variance are
more repeatable. These are instrument-precision findings, not associations with
kappa. Do not discard the median-age feature or missing drifting rules to obtain
a favorable scientific verdict.

Reproducible summaries/commands: [tail report](../experiments/archive/2026-10-kappa-tail-budget/results/REPORT.md)
and [age report](../experiments/archive/2026-10-kappa-field-age/results/REPORT.md), with
source/input/seed manifests and executed notebooks in each folder. Release tests
and sampled one-versus-six-thread replay pass; finished-pilot resume preserves
bytes. Mid-trajectory state checkpoints and fitted scientific estimator calibration
are still absent. Resolve those requirements and the cohort/reserve failures,
then freeze scientific roles/folds/models before new confirmation outcomes.

## Uniform-occupation baseline — 2026-10-16 00:45 +13:00 (accounting, not mechanism)

[experiments/archive/2026-10-kappa-uniform-baseline](../experiments/archive/2026-10-kappa-uniform-baseline/README.md).
The probe divides a window-mean B/S by the end-of-window P/A, so a walker uniform
on its territory at every instant gets kappa = 2∫_{1/2}^{1} x^(-a(1-β)) dx = 1.110
(a=2/3, β=1/2). A mean-field walker (resampled uniformly over visited cells each
step) measured 1.118 ± 0.009 (8 seeds, a=0.677, β=0.520; formula 1.107), as registered.
Consequence: "kappa < 1 means below uniform" should read "below ~1.11"; the ant's
~0.9 is ~0.81× uniform. Two kinds of claim stay separate: the *reference value*
(prediction-level, confirmed) and the *ant's level* (still unexplained). No
mechanism was tested; the four plans above remain the route and remain blocked
on their reserve-gate and checkpoint requirements.

## Return-gates Stage 1 outcome — 2026-10-16

Section 3 was tested in [experiments/archive/2026-10-kappa-return-gates](../experiments/archive/2026-10-kappa-return-gates/README.md)
(registration and results at the bottom of its README). Two gate summaries added no held-out predictive value beyond a
depth-profile baseline (DeltaR2 <= 0 at both bands), but the baseline alone reached R2 0.88-0.95, so the verdict is
UNINFORMATIVE (headroom and reliability gates failed), not a rejection of gates as a mechanism. The intervention stage was
not attempted. Lesson for the other plans: a baseline built from depth-profile ratios of the same trajectories is nearly an
accounting identity with occupation; use baselines from quantities that precede the window.

- Square-loop mechanism for the lead effect (H-loop) tested and rejected at this scale (and the fixed-area lead effect itself is reproduced by a collider model with no direct effect, `experiments/archive/2026-10-c-law-mechanism` Stage 4, see the reconciliation at the end of `open-questions-hypotheses.md`): see `open-questions-hypotheses.md` ("Kappa square-loop test", 2026-10-16) and `experiments/archive/2026-10-kappa-square-loop/README.md`.

## First-passage closure outcome — 2026-10-21

[experiments/archive/2026-10-kappa-first-passage](../experiments/archive/2026-10-kappa-first-passage/README.md) ("Results" at the bottom; frozen before the run, 768 runs, 46 of 48 rules eligible).
**P2 FAILED** (median relative error 1.07 against a 0.20 threshold; a band-1 persistence baseline was better; family-bootstrap interval for the improvement [-0.023, +0.001]).
P1, P3 and P4 were **not tested** (no calibrated tail estimator; no rule-conditional input for unseen families; radius-4 context not recorded), and a frozen deep-dominance rule
(depth-64 carries > 0.5 of E[T] in 35 of 46 rules) declares the milestone closure uninformative about locality.
Two methodological findings: (i) for a maximum-likelihood chain scored on its own data, predicted E[T] equals the sample mean regardless of the state partition (M0, M1, M2 agreed to 0.08%), so
in-sample "closure" cannot be wrong and a closure test must be out-of-sample (the synthetic control that detects failure did so only with a shifted entry law); (ii) interior episodes cannot change the territory, so frozen and evolving depth coincide.
Post-hoc, descriptive: over 46 rules the slope of ln E[T] on ln(A/P) is 0.998 (quartiles 0.88-1.10) and that of ln E[D] is about 0, so the registered condition 1 + delta - z(1-theta) = 0 holds in the median
(1 + delta - slope = 0.002 against a measured kappa slope of -0.003). This says kappa is constant because interior returns scale with the boundary scale; it does not say why, and 26% of rules drift strongly.
Next: a calibrated tail estimator (theta, z) on entry-conditioned T, a test of E[T] ~ L on new starts at larger bands, deeper milestones and radius-4 context in the recorder.

### Correction to the first-passage entry — 2026-10-21 03:06 +13:00

The sentence above that kappa is "constant because interior returns scale with the boundary scale" is bookkeeping, not a finding: with B/S of 0.005-0.05, f ~ E[D]/E[T], so ln kappa = ln L + ln E[D] - ln E[T] and slope_ET = 1 + slope_ED - slope_kappa is the renewal identity (per-rule residual median 0.036, but up to 1.6 for high-B/S rules). The new measurement is delta ~ 0 (E[D] flat over a 4x range of L), and the open question is only restated: why does E[T] track L.
The P2 failure follows for the same reason (B/S ~ 1/L misses any small-band persistence by about the L ratio). A post hoc geometry-conditional kappa persistence (own band-1 kappa times band-2 P/A) has median relative error 0.097: the null the design lacked. The 26% large-drift rules are unchecked as a class (possible highway onset). See the experiment README "Correction after review".

### First-passage stage V2 — 2026-10-21 03:58 +13:00

P1, P3 and P4 were run in a registered stage V2 (experiment README "Stage V2 results"); all three are **uninformative**, P2's FAIL stands. P1: the tail estimator failed its calibration (cutoff bias 0.24 against a 0.2 limit, theta coverage 0.893 against 0.90) and only 72% of rules were identifiable; its fitted exponents are not reported as findings (z comes from tau, the parameter whose calibration failed, and z(1-theta) ~ 1 is forced by E[T] tracking L). P3: the only frozen unseen-family model is a constant per fold; out-of-fold R2 -0.132 at every state level. P4: radius-4 contexts have training support for 0.5% of held-out segments (needs 30%), so no test. The on-disk mid-trajectory checkpoint gate is met (SIGKILL, resume, byte-identical). Open: a tail estimator that passes calibration, then z(1-theta) = 1 + delta.

### Boundary return map: colour-intervention outcome — 2026-10-21

[experiments/archive/2026-10-boundary-return-map](../experiments/archive/2026-10-boundary-return-map/README.md) (registered before running; 36 rules x 2 seeds, plus a 12-rule pilot).
Replacing colours outside radius r (within-depth shuffle) at boundary departures: the typical excursion's duration is fixed by colours within a few cells
(population-weighted r*/L about 0.05-0.1, almost flat in L; registered P1 "no compact state" falsified), but weighted by interior time the reach is about L
(median r*_t/L 1.16, scaling exponent about 1). So a compact boundary state describes the many short loops, not the time budget that sets kappa.
The pasted diffusive heuristic (return time ~ L^2) is not supported: it would give t^(1/4); the census kappa ~ const already excludes it.
Limits: the shuffle removes structure, not single cells; P5 was added after the pilot; the C2 random-walk control ran in the pilot only.

## 2026-10-23: same next-turn map, different return (excluded pilot)

[Protocol and results](../experiments/archive/2026-10-hidden-phase-return/README.md),
evidence revision `1c0d631a1745f3bf12ab9e7a1d87d9d0bb9b6974`.
A one-time shuffle of interior phases within depth bins and next-turn classes
preserves every current turn and the depth-bin colour histogram. In 160 selected
long departures (three rules, four new patched starts, two area bands), all 640
k=1 replays changed path and return tuple. All full-word shams matched. The mean
absolute log2 time effect was 3.06–7.14 across six rule/area cells; the ratio to
unrestricted shuffling was 0.32–0.62. This ratio is not an information fraction:
permutation classes and spatial edits differ between arms.

Minimum episode support failed in 17/24 start/area groups, so the pilot stopped
without confirmation and the registered all-six threshold (missed in two cells)
is descriptive, not a test. Sample: 160 episodes, four starts per rule.
All 9,680 baseline departures were accounted for, with no overflows or unfinished
episodes; no replay was censored. A post hoc extreme example (86,030 -> 6 steps)
was independently reproduced from its initial patch, with first divergence on
a cell's second read. It is a many-cell intervention, not single-cell attribution.

This is evidence against exact next-turn-map sufficiency on the tested edited
fields, not an explanation of kappa, natural-state insufficiency, a growth law
or a population mean effect. Current-turn versus future-clock distinctions and
the delayed-divergence argument already occur in the c-law renewal record.
The new result motivates distinguishing collective phase organisation from
individual delayed instructions, with adequate preconfirmed episode support
and a future occupation prediction. No such follow-up was run.

## Return transfer · 2026-12-24

[Experiment](../experiments/active/2026-12-return-transfer/README.md) at 8832f976d2fdf6b6a41a8503996990f765d34d72. Run uv run --frozen experiments/active/2026-12-return-transfer/scripts/analyze.py then uv run --frozen experiments/active/2026-12-return-transfer/scripts/weights.py. [Rules](../experiments/active/2026-12-return-transfer/results/rules.csv) and [weights](../experiments/active/2026-12-return-transfer/results/weights.csv).

Duration among trips >=4096 dominates 45/46 changes against 9/46 same-size controls. A moving threshold joint test misses (30/46, needed 33). Doubling the band 1 mean cuts median relative error on pooled T to 7.68% on this known panel. Post hoc, even target pooled renewal means estimate time-weighted occupation while scoring weights starts equally. Predict per start before averaging. P2 stands. No independent confirmation, spatial or asymptotic claim. Can depth reached and time conditional on reaching it separate penetration from delayed return?

## Depth and return · 2026-12-24

[Protocol and rerun commands](../experiments/active/2026-12-depth-return/README.md) · [observations](../experiments/active/2026-12-depth-return/results/follow_rules.csv) at 42b0064cbd87bde932d5712e485ab6b7dd0e11ab. Run the release example 2026-12-depth-return with experiment path then follow, then uv run --frozen experiments/active/2026-12-depth-return/scripts/follow.py.

Matching peaks proved inconclusive on the initial 48 starts. On 96 further starts, time from the first hit of depth 16 rose 1.96–4.77 times while the last leg stayed at 0.96–1.03 times across six rules. Of five supported rules, all spent over half the extra long-trip time at depth >=64 but under one fifth at >=128. The 100-trip sensitivity lacks support. Last exits select on future motion. An exit test on a fixed strip would separate local holding from recurrent detours without knowing the future peak.

## Q36 · Fixed exits and the wait inside · 24 December 2026

[Protocol and commands](https://github.com/timClicks/turmite-autoresearch/tree/1b98467ef50a670b65b372315c8acf599f420d5c/experiments/active/2026-12-fixed-exit), [primary](https://github.com/timClicks/turmite-autoresearch/tree/1b98467ef50a670b65b372315c8acf599f420d5c/experiments/active/2026-12-fixed-exit/results/rules.csv), [geometry control](https://github.com/timClicks/turmite-autoresearch/tree/1b98467ef50a670b65b372315c8acf599f420d5c/experiments/active/2026-12-fixed-exit/results/geometry.csv), [holdout](https://github.com/timClicks/turmite-autoresearch/tree/1b98467ef50a670b65b372315c8acf599f420d5c/experiments/active/2026-12-fixed-exit/results/forecast.csv), [nested waits](https://github.com/timClicks/turmite-autoresearch/tree/1b98467ef50a670b65b372315c8acf599f420d5c/experiments/active/2026-12-fixed-exit/results/nested.csv). Run the release example 2026-12-fixed-exit with the experiment directory and each of pilot, confirm, follow, hold. Use uv run --frozen with scripts/analyze.py for the first three stages, then scripts/disk.py, scripts/hold.py and scripts/nested.py as documented.

At 48 the six rule means of paired time ratios to first move Manhattan distance 16 were 0.986–1.018, while inward exit probabilities rose 8.4–20.3 percentage points (12–16 starts per rule). Only one rule met joint stability. Waiting from 64 back to 48 accounts for 73–94% of added time after first arrival. At 72 the original arrival overlap was inadequate. In larger windows a walk from the actual inward exit sites predicted the change in mean 88→72 wait with 3.6–8.4% median error across five supported rules. It used target geometry. A disk approximation chosen afterwards also performed well.

On fresh patches with planned radius ratio 1.5, the disk forecast passed jointly at 24 and 72 in only three of five supported rules. RLLLRRLRRRLR gave 2.280 ± .380 at 24 and 2.108 ± .177 at 72 (16 starts, sample SD). Its 88 exits per 40 exit nearly doubled but account for only 36.5% of added 40→24 time post hoc. Can the ant's history at 40 predict repeated access to the core? A linear deep wait alone does not establish linear return time from the rim. No causal or classification claim.

Finite misses [NR-20261224-fixed-exit-direction](pruning-index/entries/NR-20261224-fixed-exit-direction.md) and [NR-20261224-fixed-exit-disk](pruning-index/entries/NR-20261224-fixed-exit-disk.md).

## 24 December 2026 · Access, escape and controlled colour replays

[Registrations, release example and recipes](https://github.com/timClicks/turmite-autoresearch/tree/aed33a1e5df215803335971158dec15f92ff5259/experiments/active/2026-12-fixed-exit). Run 2026-12-fixed-exit-core and the corresponding uv run --frozen scripts/core.py, holes.py, escape.py and tape.py in the listed order. [Correction](https://github.com/timClicks/turmite-autoresearch/tree/aed33a1e5df215803335971158dec15f92ff5259/experiments/active/2026-12-fixed-exit/results/nested_corrected.csv) to the nesting assumption. Filling a hole let RLRLRLLL reach the inner region before crossing 24. Exclude 73 such waits from the nested decomposition, giving 27.79% for its count term. Other rules unchanged.

[Growth scores](https://github.com/timClicks/turmite-autoresearch/tree/aed33a1e5df215803335971158dec15f92ff5259/experiments/active/2026-12-fixed-exit/results/traffic.csv) on fresh starts. The disk traffic and total growth tests both passed on just three of five supported rules. More entries and more repeats both matter for RLLLRRLRRRLR. The [last stage](https://github.com/timClicks/turmite-autoresearch/tree/aed33a1e5df215803335971158dec15f92ff5259/experiments/active/2026-12-fixed-exit/results/stages.csv) from 40 towards 24 contributes 55.5% of the log change in repeat multiplicity. The excess full escape drop of .0355 missed .04. [Reversing heading](https://github.com/timClicks/turmite-autoresearch/tree/aed33a1e5df215803335971158dec15f92ff5259/experiments/active/2026-12-fixed-exit/results/interventions.csv) had little aggregate effect. Permuting colours within each depth amplified the decline.

[Fresh paired replays](https://github.com/timClicks/turmite-autoresearch/tree/aed33a1e5df215803335971158dec15f92ff5259/experiments/active/2026-12-fixed-exit/results/profile.csv), 16 starts per rule. Retaining each depth's colour counts during shuffling instead of pooling them across the annulus increases the small-minus-large escape contrast by 13.7 ± 14.8 percentage points on RLLLRRLRRRLR and 1.0 ± 2.5 on RLRLLLLLLRLR. The global counts, geometry and launch states agree between arms. This isolates a distributional effect in edited fields, with considerable start variation. No causal estimate for unedited growth. See [NR-20261224-contour-traffic](pruning-index/entries/NR-20261224-contour-traffic.md) and [NR-20261224-depth-shuffle](pruning-index/entries/NR-20261224-depth-shuffle.md).

### 24 December 2026 · shallow turn frequencies and repeat escape

[Protocol, seeds and commands](https://github.com/timClicks/turmite-autoresearch/tree/a29b7c7005ac544013cd66969e4b1fc24ddf13de/experiments/active/2026-12-fixed-exit). Run the locked release example 2026-12-fixed-exit-core with the study directory and predict, factor, fit and joint, using uv run --frozen on scripts/predict.py for the first two and scripts/joint.py for the others. Each panel has 16 fresh starts each on RLLLRRLRRRLR and comparator RLRLLLLLLRLR. Equal launch weights per window, equal windows per start. ± denotes between-start sample SD.

[Independent phases](https://github.com/timClicks/turmite-autoresearch/tree/a29b7c7005ac544013cd66969e4b1fc24ddf13de/experiments/active/2026-12-fixed-exit/results/prediction.csv) retained the edited contrast, but the exact-depth forecast missed the win count, centred score and decline error tests. [Factorial swaps](https://github.com/timClicks/turmite-autoresearch/tree/a29b7c7005ac544013cd66969e4b1fc24ddf13de/experiments/active/2026-12-fixed-exit/results/components.csv) put only 14.8% of the focal coarse-versus-pooled contrast on phase conditional on turn, .01536 ± .01894. Keeping that component local beat keeping the immediate turn local on zero starts. Later visits still read updated colours.

[Joint intervention and prediction](https://github.com/timClicks/turmite-autoresearch/tree/a29b7c7005ac544013cd66969e4b1fc24ddf13de/experiments/active/2026-12-fixed-exit/results/shallow.csv). Among late outward approaches to depth 40, ask whether 24 comes before 88. Varying immediate-turn probabilities by depth instead of pooling increased the small-minus-large escape contrast by .06954 ± .05322. Varying them only at 25–40 gave .05996 ± .05021. Comparator full effect .00164 ± .01322. Edits isolate a shallow contribution in randomised fields. [Frozen weights](https://github.com/timClicks/turmite-autoresearch/tree/a29b7c7005ac544013cd66969e4b1fc24ddf13de/experiments/active/2026-12-fixed-exit/results/weights.csv) using two shallow R fractions alongside log area reduced natural decline MAE from .05102 to .03173, paired reduction .01929 ± .03778. Brier gain .001873 ± .001628 missed .002 despite 14 wins. Centred gain .000653 ± .000647. Historical field variation could reflect how the ant arrived. No forecast from small territories alone, causal estimate of natural slowing or derivation of the exponent.

Finite records [profile](pruning-index/entries/NR-20261224-profile-forecast.md), [conditional phase](pruning-index/entries/NR-20261224-later-phase.md), [Brier gain](pruning-index/entries/NR-20261224-shallow-score.md).

### 25 December 2026 · which cells already carry the shallow turn difference?

[Protocol, code and seed ranges](https://github.com/timClicks/turmite-autoresearch/tree/1e1b982b068d654d06f9836eee230b774613cfe5/experiments/active/2026-12-fixed-exit). From the root, use the locked release example 2026-12-fixed-exit-history with experiments/active/2026-12-fixed-exit and the history and revisit stages. Run uv run --frozen --offline on that folder's scripts/history.py history and scripts/revisit.py revisit. Each panel has 16 fresh patches per rule, area windows [49152,98304) and [110592,221184). Small minus large differences below are percentage points ± between-start sample SD.

[History](https://github.com/timClicks/turmite-autoresearch/tree/1e1b982b068d654d06f9836eee230b774613cfe5/experiments/active/2026-12-fixed-exit/results/history.csv). For RLLLRRLRRRLR at late 40 launches, cells now at 25–32 carried an R difference of 0.19 ± 0.11 at depth 1, 9.59 ± 8.29 at 17, 12.25 ± 7.68 at 25 and 11.95 ± 6.89 at observation. Subsequent writes contributed −0.30 ± 1.68. The entry difference persisted under uniform area sampling (12.37 ± 7.52). Comparator RLRLLLLLLRLR at launch gave 0.013 ± 0.113 for current turns.

[Independent panel at uniform area increments](https://github.com/timClicks/turmite-autoresearch/tree/1e1b982b068d654d06f9836eee230b774613cfe5/experiments/active/2026-12-fixed-exit/results/revisit.csv). The share with at least three departures in depths 1–24 fell from 67.14% to 47.17%. Changing this share supplied 11.22 ± 6.95 of 11.72 ± 7.07 points at depth 25, averaging the two orders of changing group sizes and conditional means. All 16 focal contributions positive. Only about 49% entered depth 1 at phase 1, failing the 90% prediction ([NR-20261225-phase-one](pruning-index/entries/NR-20261225-phase-one.md)). Comparator had no supported split. Cells are selected retrospectively. This locates a difference in turn composition without identifying the cause of revisit counts or the growth law.

### 25 December · shared deadlines and the two-write population

[Registrations, setup and reproduction](https://github.com/timClicks/turmite-autoresearch/tree/6faa6d2d6332f09f914a4ae7d19d010db68070f7/experiments/active/2026-12-fixed-exit). Run the locked release examples 2026-12-fixed-exit-time and 2026-12-fixed-exit-history with experiments/active/2026-12-fixed-exit and respectively exposure and boundary. Score via uv run --frozen --offline with scripts/exposure.py exposure and scripts/boundary_writes.py boundary from that study. Each panel used 16 new patches per rule, first hits at area multiples of 1024 in [49152,98304) and [110592,221184). Sample current 25–32 members. ± denotes paired sample SD across starts.

[Available time](https://github.com/timClicks/turmite-autoresearch/tree/6faa6d2d6332f09f914a4ae7d19d010db68070f7/experiments/active/2026-12-fixed-exit/results/exposure.csv). RLLLRRLRRRLR cells took 3.28 versus 8.51 million steps from depth 1 to 25. Comparing equal-length prefixes of independently paired cell records produced a small-minus-large difference in third-write probability of 47.42 ± 6.85 points. Allowing each its full time left 17.34 ± 11.29. A common deadline measured in cumulative inverse area gave 18.68 ± 7.65. More time partially offsets diminished access. First contact supplied 50.8% of the full gap, missing 75% ([record](pruning-index/entries/NR-20261225-first-contact.md)).

[Counting the boundary](https://github.com/timClicks/turmite-autoresearch/tree/6faa6d2d6332f09f914a4ae7d19d010db68070f7/experiments/active/2026-12-fixed-exit/results/boundary.csv). Cells with exactly two total departures before entry at 25 increased from 24.97% to 47.71%, 22.74 ± 11.70 points. That accounts for 95.3% of the increase in cells with fewer than three interior writes on this second panel. Comparator RLRLLLLLLRLR had none at exactly two. A conditional 90% prediction and a phase tolerance failed ([record](pruning-index/entries/NR-20261225-boundary-counts.md)). The timing comparison includes zero-visit cells. Neither these selected cells nor truncation identifies a causal mechanism for the exponent.

### 28 December 2026 · What happened after the second departure?

[Registration](https://github.com/timClicks/turmite-autoresearch/blob/fcd3d90000c63f8e5f0c303e2e9322280623b833/experiments/active/2026-12-fixed-exit/README.md) · [Full commands and updated account](../experiments/active/2026-12-fixed-exit/README.md). Run the locked release example 2026-12-fixed-exit-opportunities with experiments/active/2026-12-fixed-exit, then `uv run --frozen experiments/active/2026-12-fixed-exit/scripts/opportunities.py`. Two literal rules, PatchedAnt radius 2, 202612280101..116 each, second departures at areas [49152,98304) and [110592,221184). Equal starts, between-start sample SD.

[Third arrivals](https://github.com/timClicks/turmite-autoresearch/blob/fcd3d90000c63f8e5f0c303e2e9322280623b833/experiments/active/2026-12-fixed-exit/results/opportunities.csv). On RLLLRRLRRRLR waiting after 2^23 moves rose 18.86% → 62.66% (43.80 ± 6.26 points). Exactly one missed turn supplied 41.51 ± 6.04 points. Two or more supplied only 1.03% of the increase ([failed prediction](pruning-index/entries/NR-20261228-repeated-misses.md)). RLRLLLLLLRLR had only 0.280% waiting in the larger band. The fixed lag and prospective enrolment differ from the earlier depth sample.

[Same starts, joint timings](https://github.com/timClicks/turmite-autoresearch/blob/fcd3d90000c63f8e5f0c303e2e9322280623b833/experiments/active/2026-12-fixed-exit/results/adjacent.csv). Among large focal cells still waiting with exactly one miss at both 2^20 and 2^23, 91.73 ± 2.50% had no neighbouring departure between deadlines. In every start the median miss came three moves after the second departure. This forces two like turns then an unlike turn around a unit square. Can that turn sequence predict a long absence when sampled before the wait is known? The data establish neither permanent abandonment nor a growth law.

### 28 December 2026 · The earliest miss is a weak marginal predictor

[Registrations and commands](../experiments/active/2026-12-fixed-exit/README.md#reproduce-the-turn-forecasts) for the locked release examples 2026-12-fixed-exit-opportunities and 2026-12-fixed-exit-witness, arguments experiments/active/2026-12-fixed-exit and train/test/suffix for the first example, then the turns.py and suffix.py scorers under frozen uv. PatchedAnt radius 2, north, seeds 202612280101..116 training, 201..216 first test, 301..316 suffix check on both rules. Enrol on second departure at areas [49152,98304) and [110592,221184), observe turns on the next three moves, predict no third arrival through 2^23 from departure. Equal starts, sample SD.

[First test](https://github.com/timClicks/turmite-autoresearch/blob/3af780c64165a08322f67d9bb2d4332996d774cf/experiments/active/2026-12-fixed-exit/results/turn_test.csv). In larger RLLLRRLRRRLR territories, LLR or RRL missed the first chance. Compared with other paths still waiting at lag three the increase was 0.64 ± 0.69 points, against distance-two controls −0.22 ± 0.53. [Both margins missed](pruning-index/entries/NR-20261228-early-miss.md). Conditional on coarse age, area and boundary status the miss flag improved held-out Brier loss by .004144 ± .001181.

[Independent suffix check](https://github.com/timClicks/turmite-autoresearch/blob/3af780c64165a08322f67d9bb2d4332996d774cf/experiments/active/2026-12-fixed-exit/results/suffix_test.csv). One LLR of 11,760 and one RLR of 4,556 were overdue in the large focal band. RRL had 63.71 ± 6.67% still waiting. LR alone recovered 49.82% of full forecast gain ([both predictions missed](pruning-index/entries/NR-20261228-lr-deadline.md)). [Sparse replay](https://github.com/timClicks/turmite-autoresearch/blob/3af780c64165a08322f67d9bb2d4332996d774cf/experiments/active/2026-12-fixed-exit/results/turn_witness.csv) confirmed returns after 8,475,123 and 8,401,919 moves respectively. What local configuration produces an LR ending, and does it identify a particular stage of boundary growth? No causal or asymptotic conclusion.

### 28 December 2026 · The pre-L field predicts third arrival on one clock

[Study and reproduction](../experiments/active/2026-12-fixed-exit/README.md#reproduce-the-colour-forecasts). Run the release example 2026-12-fixed-exit-colours with experiments/active/2026-12-fixed-exit and train/test, then the locked uv scripts colours.py, local_colours.py and colour_replay.py as listed there. Both words start north with radius-two patches. RLLLRRLRRRLR training seeds 202612280201..216 and 301..316, RLRLLLLLLRLR 201..216, fresh tests 401..416. Area [49152,98304) and [110592,221184) at departure two. Observe one move later, just before LR. A 5×5 picture facing up contains both LR drivers.

[Scores](https://github.com/timClicks/turmite-autoresearch/blob/7c270b68ab83908aa34fa76fc90b2999fc41536d/experiments/active/2026-12-fixed-exit/results/colour_scores.csv). In the larger focal band 1,477 of 15,331 LR cells waited beyond 2^20. Compared with timing, boundary, visit mask, triple and the two driver colours, the 23 other colours improved Brier loss by .001783 ± .000782, 16 wins in 16 starts but below the [.002 target](pruning-index/entries/NR-20261228-colour-gain.md). All ± are between-start sample SD. Improvement over counts .001191 ± .000685. Improvement over positioned immediate instructions only .000058 ± .000450. At 2^16 the gain over the two drivers plus context was .018247 ± .002240. No average gain at 2^20 on the smaller focal or larger comparator panel.

[Post hoc replay](https://github.com/timClicks/turmite-autoresearch/blob/7c270b68ab83908aa34fa76fc90b2999fc41536d/experiments/active/2026-12-fixed-exit/results/colour_replay.csv). Of the 2^20 gain, 57.37% came from cells where the ant left the picture before returning. Can the exit position and heading carry that information into the next part of the trip? The association alone does not establish a mechanism or a return guarantee.

### 29 December 2026 · The same exit can lead to different waits

[Recipe and all contrasts](https://github.com/timClicks/turmite-autoresearch/blob/9d72a578d9128ea27c37e86d0ad611de8015102e/experiments/active/2026-12-fixed-exit/README.md#reproduce-the-crossing-forecasts). Run release example 2026-12-fixed-exit-colours for train, test, exit-check and exit-fresh, then the locked scripts exit_forecast.py and exit_matched.py as listed. Same training as above, large band only, test 202612290101..116. In 16,277 focal LR cases 2,386 returned inside the rotated 5×5, 13,891 left first, none pending at 64. Replay matched every direct stop. The first outside tile fixes the outgoing heading.

[Forecasts](https://github.com/timClicks/turmite-autoresearch/blob/9d72a578d9128ea27c37e86d0ad611de8015102e/experiments/active/2026-12-fixed-exit/results/colour_exit_scores.csv). Among exits on RLLLRRLRRRLR, 1,636 still waited at 2^20. On refitting, the surrounding colours improved Brier loss by .001054 ± .000747, the exit by .000043 ± .000232 (4.06% of the colour gain, 8/16 wins). Exact position beyond side added .000006 ± .000191. Colours after exit still gave .001124 ± .000824 (15/16). [All three criteria missed](pruning-index/entries/NR-20261229-lr-crossing.md). At 2^16 the crossing recovered 16.32%. On the comparator the 2^20 fraction was 20.87%, with noisy gains on the smaller sample. All ± are sample SD across starts.

[Exploratory check](https://github.com/timClicks/turmite-autoresearch/blob/9d72a578d9128ea27c37e86d0ad611de8015102e/experiments/active/2026-12-fixed-exit/results/colour_exit_matched.csv). Within the same start, triple, exit and lag the focal gain for adding colours was .000950 ± .000774 (14/16), or .000639 ± .000700 (13/16) for trips still out from the target after 64. A finite learner can miss interactions. Does the picture predict how long the first trip outside lasts, before any square inside can be read again? Or does the signal emerge on reading the altered patch after re-entry?

### 29 December 2026 · What can the field behind the ant predict?

[Reproduction](https://github.com/timClicks/turmite-autoresearch/blob/f82b430ea7e1199c2104c379bf67075c571118fe/experiments/active/2026-12-fixed-exit/README.md#reproduce-the-re-entry-forecasts). Use 2026-12-fixed-exit-colours in release mode for train, entry-train and entry-test and run entry.py train/test then entry_conditional.py with locked uv as linked. Same large-band training and pre-L geometry, 16 fresh 202612290201..216 starts per rule. From first exit until first landing inside the 5×5 the ant reads only outside. At fixed exterior and crossing, the interior cannot steer this part directly.

[Scores](https://github.com/timClicks/turmite-autoresearch/blob/f82b430ea7e1199c2104c379bf67075c571118fe/experiments/active/2026-12-fixed-exit/results/colour_entry_scores.csv). In 13,448 RLLLRRLRRRLR exits the 23 surrounding colours improved the forecast beyond B, crossing and exit lag. Mean Brier saving over 2, 4, 16, 64, 256, 4,096, 65,536 and 1,048,576 moves .005609 ± .001047 (16/16 wins). At 65,536 .001253 ± .000668 (15/16). Both registered tests passed. All ± denote between-start sample SD. RLRLLLLLLRLR (5,499 exits) had positive gains at 2 and 4, negative from 16 through 256, insufficient training positives later.

[Exploratory refits](https://github.com/timClicks/turmite-autoresearch/blob/f82b430ea7e1199c2104c379bf67075c571118fe/experiments/active/2026-12-fixed-exit/results/colour_entry_conditional.csv) for the 3,865 focal trips still outside at 64 gave a 65,536 gain .001721 ± .003051 (11/16). Early re-entry is predictable. Timing among prolonged trips remains uncertain. At 2^20 from exit, 1,307 of the 1,481 waits for the target had already seen at least one re-entry. The first outside leg cannot account for the entire wait in these cases. Next ask whether the pre-L colours predict agreement of the first two exterior turns away from corners, and how often the ant revisits the patch without reaching the target.
