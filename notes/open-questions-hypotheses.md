# Open questions: hypotheses before measuring

Written 2026-10-10 10:30 NZDT. Data in hand: probe_summary.csv (c, kappa, ...
per rule). No new measurements yet.

## Q1. Why is the ant well mixed inside its territory?

H1. Inside, the ant is a random walker in a random environment. Each interior
cell has been visited many times, so its colour (visits mod n) is close to
uniformly distributed and nearly independent of its neighbours'. The ant then
turns R with probability q = (number of R in the rule) / n on each step,
independently of earlier turns. That is a persistent random walk, and a
reflecting wall plus a symmetric walk gives a uniform stationary density.

Predictions:
- P1.1 Interior colours are close to uniform over 0..n-1, with weak
  neighbour correlation.
- P1.2 The fraction of R turns the ant actually makes is close to #R/n.
- P1.3 Turns are nearly uncorrelated, and the mean squared displacement grows
  linearly with lag, with slope (1 - a) / (1 + a), where a = (2q - 1)^2.
  (Derivation: each turn multiplies the velocity by +i or -i; the average
  factor is i(2q - 1), so velocities k steps apart correlate as
  Re[(i(2q-1))^k], which vanishes for odd k and is (-a)^(k/2) for even k.
  Summing gives MSD / lag = 1 + 2 * sum_m (-a)^m = (1 - a) / (1 + a).)
- P1.4 Mixing time across the blob ~ R^2 / D, which is much less than the
  time to grow, ~ R^3. So the walker has time to spread out.

H1' (for tethered, log-growing rules). Something breaks the random environment
near home, for example a colour field that is not uniform, giving an inward
drift. If the drift v is constant and diffusion is D, occupancy falls off as
exp(-r v / D), which matches the exponential profile already seen.
- P1.5 Tethered rules have a measurable inward radial drift, and D / v matches
  the decay length of their occupancy profile.

## Q2. Why is c about 0.44, and why does it vary?

H2. Edge cells are young: most have been visited once or twice, so their
colour is 1 or 2. On an edge cell the ant's turn is therefore set mostly by
rule[1] (and rule[2]), not by a random colour. If the low colours turn the same
way as colour 0 (R), the ant tends to curl back inside, so c is low. If they
turn the opposite way (L), the ant zig-zags outward, so c is high.

Predictions:
- P2.1 Among all rules, c depends strongly on rule[1] and rule[2], much more
  than on later letters.
- P2.2 Edge cells' colours are concentrated on 1 and 2.
- P2.3 A local model (an ant on a straight edge, cells beyond it blank, edge
  cells with the measured colour mix, interior colours uniform) predicts c per
  rule better than the random-heading estimate (fresh neighbours / 4).

## Added 2026-10-13 from the frontier work (see notes/frontier-results.md)

- Q3. Why do 556 tethered rules share only ~28 discrete home types (spread values equal to 0.3% across different rules and territories)? What invariant of the rule labels them?
- Q4. Why are the rare colours (6, 8, 10 / 0, 6, 8) the critical cells of the hard rules' homes, and are they rare in the other 112 rules of the same class?
- Q5. Is RRLLLLLLR (CV of A/t^(2/3) rising with t, alpha_w 0.38 +- 0.07) truly non-self-averaging, and with how many 'phases'?
- Q6. Why does the ant's visit density equal the rotor's cone 3 t/A (1 - r/R_eq) to a few per cent? A derivation would also fix the 2/3 exponent.
- Q7. Why is the ants' boundary width exponent (0.25-0.27 at 2^28) above the rotor's (0.13-0.16 under the same estimator)?

## Added 2026-10-13 (later) from `notes/frontier-2026-10-13-results.md`

Answered or sharpened there: Q3 (no single rule feature labels the home types: A5), Q4 (rare colours are rare in 99.8% of tethered rules and 5% of blob rules, but the self-healing explanation is reversed: the most-visited cells hurt most: A6), Q5 (RRLLLLLLR: CV rises through 2^29, unimodal; rising CV occurs in ~5% of random rules, mostly RLLL-prefixed: A7), Q6 (cone follows from uniform occupancy + the exponent, and correctly fails on a random background: A3), Q7 (ants 0.24 vs rotor 0.13 still falling, ants trend inconclusive: A4).
New, unexplained:
- Q8. RLRLLL (an item-4 "core" rule) leaves a 32768 board at ~1.3e10 steps with no highway: an ~1e4-cell thin structure along the edge (bounding box 3,377 at 1e10, 18,175 at 1.3e10). What is it, and are the other "escaped without highway" cases (4.6% of the 10^10 survivors, 1.2% in (1e10, 1e11]) the same thing?
- Q9. The tether of RRRRRLLLLLL is intermittent in age: a fresh ant started from the 2^25 field at home heading north is not tethered (near_home 0.061) while 2^22, 2^24, 2^26 are (0.43, 0.47, 0.36). What state does the original ant carry that the field plus "home, north" does not?
- Q10. In the rotor with north-biased arrows (C2b/C2c) the territory width at 2^28 grows +25% at bias 0.15 and 2.6x at 0.25, while kappa and c change by < 10% and the width exponent not at all. Which factor of the identity dA/dt = c kappa P/A carries the amplitude, and why does the area exponent rise (0.715 to 0.787) while the width exponent does not (elongation untested)?
- Q11. Why is the area-exponent ICC across rules (0.34) so much larger than the width-exponent ICC (0.12) (B2)? Rule identity matters for area but little for width.
- Q12. The 3D ants' extent exponent is 0.234 and volume exponent 0.771 at 2^28-2^32, so volume/extent^3 is still rising as ~t^0.07: what is the 3D limit shape (D2)?
- Q13. Why does the corruption of the most-visited cells hurt most, with rare colours doubling the damage at equal visit quartile (A6)? How much of "visit rate" is just distance from home?
- Q14. Does contiguity reduce the damage per critical cell (patch ~0.65x the loss per rare cell of a swap, E4), or is that a location effect?
- Q15. The census "builders" (304) are mostly non-highway frame builders with steps per bounding-box cell ~2-6; are they one class, and does it match the sqrt(t) turmite cluster (D1)?
- Q16. The late-highway onset rate fell from 4.7% to 1.25% per decade at 1e10-1e11 (B5): is the set of late highways finite, and what is the distribution of onset times within a prefix family? **[Corrected 2026-10-21: 22 of the 38 (1e9,1e10] and 4+ of the 16 (1e10,1e11] "highways" are board artefacts; genuine yields 1.98% and 0.68-1.64% (1.64% if the 7 pending rechecks confirm); see `experiments/archive/2026-10-late-highway-board-check/README.md`.]**

See `notes/research-frontier-2026-10-13-pm.md` for the Phase 3 hypotheses, tests, and pre-registered predictions addressing Q8–Q16 and the open mechanisms of kappa.

## Added 2026-10-15: independent-area cutoff test

The cutoff–kappa lead survives assigning area matching, kappa and cutoff to
three disjoint seed groups: concordance 0.730 [0.605,0.842] at k=22 and
0.757 [0.617,0.881] at k=25, 44 rules, rule-bootstrap intervals (2000 draws,
seed 20261016). Registered thresholds held; synthetic controls passed. Recipe:
`uv run experiments/archive/2026-10-independent-area/scripts/analyse.py`;
[registration, caveats and next test](../experiments/archive/2026-10-independent-area/README.md),
[output with provenance](../experiments/archive/2026-10-independent-area/results/analysis.json).
This rules out shared-trajectory area matching as a sufficient explanation;
it does not remove noisy-area confounding or establish causality. The earlier
noise-floor gate remains failed. Open: does cutoff predict kappa at truly
fixed area in new trajectories, and can an intervention separate cause from
two responses to the same field property?

Prospective follow-up avenues, recorded 2026-10-15:
[fixed-area sampling, cycle accounting and mutation-to-tail tests](cutoff-research-avenues-2026-10-15.md).
These are research proposals; detailed predictions and analysis choices must
be registered in experiment READMEs before new measurements.

## Q8 follow-up, 2026-10-15: registered archival comparison
[G1 README](../experiments/archive/2026-10-g1-ribbon-breakout/README.md) and
[append-only notebook](../experiments/archive/2026-10-g1-ribbon-breakout/NOTEBOOK.md)
record the test and failed transfer prediction. RLRLLL has efficient, elongated
new-cell window boxes in 281/298 complete breakout windows, versus 0/676 before
onset; median efficiency 4.022, transverse box 54 cells. The original <=12-cell
prediction fails. This does not establish a period or a surface-wave mechanism.
Across completed census chunks, 0/37 earlier and 0/3 later no-highway escapes
have global box aspect >=2, falsifying the >=75% transfer prediction. Global
boxes are insufficient to test local ribbon dynamics (recognised highways also
usually have nearly square global boxes). Later census coverage is 324/732,
not complete; RLRLLL's later chunk is unfinished. Local-window comparison of
RLLLLRRL, RLLLLRLRRL and RLLLRLRLLL remains the discriminating next test.
Reproduce: `uv run experiments/archive/2026-10-g1-ribbon-breakout/scripts/compare_survivors.py`;
JSON and per-rule CSV in that experiment's results include input hashes.

## Appended 2026-10-15: open items left by the experiments closed that day (nothing here has been measured)

- **kappa at matched area (`experiments/archive/2026-10-kappa-matched-area`).** A residual rule effect on the excursion cutoff at fixed area is not established: 2 of 3 registered noise-floor
  criteria failed. Open and unregistered: rule-level regression of ln_ratio on the kappa residual given ln A with rule random effects, split seeds, all 44 rules, no matching.
- **Prefix effect on kappa (`experiments/archive/2026-10-kappa-rule-space`, W3c).** The size-controlled gain of the prefix-8 lookup replicated on stationary rules (+0.240, CI 0.148-0.347) but is ~0 in the all-rules
  cohort when trained on all census rules (+0.031 / +0.042 on stationary test rules); stationary-trained it is +0.240. Open: does the non-stationary census tail simply degrade the lookup (w3c_cross.txt, exploratory), or is the prefix effect specific to stationary dynamics? Not run: W5 (area-matched bulk fingerprint), an area-matched W6 mutation scan, the 200-base W6 (about 8 CPU-hours, needs a registered addendum).
- **Ants' wide edge (`experiments/archive/2026-10-hull-width`).** The extra width carries 2-6x the long-wavelength power of the rotor, but the high-wavenumber deficit and a rotor-stability control failed. Open: real-space S(dtheta), band power versus k
  (needs a rerun that dumps r(theta) at k = 24..30), larger census-sampled rule set.
- **Crystal rules (`experiments/archive/2026-10-crystal-rules`).** Ray motifs are not one rigid colour motif (P2 falsified); most ray length is an alternating-turn staircase (~2 steps/cell) over a background whose alternate cells carry opposite-turn colours (exploratory, sublattice picture not verified; unrelated to the 50-86 steps/cell colour-2 ground highway). Open and not run: ray transplant onto reset/shuffled
  background, ray-end knockouts, spinner isolation, exact periodicity of the ground highway, what ends a ray, why the sweep builds ground 2, why the opposite-turn two-sublattice background forms.

## Added 2026-10-15: crystal ground-phase intervention

The registered local colour-2 reset failed its strong staircase-disruption/termination predictions in all three crystal rules (16 paired states each). Reset to blank advanced geometric termination in 3/16, 6/16, 8/16 states, while mean full-window alternating-turn fractions increased; phase advance to 3 never advanced termination. Colours 2 and 3 specify the same turn, limiting that control to revisit effects. See [protocol, commands and caveats](../experiments/archive/2026-10-crystal-rules/README.md#s2-phase-reset-results--2026-10-15-2123-1300) and [generated summary](../experiments/archive/2026-10-crystal-rules/results/phase_summary.txt). Open: are ray ends caused by specific encountered defects rather than the abundant ground phase? A targeted endpoint intervention with explicit exposure measurement remains unrun.

## Research priorities for the paper, 2026-10-15

[Paper-gap research avenues](paper-gaps-research-avenues-2026-10-15.md) records
prospective fixed-area prefix tests, complete boundary/interior time accounting,
paired mutation challenges, crystal edit-exposure and endpoint tests, edge-profile
mode persistence, and stronger forecast baselines. These are proposals, not
preregistrations or new measurements. The first priority combines fixed-area
sampling with episode accounting to distinguish prediction from mechanism.

### Kappa prefix robustness follow-up (2026-10-15 22:40 +13:00)
The [prefix audit](../experiments/archive/2026-10-kappa-rule-space/README.md#prefix-audit-addendum) retains the W3c stationary lead: five-fold lookup encoding plus a five-knot nonlinear ln A(22) control gives +0.201 held-out R2 gain [0.103,0.311] on 162 rules, seed 20261015 and 2000 rule bootstraps. Removing five largest positive contributors leaves +0.150. All-rules gain +0.041 [-0.018,0.103] remains weak. This is an audit of inspected data, not fresh confirmation or a mechanism; one area snapshot may leave growth-history confounding. Reproduce with uv run experiments/archive/2026-10-kappa-rule-space/scripts/prefix_audit.py; input/source hashes in results/prefix_audit.json. Next discrimination: matched-area mutation intervention with early-colour exposure measurements.

## Kappa mechanism plans — 2026-10-15, prospective

[Mechanism brainstorming](kappa-mechanisms-2026-10-15.md) separates four live
possibilities: excursion survival mass, prefix-dependent fresh-cell return
kernels, sparse directional return gates, and field maturation. Each now has
an experiment scaffold with draft predictions, controls and a handoff. Start
with tail-budget and age observations; gate interventions depend on reliable
predictive evidence. These are plans only, not new results or registrations;
all earlier failed predictions retain their verdicts.

### Tail budget / field age instrument pilots — 2026-10-15 23:38 +13:00

See the [mechanism continuation](kappa-mechanisms-2026-10-15.md#instrumentpilot-continuation--2026-10-15-2338-1300)
and the [tail](../experiments/archive/2026-10-kappa-tail-budget/results/REPORT.md) /
[age](../experiments/archive/2026-10-kappa-field-age/results/REPORT.md) reports.
Both observation-only instruments now pass reference and synthetic accounting
checks. All primary bands were reached; two drifting rules miss the largest
age band. Reserve and original age cohort support gates fail. Median log age
has weak small-band seed-half precision. No T1/T2/A1/A2/A3 scientific prediction
has been tested; neither mechanism is established or retired. Next: calibrate
and freeze actual estimators and role/fold manifests, add state checkpoints,
and resolve cohort/precision/cap choices without dropping inconvenient rules.

- **kappa uniform reference (2026-10-16, `experiments/archive/2026-10-kappa-uniform-baseline`).** The probe's kappa for a uniform-by-construction walker is ~1.11, not 1 (window-mean B/S over end-of-window P/A). Paper line "kappa < 1 below uniform" should be restated relative to 1.11. Still open: why the ants sit near 0.81× this reference (rotor and memoryless ratios need their own a, β); no mechanism established.
- **kappa walker references (2026-10-19, `experiments/archive/2026-10-kappa-walker-reference`).** Each walker against its own `kappa_unif(a, beta)`: memoryless (rw, pw:q) a ~0.92, beta ~0.91, reference 1.02-1.03 (not 1.16; beta is ~0.9, not 1/2), ratio 1.24-1.32; rotor ratio 1.69 (k=12..22) / 1.80 (20..26); mean-field 1.01; noisy rotor (EPS 0..1, 8 seeds, k=12..22) 1.69, **2.59 at EPS 0.01**, then 2.41/2.11/1.84/1.62/1.42/1.31/1.26. No walker is below 1.26 versus ant median 0.81 (single run, IQR 0.66-0.96). Registered (i) monotone and (iii) a <= 0.75 up to EPS 0.1 FAILED (a is 0.87 at EPS 0.01; EPS<=0.05 runs drift). Window caveat: census kappa is the last window k=26; noisy walkers escape 8192 boards before 2^26. Open: why ants are low (no walker reproduces it); memoryless at census-matched windows not run. Reproduce: `scripts/run.sh`, `scripts/run_nrotor.sh`, `scripts/analyse*.py`.

- **kappa residual vs cutoff ratio, rule-level mixed model (2026-10-16, `experiments/archive/2026-10-kappa-cutoff-mixed-effects`).** Registered random-intercept REML (own implementation, calibrated on synthetic data and a label-shuffle control), all 44 rules, kappa/ln A from even seeds and ln_ratio from odd seeds, seed 20261016. The registered hypothesis FAILED: standardised effect -0.275 (k=22) and -0.194 (k=25) vs the registered <= -0.30; permutation p 0.020 / 0.096; held-out dR2 +0.118 / +0.073 but bootstrap fraction positive 0.875 / 0.866; pooled-k slope ~0. The sign is negative everywhere, but the matched-pair 76-82% overstated it. ln_ratio is heavy-tailed (a minority of rules has seed sd 2-4 in ln_ratio) and the Gaussian model is misspecified. Post hoc (unregistered) the 27-29 rules with stable cutoffs meet every threshold (Std -0.43 / -0.39); that needs a registered replication (k=23, 24) before it counts. No T2 on this basis. Reproduce: `uv run experiments/archive/2026-10-kappa-cutoff-mixed-effects/scripts/{calibrate,fit,posthoc}.py`.

### Kappa prefix-exposure confirmation — 2026-10-16 (`experiments/archive/2026-10-kappa-prefix-exposure`)
Registered and run (10752 specs, 24 bases x 7 arms x 64 seeds; 10 informative validation bases). The early-letter effect on B/S at fixed area replicates on fresh mutants (P3: ratio of median |d ln B/S| early/late 9.0, CI 1.27-27.6) and is sign-mixed in kappa (P5: 47% positive, mean -0.11 vs median |shift| 0.33), as W6m found. The fresh-cell long-excursion launch rate does NOT carry it out of sample: P1 FAILED (held-out R2 0.105 vs 0.20, CI -0.21..0.32). P2 (exposure features over position) FAILED on its interval bar: delta R2 +0.215, CI [-0.002, 0.281]. Open: is the exposure gain real (needs more bases), and why do early mutants fail to reach the band more often (valid 0.82 vs 0.73-0.93)? Details and caveats in the experiment README.

- **kappa prefix decoded to a leading run (2026-10-16, `experiments/archive/2026-10-kappa-prefix-decode`, exploratory, post hoc).** On the ln A(22)-spline residual, stationary rules, the prefix-8 lookup (+0.20 held-out) is beaten by one number, the length of the opening same-letter run (+0.33 [0.24,0.44]); residual rises ~+0.1 ln kappa per leading step in census and pool alike; letters 9+ and rule length/R-fraction carry nothing. Registered D1 (additive fails) and D5 (tree splits late) FAILED; own-prefix-rule hypothesis recovers only 22-69%. Caveats: lead run vs ln A(22) corr -0.56 (growth-history confound possible), A-series chosen on scored data. Next: registered fresh-rule test and fixed-area leading-run mutation dose-response.

### Kappa return gates, Stage 1 — 2026-10-16 (`experiments/archive/2026-10-kappa-return-gates`)
Registered and run: incremental rim/interior depth instrument (oracle-tested), 24 rules x (64 predictor + 32 target) seeds, bands A = 32768 and 131072. Adding two gate features (crossing-location concentration g1, exit-heading return spread g2) to a 4-feature depth-profile baseline did NOT improve held-out-seed boundary occupation: DeltaR2 -0.039 [-0.118, +0.006] and -0.0004 [-0.033, +0.031] (criterion +0.10, plus bootstrap and permutation). Verdict UNINFORMATIVE, not a clean rejection: the baseline (which excludes boundary occupancy itself) already has held-out R2 0.88 / 0.95, so band 1 has no headroom, and g2 fails split-seed reliability at band 0 (0.56). Open: which independent, pre-window quantity can explain what the depth-profile ratios (essentially the time budget) reproduce? Gates are neither supported nor retired; G2 (matched gate/non-gate edits) is unrun and should not be launched on this evidence. Edge case reported: 3 predictor runs with 2-6 events gave a NaN null (sensitivity: same conclusion).

### Kappa leading-run effect: fresh test and mutants — 2026-10-16 (`experiments/archive/2026-10-kappa-leadrun-fresh`) — **read with the 2026-10-19 reconciliation at the end of this file: the fixed-area lead slope is reproduced by a collider model with no direct effect**
- Replicated out of sample on 176 fresh, lead-stratified stationary rules (13-14 letters): held-out R^2 gain +0.65 [0.50, 0.83] over a ln A22 spline; slope +0.152/step [0.130, 0.174] (census fit +0.195); same slope within ln A tertiles and by rule length; a refit-on-shuffle null gives ~0 (max +0.06). The slope is concave in lead (leads 1-3 +0.235, 1-4 +0.197), and retention falls at lead 6 (0.40 kept), so lead >= 5 is selection-exposed.
- Mutants (257 pairs): shortening the lead lowers ln kappa by 0.20 at unchanged area; control flips at index >= 8 do nothing; extending the lead lowers ln kappa only -0.06 (not significant) because it also lowers ln A22 by 0.29 and ln kappa follows ln A22 with coefficient ~1. Registered M1 and M2 failed as stated; the regression slope on lead (+0.158) matches the cross-section.
- Open: ln A22 is a post-treatment mediator, so "at fixed area" estimates are not clean causal effects; is kappa nearly redundant with early area (coefficient ~1)? Does the letter at index k, rather than run length, carry the effect? Needs flips that leave early area unchanged or a kappa defined on late windows only.

### Growth-clock audit: fresh constant-composition families — 2026-10-16

[Registration and results](../experiments/archive/2026-10-kappa-growth-clock/README.md):
64 fresh 14-letter rules, 16 suffix families x leads 1..4, four fresh patch seeds
202610160701..202610160704, probe 24 4096. The early-versus-current-area test is
**UNINFORMATIVE**: only 7/16 complete families at k=21,22,23 versus the registered
12-family gate. There were 45/256 eventual board escapes; qualifying rules by
lead were 16/9/15/13. P1/P2 were not fitted or scored. No mechanism verdict follows;
the growth-history question remains open. A follow-up must diagnose censoring on
this same cohort rather than replacing missing families. Release/GPU tests,
four byte-identical CPU/GPU spot checks and synthetic regression calibration pass.
Reproduce with the experiment's scripts/{sample.py,run.sh,analyse.py}; per-seed
status and source/input hashes are published in its results/.

### Kappa square-loop test (H-loop) — 2026-10-16 (`experiments/archive/2026-10-kappa-square-loop`): FAILED, dead at this scale (premise questioned by the 2026-10-19 reconciliation at the end of this file)
Registered mechanism: a longer opening same-letter run raises kappa because the ant circles in 2x2 loops on young frontier cells. Instrument (loop counters on the probe stepping loop; identity to `probe_walker`, path-reference, exact PersistentWalk fractions, 1-vs-6 threads) then one run of the parent's 300 rules x seeds 601..608 (176 stationary) plus the 3336 parent mutants. **P2 failed**: the total loop-step fraction (16-26% of all steps, nearly seed-independent, ICC 1.0) is not monotone in lead and the within-ln A22-tertile Spearman is +0.50/+0.40/+0.17 (< 0.5 needed). **P3 failed** on the frozen interior-only mediator (b1/b0 = 0.96 [0.91, 1.00], leads 1-4: 0.98; needed <= 0.5); C1 failed with the wrong sign for lead-colour laps (1.13); P4 failed (loops are not concentrated on the boundary: median ratio 0.78, needed >= 2); C3 failed (Spearman 0.22 on 154 pairs, unpowered). Lead-colour laps rise monotonically with lead but are at most 1.6% of steps at lead 6. Only a boundary-based mediator removes part of the lead coefficient (0.73), and that one is nearly B/S by construction (accounting). Caveats: this is the cohort where the lead effect was found (mediation is legitimate, not a replication); loops of other shapes (period 6/8) and loops earlier in the run were not tested. The lead effect remains unexplained; the surgery experiment was not started.

- **kappa/kappa_unif target is a distribution (2026-10-18, `experiments/archive/2026-10-kappa-uniform-baseline/results/census_spread.txt`).** Over 2185 stationary blob rules (single run each) kappa/kappa_unif has median 0.81, geomean 0.79, 5-95% range 0.44-1.33; 20% of rules are >= 1. The reference is rule-independent (1.105, sd ln 0.004). So "why 0.81x" is two questions: the location of this distribution and its spread (sd ln 0.35, partly single-run noise). Do not treat 0.81 as a constant to derive.
  *Update 2026-10-20 (post hoc synthesis, `experiments/archive/2026-10-kappa-spread-budget/`):* of the single-run variance of ln kappa, about 0.15 is start-to-start noise (ICC 0.851), 0.47-0.54 is predicted by the first eight letters (held-out prefix-8 R^2 0.55-0.63 times the ICC), and 0.31-0.38 is rule-determined but unexplained. Rough to about +-0.1; three cohorts; no uncertainty propagated. The location (about 0.8 x kappa_unif) is not addressed.
  *Registered follow-up 2026-10-20 (`experiments/archive/2026-10-kappa-spread-features/`, F1-F4 all held):* held-out R^2 of ln kappa on 162 fresh stationary rules is +0.62 for the first-8-letter lookup, -0.11 for the last 8 letters and +0.08 for composition; composition adds +0.008 to the prefix. The predictable part is specific to the start of the string. Which prefix feature matters, and the unexplained third, remain open.
  *Registered follow-up 2026-10-20 (`experiments/archive/2026-10-kappa-prefix-runs/`, H1-H3 failed, H4 held):* run-structure keys of the opening give held-out R^2 -0.004 (lead alone), +0.25 (first two runs), +0.34 (three), +0.48 (four), against +0.62 for the 8-letter prefix. The lead has no unconditional predictive power on the fresh rules, consistent with the 2026-10-19 reconciliation (the lead association is at fixed area and reproduced by the area collider); the prefix signal is distributed over the opening. Caveat: run keys and letter-prefix keys differ in granularity and no group-count control was run.
  *Registered follow-up 2026-10-20 (`experiments/archive/2026-10-kappa-prefix-ablation/`, A3 failed):* ablating letter j of the 8-letter lookup costs held-out R^2 of 0.00 (j=1), 0.23, 0.26, 0.35, 0.40, 0.29, 0.22, 0.07 (j=8) from 0.624; a permutation control with fixed group count agrees. The information is spread over roughly letters 2-7 and not front-loaded. The lookup is a conjunctive key, so this does not separate main effects from interactions.
  *Registered follow-up 2026-10-20 (`experiments/archive/2026-10-kappa-prefix-additive/`, B2 failed):* held-out R^2 is +0.11 for an additive letter-by-position ridge model, +0.35 with all pairwise products, +0.62 for the 8-letter lookup. The signal needs higher-order interactions among letters 2-8, or equivalently family membership; the design cannot separate those (prefix families overlap between train and test; ridge penalty untuned).
  *Registered follow-up 2026-10-20 (`experiments/archive/2026-10-kappa-prefix-family-holdout/`, D2 and D3 failed):* holding out whole 6-letter prefix families (43 families, 8-fold CV on 2185 census rules), pooled out-of-fold R^2 against the training mean is -0.16 for the 8-letter lookup (0.59 under random CV), -0.69 for the pairwise ridge (0.30) and -0.16 for the additive ridge (0.11). The prefix signal is family membership (rules sharing an opening behave alike), not a letter-level rule that transfers to unseen families; consistent with the paper's caveat. Caveats: few, uneven families; held-out family means differ from the training mean.

### Leading-run kappa effect: fresh rules and single-flip mutants — 2026-10-16/18 (`experiments/archive/2026-10-kappa-leadrun-fresh`) — **see the 2026-10-19 reconciliation at the end of this file**
Part A (300 fresh lead-stratified rules, 176 stationary): the opening same-letter run predicts ln kappa out of sample and at fixed ln A(22) (L1 gain +0.651 [0.498, 0.828]; shuffled-label null ~0; slope ~0.15 per lead step, concave in lead). Survivor selection is a caveat (stationary share 0.68 at lead 1 vs 0.38 at lead 6).
Part B (417 single-flip mutants of 157 bases, 257 kept-and-stationary pairs, run 2026-10-18 after the 2026-10-16 launch died at 600/3336): M3 HELD (shortening the lead: d ln kappa -0.198 [-0.290, -0.110], area unchanged). M1 and M2 FAILED as registered (extend arm -0.062 [-0.152, +0.025]; extend minus late-flip control -0.056 [-0.159, +0.040]) because lengthening the lead also cuts ln A22 by ~0.29, which cancels the kappa change. Per the README's criterion, causality is NOT established; an earlier "causal at matched area" write-up was withdrawn (bd8c489). Caveats: ln kappa contains ln A, retention differs by arm (extend 0.53), pooled CIs ignore shared bases, no arm flips an early letter without changing the lead. Open: why lengthening the lead shrinks the pattern but shortening it does not; next test (proposed, not registered) is an early flip that leaves the lead unchanged, area-adjusted. Reproduce: `uv run experiments/archive/2026-10-kappa-leadrun-fresh/scripts/analyse_mutants.py`.

### Kappa chiral-edge hypothesis refuted; lead sets c — 2026-10-19 (`experiments/archive/2026-10-kappa-chiral-edge`)
Registered hypothesis: the opening same-letter run acts on fresh ground (young edge cells) as a chiral edge layer and raises kappa. Stage 1, within-necklace (cyclic rotations, composition fixed; census, 536 necklaces / 2358 blob rules): slope of ln kappa on lead -0.007 [-0.037, 0.017] (stationary +0.044 [0.027, 0.060]); N1 and N4 FAILED. The cyclic-maximum-run alternative also failed (wrong sign); census-wide ln kappa on lead has R^2 0.001, so the cross-sectional "lead effect" exists only conditional on ln A(22). What does hold: within a necklace the opening run sets c, the births per boundary step, almost deterministically (ln c slope -0.243, R^2 0.83). Stage 3 (registered): 1/c = 1.363 + 0.696 lead fitted on 2185 census rules predicts 176 fresh rules at R^2 0.877, median relative error 4.1% (C1, C2, C3 held; naive 2x2-loop picture a = 0, b = 1 rejected; C4 failed: prefix lookups keep gaining out to 8 letters). Mechanism of a ~ 1.36, b ~ 0.70 unexplained. Open: reconcile with the leading-run M3 (conditional-on-area effect); sbg dose-response of the c law (unregistered, not run). Reproduce: `uv run experiments/archive/2026-10-kappa-chiral-edge/scripts/{necklace_lead,cyclic_run,c_by_lead,c_law,c_explore}.py`.

### Mechanism of the c law; kappa's fixed-area "lead effect" is a collider artefact — 2026-10-19 (`experiments/archive/2026-10-c-law-mechanism`)
Held (registered): c is a property of the rule on fresh ground. A flat torus band with an i.i.d. interior reproduces census c rule by rule (60 rules, corr^2 0.999, median ratio 0.998, 1/c = 1.399 + 0.678 lead); an all-zero, young-only or old-only interior changes it by ~0.3%. The tracer (`src/edge_trace.rs`, exact vs `probe_walker` and a brute force) gives rotor c 0.4977 (notes 0.498) and random walk 0.448. Little's law: 1/c = mean boundary reads per born cell (holds to 1.6%); 78% of circulating reads return after exactly 4 steps (2x2 loops); runs of consecutive births never exceed 3. Sparse background (`SparseBgAnt`, 60 rules): the lead slope falls 0.68 -> 0.45 by density 0.2 (0.29 among survivors at 0.4), a parameter-free single-cell rotation mixture predicts it (R^2 0.87); above density ~0.7 the ant leaves the board, so the d = 1 test was impossible. Kappa: with ln A22 determined by c and kappa (ln A22 = 11.45 + 0.687 ln c + 0.807 ln kappa, resid sd 0.09), conditioning on ln A22 reproduces the "+0.15 per lead step at fixed area" with no direct effect (null +0.145 vs observed +0.148) and it vanishes given ln c (+0.014 [-0.045, 0.062]); the E/S area asymmetry of the leading-run mutants follows from the c law (g = 0.81). Lead-preserving early flips: mean d -0.007 [-0.078, 0.060] (177 pairs).
Failed (registered): flat-plateau picture of circulating reads (D1-D4), geometric birth chains (C1), the 5-parameter transition kernel K4 (validation R^2 0.80 vs 0.90), band c > blob c (S5), B5; B1 untestable. A 3-parameter survival kernel K3 beats the lead law out of sample (0.785 vs 0.711 on 378 new rules; fresh 0.913 vs 0.877) but not the 8-letter lookup.
Still open: a = 1.4 and b = 0.68 are not derived (lead candidate: loop-formation probability x 4 steps per revolution / births per chain, decomposition 55% lag-4 returns, 13% other short, 32% long/first); why letters 5-8 matter; whether kappa has any lead-specific effect (single early flips move it by about +/-0.2 with sign set by letter direction, post hoc; S and E arms are direction-confounded). Reproduce: `experiments/archive/2026-10-c-law-mechanism/README.md`.

### Reconciliation: what the c-law result does to the lead-effect notes above — 2026-10-19 (appended at merge; nothing above was rewritten)
The sections "kappa prefix decoded to a leading run", "Kappa leading-run effect" (both versions), "Kappa square-loop test" and the loop-surgery scaffold all treat the association between the opening same-letter run (lead) and ln kappa **at fixed ln A22** (+0.15 per step) as a candidate effect to explain. `experiments/archive/2026-10-c-law-mechanism` (Stage 4, registered 19:03 before computation) tests the alternative that it is conditioning on a collider: ln A22 = 11.45 + 0.687 ln c + 0.807 ln kappa (residual sd 0.092 on the 176 fresh rules), lead moves ln c (-0.20/step) and not ln kappa (-0.022/step marginal), so conditioning on ln A22 forces ln kappa upward with lead.
- **Held, registered:** Q1 (observed +0.148 vs null with no direct effect +0.145 [0.137, 0.153]), Q2, Q3 (adding ln c: lead coefficient +0.014 [-0.045, +0.062]), Q4 (Part B dA = g(dc + d), g = 0.805, arm means within 0.04), P-1 (lead-preserving early flips: mean d -0.007 [-0.078, +0.060], 177 pairs). P-2 failed. I re-ran 4a/4b from the committed inputs at merge time and reproduced these numbers exactly (4c was not re-run: its probe dumps are not in the tree).
- **Consequence for the notes above:** the fixed-area lead slope is not evidence of a direct lead effect on kappa; it is reproduced by a model with none. What remains of "lead matters" is lead -> c (the c law, 1/c = 1.36 + 0.70 lead, mechanism still partly open). The M3 drop (S arm, -0.198) is **unexplained**: it is a total effect, not conditioned on area, and the post-hoc flip-direction split (L>R +0.15, R>L -0.21) cannot be separated from lead in the S/E arms.
- **H-loop and loop-surgery:** both were designed to explain the fixed-area lead effect. The square-loop failure (P2) stands as measured; its premise is now itself in doubt, which strengthens the decision not to run surgery. A mediator test for a collider-induced association was never going to find a mechanism.
- **Not established by the c-law work:** that lead has *no* direct effect (bound |b| below about 0.06 per step given ln c, one cohort, survivor selection, kappa measured at one window); the flip-direction dependence; the origin of a = 1.4 and b = 0.68.
- **Before citing the lead effect anywhere (paper, blog, new experiments):** cite it as a *predictive* association conditional on area, not a causal or mechanistic one. The paper's prefix-lookup claim (main.typ, "conditional transport predictor") is worded as prediction and is not contradicted; any sentence that says lead *raises* kappa is not supported. Read `experiments/archive/2026-10-c-law-mechanism/README.md` Stage 4 first.

### Prospective local renewal scaffold — 2026-10-20

[Local renewal experiment](../experiments/active/2026-10-c-law-renewal/README.md):
selected follow-up for the unexplained c-law coefficients and letters 5–8.
Proposes a local boundary-event reward model, challenged by composition- and
lead-preserving swaps, held-out families, return-budget predictions and a
history-augmented alternative. Design generation is available; ordered-event
instrumentation and scientific analysis are not implemented. Calibration and
an excluded pilot must precede a dated model freeze and main measurement.
Draft predictions only; no new scientific evidence or claim about kappa.

#### Local renewal instrument and pilot — 2026-10-20 00:52 (+13:00)

The [recorder and pilot](../experiments/active/2026-10-c-law-renewal/README.md)
now exist (evidence revision `e81f2385199b7e005df883bf0e3627b113740cd4`).
Ordered states match a sparse path oracle and aggregate tracer. Rotor/rw
controls pass (8 seeds each, c means 0.497504/0.446602, between-seed sd
0.000467/0.008122, no escapes); synthetic stationary-reward solver calibration
passes, but the ant backoff model is not implemented or calibrated.
The excluded pilot's common-horizon gate fails: 0/4 complete families at
every k=22..26, only 2/24 individual runs usable at k=26. No main outcomes
opened and no P1–P4 verdict. Reproduce with `scripts/run_pilot_all.sh`,
`scripts/pilot_diagnose.py`; per-run hashes, commands, seeds and failures in
that experiment's `results/`. A registered support diagnostic on the same
excluded pilots is pending; it cannot rescue the failed sampling gate.
The exact immediate birth predicate is already local (turn plus fresh mask).
The open mechanism is the distribution of local states; a pooled kernel must
respect target-rule-compatible successors rather than borrow target counts.

#### Rich-state lookup lacks pilot transfer support — 2026-10-20 00:59 (+13:00)

Registered diagnostic complete, evidence revision
`0fa4db2807247a2214fbcd433876d6062ba83e37`, same 24 excluded runs and k=26.
Counts-mode summaries reproduce the original runs exactly; flow and reward
checks pass. S0/S1/S2 all have 100% unseen read mass in every held-out pilot
family run. Eight turns plus patch, omitting source colour, still has median
94.44% unseen mass; current turn plus patch has median 2.26%, maximum 7.46%.
This establishes a feasibility problem for the proposed lookup in this
pilot, not a rejection of all local mechanisms or a main-cohort score.
Reproduce: experiment `scripts/support_probe.py`; compact evidence and hashes
in `results/support_report.json` and `results/pilot_support/`. The failed
common-horizon gate stands. Main P1–P4 remain untested. Next proposal:
compositional target-rule updates with learned missing patch/return conditions,
requiring its own calibration, sampling revision and frozen predictions.

#### Finite short-phase memory is insufficient with a uniform exterior — 2026-10-20 01:34 (+13:00)

Registration/code `c826721c2591201c45efeca9900abac5f8f4f841`; outcomes and
recipes `a878d5e9acc3411fa0a3b745d66a8e3a552e6ee8`,
[experiment](../experiments/active/2026-10-c-law-renewal/README.md). Four excluded
base rules, two seeds, full plus five uniform cache radii and r=4 zero reset.
New prospective clock: 2048 warmup + 8192 measured boundary reads, cap 2^28.
Window/path/cache oracles and full release tests pass; rotor/rw clock controls
pass with means 0.500748/0.462433 (8-seed sd 0.003133/0.006132), but rw is
0.015830 above its earlier fixed-time mean, so finite-window bias remains.

Exact deduction: a quarter-turn return of k steps has maximum coordinate
excursion <=k/4. Radius-r phase eviction therefore requires lag >=4(r+1).
r=4 preserves every <=16-step source phase. Nevertheless both uniform r=4
and r=8 FAIL registered M1/M2 (8/8 eligible pairs): median |ln c ratio|
0.012054/0.012623 but maximum 0.298926/0.276185; median largest budget errors
0.248662/0.200881 (limit .20, latter narrowly fails). Zero reset caps in 6/8;
M3 has only two defined comparisons and is UNINFORMATIVE, not a prior test pass.

In RRRRLLRRLLLLRR, r=4 c is 31–35% higher in both seeds (24–26% fewer reads
per birth). Exploratory decomposition loses 1.63/1.59 long reads per birth
and gains 0.51/0.47 lag-4 reads, net -0.95/-1.05. Lead-2 changes nearly cancel
in total c. Thus retaining direct short-phase clocks does not preserve their
frequencies or the full cost. This is a failure of the uniform-exterior
closure, not a universal locality theorem. Main outcomes remain unopened.
Commands: `scripts/launch_memory.py`, `analyse_memory.py`, `diagnose_memory.py`;
JSON evidence, all cases/caps and figure are in that experiment's results.
Next proposal: retain only the old turn bit at forgotten cells, then compare
two-turn information, to separate directional field memory from distant phase
timing. This proposal is unimplemented and needs fresh registered tests.

### Lattice c law: slope falls with loop length; the kappa deficit is not square-specific — 2026-10-20 (`experiments/archive/2026-10-lattice-c-law`)
Registered (README, before any lattice c): A b ~ loop length, B b lattice-independent, C b ~ 4/z, as vectors over (triangular, hex R-lead, hex r-lead). 960 ants (48 per lead 1..5 per stratum, primitive rules of length 10-14) and 120 controls, 2^27 steps, board 8192, generic octave probe `src/lattice_probe.rs` (oracle tests: square equals `probe.rs`, hex/triangular equal a HashMap version; mean-field gate G4 passes at 0.994/1.005/1.004). **A, B and C are all disproven as stated.** Registered fits: b = 0.696 square (census 0.70), **0.355 triangular** [0.340, 0.371], 0.876 hex R-lead [0.78, 0.98]; the hex r-lead OLS is wrecked by one rule with 1/c = 390 (the frozen decision rule returns "undecided"; L1, L2, K4 failed). Post hoc (unregistered), per-lead medians give hex r-lead b ~ 0.27, so b is 0.86, 0.70, 0.34, 0.28 for loop lengths 3 (hex R), 4 (square), 6 (triangular), 6 (hex r): it **falls** with loop length. Intercept 1.3 on square and triangular, ~2.4-2.8 on hex. Kappa: ant median kappa/kappa_unif is 0.77 square, 0.74 triangular, 0.86 hex (random walks 1.28-1.44), so the deficit is not a square-lattice artefact. K3 held (no lead slope of ln kappa beyond 0.08). Open: why b falls with loop length (the Little's-law derivation b = l_b / N_b leaves N_b's scaling free; the data say N_b grows faster than l_b), the hex letter-type effect, more loop lengths, whether the intercept tracks coordination. Reproduce: `experiments/archive/2026-10-lattice-c-law/README.md`.

#### Native boundary clock rejects the excursion-duration rescue — 2026-10-20 07:35 (+13:00)

[Renewal audit](../experiments/active/2026-10-c-law-renewal/README.md), registered
3521b6c037168657e26b21bb0b6bdc254eed8faf, implementation
b1bcbbc4844a221abb02a36778664ae23a53ccaf: all 40 pilot summaries replay
exactly; sparse native-lag oracle, synthetic time-stretch/order checks and full
release tests pass. Same four excluded rules x two seeds, 2048+8192 boundary
reads; no main outcomes. All compressed policies FAIL native budget N1 and
complete-wait/adjacent-wait N2. Both-bit sensitive-rule waiting TV .143930/.145131,
serial TV .289429/.281639, versus full-ant seed distances .044029/.041941.
So physical excursion stretching alone cannot explain the earlier failed
physical-budget tests. Close c still conceals a different boundary birth process.
No universal locality rejection, fitted coefficients or asymptotic claim.
Reproduce: experiment scripts/run_native.py and analyse_native.py; exact counts,
source/binary hashes and cases in results/native_v1/, results/native_report.json.
Next proposal is one coupled phase edit preserving two turns, to separate delayed
future-clock release from accumulated geometry changes under repeated resets.
It needs its own registration/oracle; no such causal branch test has run.

### Boundary occupation by exposure class — 2026-10-20 (`experiments/archive/2026-10-kappa-exposure-classes`)
Registered (README, commit `1593b61`, before measuring) and run; results at `1c9ac05`. New instrument
`examples/kappa_exposure_classes.rs` (every window checked against `probe::probe_walker` and a board scan)
splits boundary steps by the cell's number of unvisited neighbours u, and divides by the *time-integrated*
class share, rho_u = sum b_u / sum_t P_u(t)/A(t), which is exactly 1 for an instantaneously uniform walker
without the probe's end-of-window 1.11 reference. 64 stationary census rules x 4 patched starts + blank board,
mf/rotor/rw x 8 seeds, 2^26 steps, board 8192, windows k = 17..26.
- **Held:** P0 (blank runs reproduce 1152 committed census windows exactly), P1 (mean-field rho_u = 1 within
  0.006), P2 (convention-free deficit: ant median rho 0.874, rotor 1.798, rw 1.315), P2b (kappa/1.105 equals rho
  rule by rule to a median 3.6%; so kappa/kappa_unif is a sound rule-level proxy).
- **Failed:** P3, the H-exposed picture (median Q = rho_1^ret/rho_2+^ret 1.349 [1.09, 1.59] but Q > 1 in only
  64% of rules, needed 75%); P4 (Spearman(rho, exposed share) +0.20, registered <= -0.4, wrong sign).
- Post hoc: returns to exposed cells are below uniform for every non-uniform walker (rotor 0.71, rw 0.76, ant
  0.41), so Q > 1 is not ant-specific. The ant-specific shortfall is **returns to flat edge** (rho_1^ret 0.59
  vs rotor 1.14, rw 0.78; every ant rule <= 1.01), and across rules rho tracks rho_1^ret (Spearman 0.92) not Q
  (0.00). Flat cells are ~72% of the time-averaged boundary, so part is composition; age/colour/depth not recorded.
- Surprise: 3 of 256 patched runs (RLLLRLLL@2; RLRRRRLRR@1 and @3, identical births/step 0.250116) became
  board fillers without escaping, although both rules are stationary blobs from a blank board. Sensitivity
  excluding them changes no verdict. Open: how often does a 5x5 patch switch a stationary rule to a filler?
- Next (proposed, not registered): age-resolved flat-edge returns on a fresh rule sample (short-horizon vs
  long-excursion deficit).
Reproduce: `scripts/run.sh`, then `uv run` `scripts/analyse.py`, `scripts/explore.py`, `scripts/build_notebook.py`.
- Cross-reference (appended 2026-10-25 at the merge of upstream `origin/main`; nothing above changed): the
  hidden-phase pilot (`experiments/archive/2026-10-hidden-phase-return`, support gate failed, P1 not testable) found that
  preserving every interior cell's next turn does not fix long return paths on its edited fields: future colour
  phases matter. Any age-resolved flat-edge test should therefore record the colour phase (full future turn word)
  of edge cells alongside age and depth, since age and phase are confounded. The two RLRRRRLRR fillers fill at
  ~4.0 steps per new cell, matching the `R^k L R R...` filler law `2(k+1)` with k = 1 (Q20); post hoc, two runs.
- Review correction (appended 2026-10-25; nothing above changed; README "Review addendum"; post hoc, unregistered):
  P1 covers u = 1-3 only and is uniform by construction. P3's registered outcomes were not exhaustive, and the
  result fits none of them (fraction Q > 1 is 41/64, Wilson 95% 0.52-0.75). P4 is **unscored**, not failed: its
  condition (H-exposed) did not hold, and its Spearman is +0.20 [-0.09, 0.48]. P2b is a proxy to about +-7-9%
  (5-95% ratio 0.93-1.09), not "sound" rule by rule. The flat-edge reading above is weaker than stated. The 0.92 is
  part-whole; with class weights fixed at 1/2, exposed returns carry more between-rule variance than flat
  returns (0.43 vs 0.29); and relative to the rotor the ant is short by a similar factor in both classes (0.51 flat,
  0.55 exposed). About half (51%) of the rotor-ant rho gap is birth steps. Any follow-up must state its criterion at
  fixed class weights. Dead end committed: `NR-20261025-kappa-exposure-classes-exposed-edge` (empirical; exact repeat
  of the H-exposed test only). The mf controls replicate BO-02's uniform kappa_unif at 2^26 steps (1.110, SD 0.007):
  ledger BO-04.

## Added 2026-10-21: highway preconditions (causal seeds)

`experiments/archive/2026-10-highway-preconditions/`: in all 406 independent census highway onsets (<= 1e9) the future's
dependence on the grid collapses, within about one period of onset, to a fragment of the highway itself plus a few cells
(median 3) at the territory edge. Seeds are not shared across unrelated rules. Open, unregistered so far:
- Q17. Why does onset time grow with highway size (self-overlap, period, slowness), at only ~0.018 decades per cell?
  A random colour search would cost ~log10(n) decades per cell. What in the chaotic phase pre-builds highway fragments?
- Q18. Are the "+3" non-highway cells of the pre-onset seed a trigger (knock-out kills the launch) or incidental?

## Added 2026-10-21: late-highway rate after removing board artefacts

`experiments/archive/2026-10-late-highway-board-check/`: 26 of 54 reported late highways were artefacts of the 32768 board.
Corrected, the per-decade highway yield among survivors is ~1.4%, 1.98%, 0.68-1.64% for (1e8,1e9], (1e9,1e10], (1e10,1e11]:
consistent with flat. Q16 is reopened in a sharper form:
- Q19. Is the late-highway yield per decade really constant (~2%)? If so, the unresolved set never stops leaking and
  "chaotic" is a transient for a fixed fraction of rules per decade, without end. A third decade (1e11, 1e12] on the
  702 survivors (checkpointed runner exists), with the board-independence check, would distinguish flat from slowly falling.
- Q20. The board fillers `R^k L R R...` fill at exactly `2(k+1)` steps per cell (to within a perimeter term). What is the
  filling mechanism, and is it the same class as the sqrt(t) frame builders (Q15)?
  Q20 plan (2026-10-25, PLAN only, nothing run): `notes/q20-filler-proof-plan-2026-10-25.md`.
- Q19 update (2026-10-22): all 28 non-artefact late highways confirmed on a 65536 board; final yields 1.41%, 1.98%, 1.64% for the three decades.

## Added 2026-10-22: invariant mining (additive local laws)

`experiments/archive/2026-10-invariant-mining-snf/`: every additive local law (position, heading, time, site and sublattice colour potentials)
has a rule-dependence that reduces to `(n, ±D mod 4, trivial?)`, `D = #R - #L`. Signature `NR-20261022-additive-laws-order-blind`.
- Q21. Does any non-additive local law (pair potentials on adjacent cells, an ant potential that reads the colour of the cell it
  enters, edge flux) exist whose existence depends on the *order* of the colours? Prior 60% no. Needs a quotient by functionals that
  vanish on every finite field (telescoping and site-duplicate terms) before group orders mean anything; register before running.
- Q22. Why is the universal group order at modulus `n` exactly `n^2` times larger for the `(x mod 2, y mod 2)` class potentials (F3) than for
  the `(x+y) mod 2` ones (F2), for all n = 2..8? Post hoc. Candidate for odd n (3, 5, 7: orders n, n^2, n^4 for F1, F2, F3):
  one colour clock per site class, because the move axis alternates so the class sequence has period 4. Unproved, and incomplete for
  even n, where F2/F1 is n or n/2.

## Added 2026-10-23: the three no-highway escapes, and the highway decider

`experiments/archive/2026-10-sweeper-generalisation/` (Stage 1, instrument oracle-tested) and `experiments/archive/2026-10-highway-decider/`.
- The census "escape" of RLLLLRRL, RLLLLRLRRL, RLLLRLRLLL only meant the 32768 board's edge was reached. On a 65536 board: RLLLRLRLLL and RLLLLRRL
  become **spiral builders** (a filled, octagon-like territory whose outer band, about 80 cells deep, is rewritten once per revolution; new-cell box = the whole territory, 2.0 steps per new cell, revolution time `8 swing + b`; unattacked by the falsification harness) after late onsets (2.635e10 and about
  1.47e10 steps); RLLLLRLRRL is still a blob-like grower at 6e10. The spirals have exact clocks (RLLLRLRLLL: phase period 2, 29,854 revolutions to the exit;
  RLLLLRRL: phase period 19, post hoc because the registered cap p <= 6 was too small). RLRLLL's column-sweeper signature S does not occur in them.
- Q23. What triggers the late spiral onset, and why does RLLLLRRL's revolution constant have period 19 while RLLLRLRLLL's has period 2? Both look like the same
  mechanism as the board fillers `R^k L R R...` (Q20: 2(k+1) steps per cell) and the sqrt(t) frame builders (Q15) entered late from a blob; Q15, Q20 and Q23 may be one
  question. A cell-level test already done (99.2-99.7% of sampled band cells equal after 5 revolutions, outward shift 1 per revolution, depth 0-64) says the outer band is a
  steady profile; the ant reads up to 76 cells into the territory, so the macro-family needs a band of depth >= 77 and eight straight/diagonal segments. Not proved to persist.
- Q24. The rectangle translated-cycler certificate (`decide.py`) certified 571/571 census highways at the first snapshot tried in 568 cases. It is conservative (it needs the
  untouched window cells to be shift-periodic). What is the smallest class of non-highway attractors it can be extended to (periodic ahead background: the side of a spiral)?
- Q19 update (2026-10-25, `experiments/proposed/2026-10-late-highway-fourth-decade/`, exploratory): over the whole length <= 10 census the hazard per at-risk rule is flat, f = 0.97 [0.91, 1.03] per decade (onset decades 1e2..1e11, windows chosen post hoc), with 15-23 highways per decade (11-12 in 1e8-1e9 by two binnings); "halving per decade" is already excluded. Registered, un-run prediction for (1e11, 1e12]: about 12 of the 702 survivors (5 or fewer would reject flat). A full 702 rerun (~1,000-2,000 core-hours) would shrink the interval only from [0.92, 1.08] to about [0.93, 1.07], so it is not recommended. Open: does log-uniform onset persist, and does a finite pool (28% depleted) hide heterogeneity?
- Q19 update (2026-11-09, `experiments/active/2026-11-late-highway-1e8-board-check/`, registered at `214377a` before running): the (1e8, 1e9] decade now has the 65536-board check. 11 of its 12 late highways reproduce period, drift and onset exactly (also on 32768); `RLLRRLRLR` (period 4, drift (-2, 0)) does not, as an older `confirm` run (`confirmed_1B.csv`, 8192 vs 16384) had already shown and the yield had ignored. Corrected: **11/854 = 1.29%** in the found-by-the-1e9-rerun binning (was 12/854 = 1.41%), **10** by onset binning (was 11). Fisher p = 0.33 against (1e9, 1e10] and 0.67 against (1e10, 1e11]: the flat reading is unchanged. The fourth-decade hazard refit used 11-12 here; it should use 10-11. `RLLRRLRLR` has a different period-4 onset on every board (7.63e8, 8.23e8, 2.12e9 on 8192, 16384, 65536) and none by 1e10 on 262144 or 1048576: a ray emitter whose straight runs end (interpretation, untested), like `RLLLRLRRR`.

## Added 2026-10-25: prefix causal horizon (`experiments/archive/2026-10-prefix-causal-horizon/`)

Exact result (z3 step proofs with controls, oracle-tested on all pairs up to length 6): for rules `w`, `w'` with `n <= n'`, positions agree until the first read of colour `q`, the least index where `w'` differs from the periodic extension of `w`; `n | n'` and no mismatch means identical forever. Colour `c` is first read on a cell's (c+1)-th visit. For the 702 survivors that is by step 389 (all colours) and 1009 (first wrapped read).
- **Correction (appended, 2026-10-25):** the statements "rules sharing a prefix have identical onsets when the extra letters are unused at that time" (`notes/frontier-2026-10-13-results.md`, B5 extension) and "related rules sharing one trajectory until a late colour is reached" (`notes/frontier-results.md`) are refuted: all 51 equal-onset late-highway pairs (exactly the 25 board fillers) separate within 205 steps. Equal onsets are a common board-fill rate, 2(k+1) G^2. No two genuine late highways share an onset.
- A causal-horizon account of the kappa prefix effects fails: every letter of every length <= 10 survivor has acted by step ~1000.
- Q25. Why do cyclic rotations of a rule (19 of 42 equal-box pairs among the 702 survivors; boxes 30-118 cells at 1e11) share a bounding box though their trajectories separate within 45 steps? A rotation is the same rule on a uniform non-zero background. Exploratory, unregistered; would need a background-swap test with rules matched on box size.
- Q26. Is the first-read time of the last colour bounded for every rule (here max 389 over 702 survivors)? Provable? (A bound on the maximum cell-visit record time.)
- Correction to the bullet above (2026-10-25): the equal-onset pairs are not exactly equal (25 distinct onsets clustered within ~1e-4), the `frontier-results.md` shared-trajectory reading was a hedged open question that the lockstep runs now test negatively, and the "causal-horizon account of kappa" is my construction, not a prior claim. The solid statement is: all 51 near-equal-onset filler pairs have different trajectories from step <= 205.
- Q25 update (2026-10-25, `experiments/archive/2026-10-rotation-boxes/`): rotation-related survivor pairs share a bounding box 52-129x more often than composition-matched controls (real, in about 10% of rotation classes), but it is not a persistent shared object: footprints of 4 pairs coincide at 1e8, separate at 1e9, and one pair (`RRRRRRLLR`, `RRRRRRRLL`) coincides again at 1e10 (28x28, 684 cells). Mechanism unknown; the uniform-background reading is neither supported nor excluded (direct test not run).
- Q25 update 2 (2026-10-25, uniform-background test, `experiments/archive/2026-10-rotation-boxes/`): a rotation is exactly the same rule on a uniform background (oracle-tested). Strong background-independence is false (0 of 16 classes have identical footprints on all backgrounds); typical survivor classes escape the board from many backgrounds (36 of 71 at 1e9) while the box-sharing classes stay bounded on nearly all (3 of 71). Footprint coincidences between backgrounds are few, non-persistent (4 of 4 gone from 1e8 to 1e9) and mostly forced by mirror-rotation symmetry in controls. No evidence for "same object on a different background"; the 1e10 re-coincidence of `RRRRRRLLR` and `RRRRRRRLL` stays unexplained. Registered U1/U2 failed as written.


## Added 2026-10-25: square-ring fillers (Q15, Q20 answered in part; Q23 linked)

`experiments/archive/2026-10-square-ring-fillers/` (registered P1-P6 before the runs; README has the proof and all numbers).
- **Q20 answered for the straight edge.** The board fillers' boundary is a three-row profile (with `a = k, b = k+1, c = 2k+1, d = 2k+2`
  visits: a-pairs, (c, b)-pairs, d) walked by a crawler that is a chain of 2x2 square loops. Lemma, proved by hand for every k >= 1 and
  checked for k <= 64: from that profile the ant moves 4 cells per `8(k+1)` steps, reads each count 0..2k+1 exactly four times, and
  needs exactly `T = R^k L R^(k+1)` on those counts. Every cell ends with `2(k+1)` visits: that is the `2(k+1)` law. Corners read
  the interior count 2k+2 once per revolution and need `T(2k+2) = R` (flipping it breaks the ring at the first corner); the corner is
  observed, not proved. All 25 census board fillers have an exact clock `8(k+1) swing + b_(r mod 2)`, and `E(G) = 2(k+1)G^2 + beta G
  + gamma` fitted on three boards predicts every later exit to the step (B1 of the board check failed on the `beta G` term).
- **Q15 answered in counts, not "one class".** 220 of the 304 census builders have the ring(k) footprint, 218 of them with this family's
  turn table (k = 1..7) and 2 with other tables; 20 are two-visit builders (all `RLL...`; post hoc, their edge is the mirrored k = 0
  crawler), and the rest include a second integer-cost family with the reversed table `R^(k+1) L R^k` (post hoc) and non-integer cases. The registered "footprint implies family" prediction failed (2
  exceptions). Answer to Q15's second half from the existing record: the D1 sqrt(t) turmite cluster builds one-dimensional lines
  (`notes/frontier-2026-10-13-results.md`, W2 entry), while the rings fill 2D (area ~ t); same extent exponent 1/2, different class.
- **Onset is a separate question.** `RLRR`, `RLRRR`, `RRLRRR` read the right turns but never fill from a blank board; given a ring
  they run it with a bit-identical visit field for 1e8 steps. 218 of 361 rules of length <= 12 with the right turns reach the ring
  by 2^27 steps. As for highways, a few letters certify the structure and the seed decides whether it is found.
- Q27. Why do 60% of the `Pi(k)` rules find the ring from a blank board and 40% not, given that the ring never reads the letters
  that decide it? Is the seed's chance of emitting a ring structured like highway onset (`experiments/archive/2026-10-highway-preconditions/`)?
- Q29. What is the reversed family `R^(k+1) L R^k` (edge rows `3311 / 4466 / 6666` for k = 2): a different crawler or a symmetry image
  of the first? And can the corner be proved for every k, closing the ring as a macro-transition (the same shape of argument as the
  edge lemma, a finite trace per corner phase)?
- Q23 link: the two-visit builders' straight edges match the mirrored k = 0 crawler (one row of 1s over 2s), which exists for every rule
  starting `RL`; whether the octagonal spirals with an 80-cell band are the same thing is not checked.

**Numbering note (appended 2026-10-25 when merging PR #15 after PR #11; no content changed).** Q25 and Q26 were assigned
independently in two branches: in the square-ring section above (PR #11) Q25 = ring onset from a blank board and Q26 = reversed
family / corner proof; in the prefix-causal-horizon section (PR #15) Q25 = rotation-related bounding boxes and Q26 = bound on the
first-read time of the last colour. Until a maintainer renumbers, cite them with their section (e.g. "Q25 (rotation boxes)").

## Added 2026-10-25: the crawler as a ceiling for the chaotic c law (c-law coefficients; Q27 linked)

`experiments/archive/2026-10-crawler-cost-chaotic-edge/` (Stage 1 registered at `a387d27`, Stage 2 at `be07015`, both before their runs).
- **Exact reference for the edge-cost instruments.** The square-ring crawler's edge accounting is derived and checked: `1/c = k + 5/4`,
  boundary reads per birth `r_j = 1` for `j <= k`, `1/4` at `k+1`, 0 beyond; birth chains of 1 and 3, half each. This holds in exact
  rationals on a strip (k = 1..8), and the edge tracer reproduces it to 0.002 on all 25 census fillers. It is the first walker with a
  *proved* c, next to the rotor and random-walk controls.
- **Crawler line versus lead law.** Crawler `1/c = 1.25 + 1.00 m`; chaotic `1.36 + 0.70 m`. The intercepts nearly agree, and the
  chaotic edge spends about 0.3 fewer boundary reads per lead step.
- **Rules with the crawler's table are pulled toward it, and stop below it.** Census stationary blobs with `Pi(m)`, m >= 2, sit at
  phi = 0.65 (0 = lead law, 1 = crawler line), against 0.15 for composition-matched controls (difference 0.49, CI [0.33, 0.63]). Fresh
  Pi rules at lengths 13-18 give phi 0.49-0.68 per lead. Only 6 of 129 exceed the crawler line by more than 0.1. Their edges have half
  as many two-cell birth chains as the controls.
- **Not positional.** Single-letter flips show no shared-cell window `[m+1, 2m+1]` that moves with m, and no consistent sign inside it
  (`NR-20261025-crawler-window-single-letter`). Support is collective: one added `s_0` letter in the window more often lowers `1/c`.
- **Not beyond K3 at m <= 4.** The fitted K3 kernel predicts the Pi rules' census c (median residual +0.03). A support-specific
  steepening of the lead slope failed on fresh rules (S1: Pi 0.83 vs controls 0.78 on 42 pairs, CI includes 0).
- Q28. Why is support collective? Is circulation an all-or-nothing chain (phi set by the *product* of window letters), and does
  that explain why b sits at 0.70, i.e. 70% of the crawler's 1? Proposed test: a gap-dose design on the flat band.
- Q27 link: 65% of fresh `Pi(m)` rules of lengths 13-18 already grow faster than t^(2/3) by 2^24 steps (filler-like), against 4% of
  composition-matched controls. The table that makes the crawler possible also makes finding it likely.

**Numbering resolved (appended 2026-10-25, PR #17, at the maintainer's request; question numbers stay plain integers).**
The rotation-boxes and prefix-causal-horizon questions keep Q25 (rotation-related bounding boxes) and Q26 (bound on the
first-read time of the last colour), because experiment titles, scripts and append-only notebooks already cite them that
way. The square-ring questions are renumbered: ring onset from a blank board is now **Q27**, and the reversed family and
corner proof is now **Q29**. The crawler-support question is Q28. Older append-only records keep the numbers they were
written with; read "Q25/Q26" in `experiments/archive/2026-10-square-ring-fillers/NOTEBOOK.md` as Q27/Q29.

## Added 2026-10-26: routes to explaining the cube root (proposals, not results)

Survey note `notes/cube-root-routes-2026-10-26.md` (written 2026-10-26 23:05 NZDT; nothing run, nothing registered). It
reframes the target and records four candidate questions with predictions and kill criteria. Priorities in
`notes/ACTIVE.md` are unchanged.
- **Reframing (prior art credited).** Constant kappa is equivalent to E[T] tracking L, i.e. the ant returns to its edge
  on Kac's schedule for a uniform occupant, up to a rule constant. Meng and Cohen (1994) used the same boundary-return
  argument. A diffusive excursion law (tail `s^(-1/2)`, cutoff `L^2`) and a sweep law (scale L) both give
  `z(1 - theta) = 1`, so the mean cannot separate them.
- Q34. Does an adapted Florescu-Levine-Peres excursion lemma hold for blob rules: bounded visits per cell per origin
  excursion (M), and each long excursion covering a fixed fraction of the boundary (B)? Together they would give a
  lower bound `A >~ t^(2/3)`. Prediction: tethered log-growers fail (B). Kill: per-excursion multiplicity or coverage
  drifts with L in blob rules. Credits frontier-results items 29/28, item 6 and kappa-mechanisms (no Eulerian identity).
- Q35. Do chaotic blob rules share one standardised edge-fluctuation distribution, distinct from the rotor's (the KPZ
  and Tracy-Widom lesson)? Kill: between-rule spread as large as the ant-rotor gap, against rotor seed spread.
- Q36. Is the ant's excursion-duration law diffusive (collapse in `s/L^2`) or a sweep (collapse in `s/L`)? It must be
  gated on random-walk and rotor calibrators being distinguishable; otherwise it is uninformative, as C6 was.
- Q37. Universality conjecture: stationary boundary access holds for any compact walker with no tether and no edge
  lock, whatever its class. Known failures each break one condition (tethered rules, crawler fillers, sqrt(t) cluster,
  highways; rotor examples from Bou-Rabee and Peres 2026). Kill: a compact, untethered, unlocked walker (frozen
  operational definitions) whose kappa drifts. P5 agreement is not evidence.

## Added 2026-10-26: wall or memory (`experiments/active/2026-10-wall-vs-memory/`)

A 2x2 factorial splits the ant's turn noise by cell type (fresh vs revisited; `hy:RULE:EV:EF:SEED`, oracle-tested).
Registered at `086c1ac`; results at `3040a0b`. Six core-class rules, 8 seeds per condition, `probe 27 16384`.

- **First-departure randomisation disrupts compact growth (scored).** Keeping the colour memory but randomising turns on
  fresh cells (F1) gave porous condition means in all six rules (early a 0.86-0.91, beta 0.84-0.89; deterministic 0.59-0.71;
  39 of 48 individual runs meet both thresholds). The registered H-memory prior (memory alone keeps the ant compact) failed
  in 6/6. This is an intervention result: it also breaks first-visit chirality and short-loop geometry, so it does not show
  reflection is the mechanism, nor that deterministic R is the only compact-preserving first-departure policy. Early window
  ends at 2^22. Dead end, exact scope only: `NR-20261026-wall-vs-memory-no-wall-porous` (amended 2026-10-27).
- **Wall not shown sufficient.** The hybrid walker (forced R on fresh cells, memoryless +/-90 deg turns elsewhere) reaches
  a 0.732 (sd 0.021), beta 0.585 at k = 24..30 (16 seeds, 2^31 steps), against the rotor's 0.677 / 0.521 and the
  memoryless walker's 0.93 / 0.92. Frozen reading "separate exponent", but only 0.002 over its threshold and the trend
  interval [-0.012, +0.003] per octave includes slow convergence: unresolved. Post hoc, refitting at k = 27..31 gives
  0.717 (0.732 at k = 24..30): window-dependent, so "finite-window separation", not an asymptotic verdict.
- **Low fresh-cell noise shifts a little, not the class.** 10% noise on fresh cells left all six compact (mean early-a shift
  +0.028; revisit-only +0.047); 100% made all six porous. Registered dose predictions failed.
- Q32. Registered follow-ups from the PR 19 review (designs and predictions in the experiment README, item 9 of the review
  addendum, not run): forced-L on first departure (F-a), fresh-excursion mediator statistics (F-b), V1/rotor to 2^33-2^35 with
  frozen windows (F-c), noise on every colour-zero read vs fresh-only (F-d).
- Q30. Where between EF = 0.1 and 1 does the reflecting edge fail, and is the loss sharp (a percolation-like transition of the
  edge) or a smooth crossover? Needs a derived prediction before a registered EF dose curve.
- Q31. What does interior memory add on top of the wall? Candidate observable: neighbour discrepancy of visit counts (local
  times), which the rotor router keeps bounded. Prediction: ant and rotor low, hybrid diffusive-scale. Not registered.
- Reading for Q1/Q6 (interpretation, not a test): the original "blank cells repel" ingredient is now the one with direct
  causal support; the "well-mixed interior" ingredient, in its memoryless form, is not enough by itself at these horizons.
- **Update 2026-10-28: it is the bound on fresh runs, not chirality, colour-0 match or randomness** (wall-vs-memory Stages
  3-3c, evidence revision `df2e5bb1908e052a0e7ac3cd93d3fa2e2a9b233b`; registered readings *unresolved* in 3, 3b and 3c, so
  everything below past the per-arm facts is interpretation). Deterministic fresh policies (R, L, reversal U) bound a
  fresh run at 4 cells (U: 2) by construction; random {R,U} / {L,U} stay bounded (<= 4, 5 from the origin); random {R,L}
  (F1) and {R,L,U} do not. Over 318 deterministic bounded runs (6 + 100 core rules) none was porous: every run either
  locked into an ordered structure (highways: L 9%, U 37% of the 100-rule cohort; square-spiral fillers with A/t = 1/10,
  1/8, 1/6, 1/4: L 13%) or grew compactly (U: 63/63 non-escape runs). Bounded random policies: 175/196 compact, 1 porous,
  early a +0.056 (sd 0.040) above the deterministic ant. Unbounded random RLU: 2/148 compact, 73/148 porous. H-chiral and
  H-match (U predicted not compact) and H-random (bounded random predicted not compact) failed their registered predictions;
  H-bound missed its own thresholds (f_L 0.857 in 3b; LU 0.875 and RU 0.860 in 3c). F-a's forced-L prediction failed (3/6).
  F-b deferred: its excursion length is bounded by 4 for every deterministic arm. Dead end, exact scope only:
  `NR-20261028-wall-vs-memory-bounded-random-fresh-compact`.
- Q33. Does compactness fail at a scale set by the bound? A fresh policy whose runs are bounded by m cells (e.g. straight
  for up to m - 1 fresh steps, then a quarter turn) should behave like a porous walker while the territory is smaller than
  ~m and compact beyond it, if the bound is the mechanism. A crossover time t*(m) with a derived scaling would turn the
  dichotomy into a quantitative prediction. Also reframes Q30: at fresh-noise rate EF < 1 the fresh-run length has a
  geometric tail with a scale set by EF, so the EF dose curve should collapse on run-length scale / territory size.
  Not registered.
- Q38. Why does forcing L on fresh ground crystallise 13% of compact core-class rules into square-spiral fillers with
  rational clocks (A/t = 1/10, 1/8, 1/6, 1/4), and reversal send 37% into highways, when the same rules under R do
  neither (selection) and the census base rate of early highways is ~7%? The two forced-L runs of `RLRLLRRLRLR` and
  `RLRLLRRRRRRR` are one byte-identical trajectory, so these structures form before long colours are read.
- Q39. Why is the bounded regime's early a about 0.69-0.74 rather than 2/3 at these windows, and does bounded randomness
  (+0.05) share V1's finite-window offset (Stage 2)? Unresolved; needs the longer horizons of F-c.
- Q40. (Leak titration, `experiments/active/2026-10-leak-titration/`, 2026-10-28.) Does the fresh-ground leak EF have a threshold?
  Six core rules, 8 seeds, EF 0..1 step 0.1: early a rises mostly between EF 0.1 and 0.5 through a wide intermediate band, no
  run-level coexistence, steepest 0.1 step carries at most 43% of the rise; registered shape verdict **unresolved** (M = 0.289 vs
  smooth cut 0.28). A transition narrower than ~0.05 inside one grid step is not excluded. Stage B (0.025 grid, 16 new seeds)
  was not triggered (needs M >= 0.34 or sharp). Not a universality-class statement; finite window k = 12..22.
- Q41. Is the fresh-run length scale what the leak tunes (Stage C of the leak titration)? Record the distribution of consecutive
  fresh-step runs versus EF in the ant itself (needs a probe addition plus an oracle test against the sparse reference) and test
  whether the a(EF) curves collapse on run-length scale over territory radius (Q33). Prediction to be derived and registered first.
- Q42. Why does a 10% leak on a forced-L base send the two forced-L highway rules (`RLRLLRRLRLR`, `RLRLLRRRRRRR`) straight to
  porous growth (a 0.88-0.90, 16 of 48 arm-L runs at EF 0.1), and do forced-L-base rules need more leak than forced-R to lose
  compactness (P4 failed on 3 rules)? Test: arm L on non-highway rules (78 of the 100 Stage 3b rules are non-escape under forced L)
  to replace the 3-rule comparison; register first. Also open: EF_50 rose with window length in 2 of 6 rules (P5 unresolved);
  needs more rules and a longer horizon (tiled probe port, wall-vs-memory F-c).
- Q42 update (2026-11-12, `experiments/active/2026-11-leak-handedness-cohort/`, registered at `19e4aa0` before running): arm R vs arm L
  leak on 77 Stage 3b rules compact under both forced turns, both arms through `fs:` (EF 0.1, 0.3, 0.5, 1; 4 seeds). Gates pass
  (Stage 3b rows byte-identical; same law at EF = 1). **P1 unresolved**: median lag Lambda +0.023, 95% [-0.158, +0.186]. The interval
  is wide because the per-rule lag has sd 0.38 against ~0.07 seed noise (split-half, PR #38 review): the base turn's handedness changes leak tolerance strongly,
  with a rule-dependent sign that cancels in the median (the registered calibration assumed one shared lag). **P2 failed**: at EF 0.1
  only 3 of 9 forced-L escaping rules collapse to porous (9/36 runs; needed >= 50%), all-or-nothing by rule; 0/308 for the compact
  cohort. Post hoc only: Lambda tracks composition (Spearman +0.40 with the R fraction; all 7 `RRRR...` rules tolerate leak better
  under base L, 12/14 `RLLL...` rules under base R), i.e. the forced fresh turn may tolerate leak better when it is the rule's
  minority turn. New question, not registered: test that sign rule per rule, fixed from the table, on rules outside cohort B.
  Since the fresh-run law is the same in both arms, rule-level lags of either sign mean the bound is not the whole story.

- Q42 held-out update (2026-11-13; experiments/active/2026-11-leak-minority-turn/; registration `fc60f7b`): gates passed; 81 of 110 drawn rules were scoreable. **P1–P3 failed** under their frozen rules: Spearman −0.114 (95% [−0.329, +0.108]), sign agreement 29/62, and RRRR 4/6 (RLLL 8/9 alone does not pass the joint test). The proposed minority-turn association did not replicate; the analysis does not exclude a negative association or other predictors. The rule-level spread persisted; a post hoc split-half check conditioned on shared endpoints gives r = 0.937–0.959. See `NR-20261113-leak-handedness-composition-sign`.

## Added 2026-10-27: excursion-duration collapse (stage 1) — P-C in PR #18

Stage-1 experiment `experiments/active/2026-10-boundary-excursion-durations/` (registration commit `9bfa496`)
implements the excursion-duration discrimination idea P-C in `notes/cube-root-routes-2026-10-26.md`
on branch `survey/cube-root-routes` (PR #18, unmerged at registration; merged 2026-10-28). P-C is **Q36** in the
2026-10-26 section above, which also holds the related Q34, Q35 and Q37. The open items below are unnumbered; they
concern the instrument for Q36.

- **Result of stage 1:** instrument **revise**. The nonparametric collapse Score separates planted
  pure-scale L vs L² laws, and mean-field prefers L as registered. The random-walk calibrator never
  grows L=A/P into the analysis band, so C1 fails and the excluded ant pilot is not evidence.
- **Revision 1** (registration `9c2aeea`, before revised measurement): stay-on-reject reflecting
  cup grew L but failed the frozen compactness pre-check (porous A/P²) and Score preferred S
  (frontier trapping). C1' **inadequate**; C2 (mean-field) still passed; confirmation **not run**.
  Cup-as-D design retired (`NR-20261027-reflecting-cup-d-calibrator`).
- **Open (unnumbered):** which *filled* compact-domain walker (visited-neighbour reflection,
  Eden growth, or internal DLA) can pass compactness and prefer D under the frozen Score? Until that
  is newly registered and green, do not run the reserved confirmation specs. Do not P-shop the retired cup.
- **Revision 2** (registration `900f25f`, results `1da42bd`, 2026-10-28): Eden-style growth and internal
  DLA both pass compactness, yet the frozen Score prefers S (Eden) or neither (IDLA), not D. Gate fail;
  confirmation **not run**; both retired for this Score (`NR-20261028-excursion-score-compact-d-calibrators`).
  Reading: short boundary returns have an L-independent head in compact walkers and dominate the
  number-weighted Score, so it cannot certify diffusion even where diffusion is built in. This is an
  instrument limitation; it does not bear on whether ant excursions diffuse or sweep.
- **Open (unnumbered, supersedes the item above):** can a newly registered tail-restricted or step-weighted
  collapse statistic prefer D on IDLA (and Eden) while mean-field still prefers L? Calibrate before any ant
  data; do not retune the retired Score.
- **Added 2026-10-28 (post hoc, exploratory; proposal, not registered):** in the Rev2 calibration data, short excursions
  (τ ≤ 3) are a third to three quarters of the completed-excursion count for Eden, IDLA and the rotor. They are a few
  percent or less of off-boundary time for every walker (`experiments/active/2026-10-boundary-excursion-durations/results/rev2_short_share.txt`).
  **Open (unnumbered):** does a time-weighted collapse statistic, or the slope of log τ on log (maximum depth)
  (≈2 diffusive, ≈1 sweep), separate the calibration panel? The panel is Eden, IDLA and a slope-1 ballistic control.
  The statistic should also pass a synthetic-mixture gate (mostly short returns plus a tail) before any ant data. The square-ring fillers are
  expected to be a no-deep-excursion control rather than a slope-1 control (unchecked). Proposals are in the experiment README's
  "Next steps proposal".
- **Added 2026-10-29 (Revisions 3–4, calibration only, no ant data):** the time-weighted Score_tw (Rev3) and the
  depth–duration exponent β (Rev4, registration `e066256`) both pass their walker gates. β reads Eden 1.99, IDLA 2.00,
  rotor 1.90 (area) and the straight-line `bal` walker 0.41 (line). Depth separates area-filling from line-like excursions,
  **not** diffusion from systematic sweeps (corrected before data). Two observations change the "≈1 sweep" wording above:
  teleporting mean-field also reads line (β 0.49), so line means line-like only for spatially continuous movers; and the
  rotor has the highest revisit slope (γ 0.185 vs Eden 0.133), so few revisits do not mark sweeps.
  **Open (unnumbered):** what readout separates diffusion from area-filling sweeps and fails the rotor differently from
  Eden? Candidates: a per-window τ/A collapse, or the spread of τ at fixed d. Each needs a synthetic gate (SA vs SD)
  before any ant data.
- **Added 2026-11-25 (Revision 5, excluded ant pilot; registration `78f7f9e`, results `2a5966a`):** Score_tw + β on RLLR, RLLRL,
  RLLLRR and RLLLLRLL (new seeds @2026112501..04) give 1 AREA-FILLING (RLLRL: D, β 1.93) and 3 UNREAD. By the frozen statement,
  the pilot is **uninformative for ants at this horizon**. No confirmation was run. What binds (post hoc, `results/rev5_diag.txt`; corrected 2026-11-26 after
  a control on the Rev4 walker calibrators, `results/rev5_diag_calibrators.txt`): in the three unread rules the per-window n_eff is ≈ 10–35 against a floor of 30,
  and the longest excursion is 7–17% of the whole window (rotor 3%, Eden 1.2%, IDLA 0.6%). A few sojourns hold a large share of elapsed time. Excursions of order A and nearly empty
  mid-depth bins are **not** ant-specific: IDLA shows them too (longest τ ≈ 1.3 A, 2.5 populated bins), though IDLA's n_eff is high (545). The earlier "bimodal" wording is not supported:
  "heavy-tailed, possibly bimodal" is as far as the data go (the per-log-band density shows at most a weak upturn at d ≥ L in the ants and a much stronger one in IDLA).
  **Corrected 2026-11-27 (second review round, post hoc; experiment README R10, `results/rev5_diag_calibrators_idlar.txt`):** IDLA's deep population, 97% τ > L² time share and strong
  upturn at d ≥ L are artefacts of its restarts from the origin. With restart-launched excursions dropped (`idlar`) the d/L count share falls monotonically, the τ > L² share is 0.70,
  the longest τ ≈ 0.80 A and n_eff is 50 (4/36 windows below 30). So the ants' weak upturn is matched by no restart-free walker (open in both directions); "τ ~ A" is still not
  ant-specific (Eden 1.02 A); idlar still has 2.5 populated mid-depth bins; n_eff separates less cleanly (walkers 50–7750); longest τ / window is the clean separator (ants 7–17%, walkers ≤ 3%).
  The n_eff ≥ 30 floor also keeps only the windows *without* the largest sojourns, so the retained RLLR (23/36) and RLLRL readings are selected toward calibrator-like windows.
  **Open (unnumbered):** (a) Is the ant's excursion population heavy-tailed with a separate deep mode (possibly bimodal), and does the sojourn time scale with A, with L², or with elapsed time?
  A τ/A or τ/t collapse would need a synthetic gate with a planted law of that shape. A reviewer's alternative: a variance-robust statistic (e.g. a median-of-windows collapse
  without an n_eff floor), gated on a planted heavy-tailed law. Neither is registered. (b) Does per-window n_eff grow with window length, so that a longer horizon could make Score_tw
  readable, or does it stay O(10)? **Registrable prediction (not registered):** if τ has a truncated power-law tail P(τ > x) ~ x^(−1/2) cut off at ≈ A ∝ L², n_eff grows roughly like L (about t^(1/3));
  the alternative is n_eff staying O(10). (c) Speculation: if the number-weighted mean (≈ L, Kac/kappa) and the time-weighted law (≈ A) are carried
  by different populations, does the cube-root mechanism live in the rare sojourns rather than in the typical return? (d) Are the longest excursions interior sojourns, highway transients or trapped
  loops? (Needs a new instrument mode that records where and when the longest excursion occurs; not checked.)
  (e) **Added 2026-11-30 (post hoc, from the fourth review of PR #42; not registered, not run; experiment README R21):** is longest τ / window cut-dominated or scale-free? For an untruncated
  P(τ > x) ~ x^(−1/2) (infinite mean), max / sum tends to a non-degenerate limit (Darling 1952), so longest τ / window should be flat across windows. If the tail is cut near A ~ t^(2/3), longest τ / window ≲ A / window
  ~ window^(−1/3) (≈ 0.79 per doubling). A possible Rev6 could set the two against each other with a frozen slope of ln(longest τ / window) on ln(window) (−1/3 against 0), gated on planted truncated and untruncated laws.
  **Correction 2026-12-02 (post hoc, from the fifth review of PR #42; not registered, not run; experiment README R22):** Darling's limit is for longest τ / Σ τ (completed off-boundary time), not longest τ / window;
  the two differ by Σ τ / window, which can drift with window length (n_eff, edge censoring). A Rev6 test should be stated on longest τ / Σ τ (flat if scale-free; ≲ A / Σ τ if cut-dominated), with Σ τ / window
  reported as a control; the window^(−1/3) figure for longest τ / window holds only if Σ τ / window is flat.

## Added 2026-10-29: Q33 active-cap design (proposed, unrun)

[Q33 cap crossover](../experiments/proposed/2026-10-q33-cap-crossover/README.md) develops a gated experiment rather than a new growth result. A uniform R/L/U policy almost never reaches a large hard cap, while the rule's own colour-zero turn closes a square; neither provides the proposed active dose across large m. The replacement holds a straight-biased fresh-turn distribution fixed, varies only the cap, and pairs each arm with its uncapped control. A flat-plane calculation provides an order-m penetration scale; in-ant exposure and usable regime coverage remain excluded-pilot gates.

The old porous exponent band is retained as a separately scored conjecture rather than assumed to transfer to persistent motion. Compact late growth, crossover width and nontrivial collapse have separate decision rules; ordered outcomes and resource censoring remain explicit. The design, derivation, implementation handoff and narrative notebook are in proposed/. No new walker, calibration, pilot or confirmation has run; actual inputs, executable commands and gate reports must be frozen before confirmation. Q38 and Q39 remain deferred.

### Independent leak study and December Q36 updates

The hy-grid study below and the earlier leak study assigned Q40–Q42 independently. Use the experiment slug with these numbers. The December 4 quartile work used the 12 reserved starts mentioned above.

## Added 2026-10-28: leak titration (`experiments/active/2026-10-leak-titration-hy-grid/`; Q30 answered in part)

Evidence revision `258d5efe009592f541e2055ef4971f359349d90d`. Dial EF (the probability that a fresh-cell turn becomes a fair R/L) from 0 to 1 in steps of
0.05, six core-class rules x 8 seeds, `probe 29 32768`, base R (`hy:RULE:0:EF`) and base L (forced L that leaks).
- **Q30, in part.** Registered measure: the 50% point of the non-compact fraction (beta_W > 0.70) is 0.34, 0.37, 0.38,
  0.44 in octave windows ending at 2^17, 2^21, 2^25 and 2^29, while the width narrows from 0.15 to 0.08. The registered
  reading is "H-up": the boundary moves towards *more* leak tolerance, not less. Small leaks (EF <= 0.15) heal back towards
  the ant's beta. The EF 0.25-0.55 band looks porous at 2^22-2^25 and fills in by 2^29 in all six rules. EF >= 0.6 stays
  porous. Post hoc: the 2^26-2^29 curve crosses each earlier curve near EF 0.6 (0.59-0.62), but the 2^22-2^25 and
  2^18-2^21 curves cross near 0.4. So the loss *sharpens*, but whether EF ~ 0.6 is a threshold is open. No universality class.
- Q40. Does a 2^30-2^33 window cross the 2^26-2^29 curve at EF 0.6 +/- 0.05 (threshold) or above it (continued drift)?
  This needs a board beyond 32768 (the probe on the tiled grid). Hysteresis is a cheaper discriminator: does a porous
  territory grown at EF 0.6 heal when the leak drops to 0.4?
- Q41. Why does a leaking forced-*L* wall tolerate about 0.2 more EF than a leaking forced-R wall (four rules, every
  window; a registered symmetry prediction failed)? Isolated fresh runs are mirror-symmetric, so the interior colour
  field must decide it. Test on mirror-image rules (colour 0 turns L), where the bases should swap roles.
- Q42. What makes the porous phase self-sustaining when isolated fresh runs average under 7 cells even at EF = 1? Hole-size
  and hull statistics against random-walk-range (frontier dimension 4/3) and percolation (hull 7/4) controls.

## 2026-12-04 · Q36, time-weighted boundary excursions

The revised test separates the linear mean-field control from quadratic Eden and boundary-launched IDLA. Sampling an interior step gives time-carrying excursions more weight. Four of six reserved rules favour L² on their two-start diagnostics; the other two have too little window/width support. The manifest supplies two starts per rule and the registered rule call requires eight, so the common scaling remains open. Can a new adequately supported held-out cohort reproduce this preference, including the two difficult rules? [Frozen results and recipes](https://github.com/timClicks/turmite-autoresearch/blob/1ed136bec05f8e47fbe83e858f10925a4e65d694/experiments/active/2026-10-boundary-excursion-durations/results).

## 2026-12-05 · Q36, fresh eight-start test

All six registered rules favour L² for time-weighted interior excursion quartiles at 2^26 steps. All 48 fresh starts passed the threefold usable L span. RLLLLRRR passed most narrowly, at 0.742 against the frozen ratio cutoff of 0.750. Do the paths carrying that time penetrate the territory diffusively, or can repeated loops near the boundary account for the same durations? [Manifest, uncertainty and results](https://github.com/timClicks/turmite-autoresearch/blob/1fb03ad340be87a27a5c36ebcf2d9137f1b53cf7/experiments/active/2026-10-boundary-excursion-durations/results).

## 2026-12-18 · Q36, reach versus occupation

How much interior time belongs to trips that reach a given depth while the ant itself is still shallow? [A pair of explicit paths](https://github.com/timClicks/turmite-autoresearch/blob/e13838552d683b4aceb4a96c1852bfc2bbc50aaa/experiments/active/2026-10-boundary-excursion-durations/depth.md) shows that even identical footprints, maximum depth and duration allow the deep-time fraction to approach opposite extremes. The construction allows size-dependent rules and prescribed colours. Whether that separation occurs in the fresh-start panel is open.

## 2026-12-18 · Q36, occupation beyond a quarter width

Across six rules, rule means of the conservative deep fraction on reaching trips ranged from 0.8628 to 0.9771. The corresponding fractions of all interior time ranged from 0.8172 to 0.9758. These are eight-start means in [2^23,2^24) on the reused panel, with d ≥ A/(4P). [Registration, replay commands, SDs and counts](https://github.com/timClicks/turmite-autoresearch/tree/2cdde65ea675a3da3cfbde2751b41816b9276427/experiments/active/2026-10-boundary-excursion-durations#depth-results--18-december-2026). How much of the spread remains after subtracting the fraction of interior sites beyond that same threshold at each step? High occupation is compatible with loops deep inside.

## 2026-12-18 · Q36, changing one adjacent pair

Subtracting contemporaneous deep area share widened the six-rule range from 15.86 to 20.21 percentage points. [Time-matched control and SDs](https://github.com/timClicks/turmite-autoresearch/tree/27c6f49f100f232cbcc13a565ba6255b8fd64fd0/experiments/active/2026-10-boundary-excursion-durations). On nine-letter rules swapping RLLRL+S to RLLLR+S increased the adjusted share in 9 of 13 pairs, missing the registered ten. [All four negative suffixes began LL](https://github.com/timClicks/turmite-autoresearch/tree/dcfee5a4dbc6459615d759765431f8c078acfa76/experiments/active/2026-10-boundary-excursion-durations).

At length ten the registered replication passed after a range-only repair. Six of seven LL suffixes gave negative paired means and 19 of 21 others positive. Mean difference between groups 18.17 percentage points, 13.32 without the outlying LLLLL pair (post hoc). [All 224 runs, SDs, failed first attempt and commands](https://github.com/timClicks/turmite-autoresearch/tree/a01f0ea54c3dc8b10af1c10d69e0942591484e45/experiments/active/2026-10-boundary-excursion-durations). Does the split reflect the number of consecutive L turns after the second R, or how the ant first meets a new site after traversing that part of its colour cycle?

RLLLRLLLLL@2026121814 made 2^24 moves on 8,324,940 sites and registered zero depth-eight steps in the last octave. Compare Q15's two-visit builders. Does its path repeat an edge profile? No regime classification or falsification test yet.

## 2026-12-18 · Q36 and Q15, a second square by a billion moves

RLLLRLLLLL@2026121814 still adds about one site per two steps. RLLRLLLLLL@2026121811 moved from 99,485 sites at 2^24 to 170,484,013 at 2^30. At the latter stop 99.91% and 99.48% of their sites respectively had exactly two and six departures. First flagged high-growth block on the second start [52,428,800, 53,477,376). [All eight starts, direct counts and reproduction](https://github.com/timClicks/turmite-autoresearch/tree/92090bcda89cc913065106559dcdb2df9ee6ddc7/experiments/active/2026-10-boundary-excursion-durations). Can the six-turn table RLLRLL support a repeating edge profile on this start? No classification or asymptotic claim tested.

The octave-26 adjusted suffix gap is bounded at 11.22–18.36 points, 13.60 without the LLLLL pair. One depth path bounded, 223 measured. How much of this contrast reflects the onset of different growth patterns? The eight long starts are selected and the panel extension reuses seeds. [Paired differences and between-seed SDs](https://github.com/timClicks/turmite-autoresearch/tree/92090bcda89cc913065106559dcdb2df9ee6ddc7/experiments/active/2026-10-boundary-excursion-durations/README.md).

## 2026-12-18 · How slowly must a non-highway escape?

For a finite seed, any positive limsup of net displacement divided by
elapsed time forces eventual translation. See the [tilted cuts](https://github.com/timClicks/turmite-autoresearch/blob/3b52751c9906abc38d11d535c0364a33133ce375/experiments/archive/2026-12-05-llrlrl-highway/FORWARD-SPEED.md)
and [record proof](https://github.com/timClicks/turmite-autoresearch/blob/b676d4418bbff3a41f1f5cc3b1938bcf93983a19/experiments/active/2026-12-record-speed/PROOF.md). Beyond the seed,
N new coordinate levels take Ω(N log* N) updates on a non-highway,
Ω(N log N) in a fixed strip. See NR-20261218-record-time.
The prepared Q8 RLRLLL sweeper reaches p+j(−9,−3) at 108j²+2926j
and has Θ(√t) live writes at every late cut by row parity. This uses
the archived ideal-plane theorem, without assuming blank-start entry.
[Controls, registration and recipe](https://github.com/timClicks/turmite-autoresearch/blob/b676d4418bbff3a41f1f5cc3b1938bcf93983a19/experiments/active/2026-12-record-speed/README.md)
and [observations](https://github.com/timClicks/turmite-autoresearch/blob/b676d4418bbff3a41f1f5cc3b1938bcf93983a19/experiments/active/2026-12-record-speed/results/controls.json),
`uv run --frozen experiments/active/2026-12-record-speed/scripts/controls.py`.
Can LLRLRL escape aperiodically at zero speed? Is a sublinear maximum
passage radius in target index possible for any such L/R counter?
Can a fixed strip suffice? No population classification inferred.

18 December follow-up. [Radial replays](https://github.com/timClicks/turmite-autoresearch/blob/b7d0413234f7af52ed872b541cc9a2cc7c40b85d/experiments/active/2026-12-record-speed/results/erasures.json)
measure the greatest distance from entry to an old mark first read
during that episode. At vertical level 256, [erasing one mark](https://github.com/timClicks/turmite-autoresearch/blob/b7d0413234f7af52ed872b541cc9a2cc7c40b85d/experiments/active/2026-12-record-speed/results/single_mark.json)
13 cells from entry for LLRLRL and 242 for RLRLLL changed a turn.
Both regained the original pose after 17 more steps and differed again
at +4096. Does a perturbed sweeper regain its cycle up to a time shift?
One selected event each. Reproduce with `uv run --frozen --offline`
on [erasures.py](../experiments/active/2026-12-record-speed/scripts/erasures.py) then
[single_mark.py](../experiments/active/2026-12-record-speed/scripts/single_mark.py).

### 18 December 2026 · Fast traces across seeds

[Revised record proof](https://github.com/timClicks/turmite-autoresearch/blob/a0a2fb728da55bb8eeaf0fd5943293493ce16589/experiments/active/2026-12-record-speed/PROOF.md) and
[tilted proof](https://github.com/timClicks/turmite-autoresearch/blob/a0a2fb728da55bb8eeaf0fd5943293493ce16589/experiments/archive/2026-12-05-llrlrl-highway/FORWARD-SPEED.md).
For a fixed ant, only finitely many primitive cyclic traces can occur
from finite seeds above any fixed positive speed. The effective bound
from records is enormous. Can the maximum period at speed at least ε
be bounded by a polynomial in 1/ε for LLRLRL? This question concerns
periods after onset, with no bound on transient length.
The same review gives limiting extrema for live count and radius in
the ideal RLRLLL sweeper (§8). These are deductions from the archived
cycle and tile certificates.

### 18 December · What split the reunited pairs?

[Both replays](https://github.com/timClicks/turmite-autoresearch/blob/685890a8638083845b9509fcf036f9e8ecc91df6/experiments/active/2026-12-record-speed/results/reunion.json)
reject the rear-square explanation. Three extra visits by the copy
changed the colour at another site. Why three visits in both selected
detours? No generality inferred. Reproduce with
`uv run --frozen --offline experiments/active/2026-12-record-speed/scripts/reunion.py`.

## 24 December 2026 · Q36, what determines access to the core?

The [fixed-exit study](https://github.com/timClicks/turmite-autoresearch/tree/1b98467ef50a670b65b372315c8acf599f420d5c/experiments/active/2026-12-fixed-exit) found stable times to move 16 steps from depth 48 alongside more frequent inward exits. A disk approximation transferred better at depth 72 than 24, missing its joint holdout criterion. On RLLLRRLRRRLR the number of 88→72 waits per 40→24 wait grew from .648 to 1.278 across 16 paired starts. Does this reflect more paths reaching 88 at least once, or more returns to 88 after the first? Can either be predicted before entering the larger territory? [Nested accounting and between-start SD](https://github.com/timClicks/turmite-autoresearch/tree/1b98467ef50a670b65b372315c8acf599f420d5c/experiments/active/2026-12-fixed-exit/results/nested.csv), [commands and finite misses](kappa-mechanisms-2026-10-15.md). Run uv run --frozen experiments/active/2026-12-fixed-exit/scripts/nested.py on the committed holdout.

## 24 December 2026 · Q36, what does the depth profile encode?

[Experiments and commands](https://github.com/timClicks/turmite-autoresearch/tree/aed33a1e5df215803335971158dec15f92ff5259/experiments/active/2026-12-fixed-exit) and [ledger](kappa-mechanisms-2026-10-15.md). RLLLRRLRRRLR both enters more often and repeats more visits per successful passage. The ranking reverses if each boundary trip supplies only its first 40 passage. In [randomised fields](https://github.com/timClicks/turmite-autoresearch/tree/aed33a1e5df215803335971158dec15f92ff5259/experiments/active/2026-12-fixed-exit/results/profile.csv) the change in escape probability depends strongly on whether the permutation preserves colour counts at each depth. Can we predict this from the pre-launch profile alone? Does the contrast survive independently resampling from each depth histogram with replacement, removing exact-count correlations? Can a forecast made before observing the larger territory predict the change in returns per birth?

### 24 December · why does the shallow turn mix vary between starts?

[Joint test and recipes](https://github.com/timClicks/turmite-autoresearch/tree/a29b7c7005ac544013cd66969e4b1fc24ddf13de/experiments/active/2026-12-fixed-exit), [paired scores](https://github.com/timClicks/turmite-autoresearch/tree/a29b7c7005ac544013cd66969e4b1fc24ddf13de/experiments/active/2026-12-fixed-exit/results/joint.csv), [interpretation and SD](kappa-mechanisms-2026-10-15.md). The independent profile survived replacement. On RLLLRRLRRRLR much of its edited effect survived retaining depth dependence only in the current turn at 25–40. On unedited paths two shallow fractions improved paired decline predictions while barely changing within-window scores. Does the mix reflect which cells move into each band through boundary advance, or which cells the ant rewrites there? A balance of changes due to band membership and phase updates could distinguish those accounts. Can its earlier value anticipate future escape after accounting for the direction and frequency of arrivals? Neither transfer nor growth follows from measuring the larger territory at launch.

### 25 December · Q36, how long does a square have to collect three writes?

[Recipe and samples](https://github.com/timClicks/turmite-autoresearch/tree/1e1b982b068d654d06f9836eee230b774613cfe5/experiments/active/2026-12-fixed-exit), [history](https://github.com/timClicks/turmite-autoresearch/tree/1e1b982b068d654d06f9836eee230b774613cfe5/experiments/active/2026-12-fixed-exit/results/history.csv), [three-write split](https://github.com/timClicks/turmite-autoresearch/tree/1e1b982b068d654d06f9836eee230b774613cfe5/experiments/active/2026-12-fixed-exit/results/revisit.csv), [commands and SD](kappa-mechanisms-2026-10-15.md). On RLLLRRLRRRLR the depth 25–32 difference in right turns was already present when those cells entered at 25. On a fresh 16-start area panel, 95.7% of the mean entry difference came from how many cells had at least three departures at depths 1–24. Does the boundary move past cells faster, or does the ant revisit them less often at comparable exposure times? Compare the time from depth 1 to 25 with the waiting times to successive writes, retaining cells that cross before another write. Check whether the nearly constant R fraction above three masks strongly nonuniform phases. The phase-1 prediction failed and the comparator lacked group support. No inference about how an intervention would change natural growth.

### 25 December · Q36, how far does a twice-written square get?

[Exposure clocks](https://github.com/timClicks/turmite-autoresearch/tree/6faa6d2d6332f09f914a4ae7d19d010db68070f7/experiments/active/2026-12-fixed-exit/results/exposure.csv), [absolute counts](https://github.com/timClicks/turmite-autoresearch/tree/6faa6d2d6332f09f914a4ae7d19d010db68070f7/experiments/active/2026-12-fixed-exit/results/boundary.csv), [commands and paired SD](kappa-mechanisms-2026-10-15.md). On RLLLRRLRRRLR the larger window gave more time at depths 1–24 in all 16 fresh starts, despite fewer third writes. A separate 16-start panel located 95.3% of the increase in low interior counts in cells with exactly two total departures. Can we predict the depth of their third departure from geometry at their second? Follow a cohort defined when the second write occurs, separating any revisit from crossing a given depth first. Preserve unresolved cells at the observation horizon. This would avoid selecting cells by later strip membership. The results so far do not identify an indefinitely frozen population.

## 2026-12-25 · What changes after the Langton discussion

[Discussion and primary sources](https://github.com/nasqret/langton/issues/1).
External theorems below are attributed to their authors. No local Lean or
falsification-harness replay, no new classification by a finite-horizon detector.

* **Q19 and Q25.** [Miller's finite-start result](https://github.com/josh150/rrrll-finite-starts/tree/281f753996d91165139c4d9750fe4defdf0fe660)
  makes RRRLL a useful check on our fits. Its [archived row](https://github.com/timClicks/turmite-autoresearch/blob/7ee107391a15b6ab7bdd7b28ebbfd3288c4457c0/experiments/active/2026-11-survivor-slow-growers/results/growth_fit.csv#L90)
  could not discriminate log from power, yet its maximum box side grows as Θ(log T).
  Every mixed word grows at least logarithmically. Can one control the cost of initially
  off-phase sites in RRLLR, RLLRR, RRLLL and RLLLR? See the [box inequalities and
  phase restriction](../experiments/active/2026-11-survivor-slow-growers/README.md#2026-12-25--what-is-now-known-about-rrrll).
  Keep the registered hazard denominators unchanged.
* **Occupation and Q21.** [slow-ants](https://github.com/rayhandestian/slow-ants/tree/362ea7e0e731ffb04584599e8aca2f2d5facdd85)
  and [Miller](https://github.com/josh150/ant-ising-count/tree/dcdccef8b09bdbc9e38f1bd2661a79e35b5786ee)
  give a precise alternative to inferring mixing from a home fraction. For RRRLL on an
  even torus the steady visible law matches uniform sector counting iff the mark rate
  is 1/4 in each eligible visible state. Does the infinite blank walk sample the same
  face frequencies? The conserved face parity is additive mod two. Its existence
  alone does not settle the non-additive question in Q21.
* **Q23 and Q24.** [Cai's proof](https://github.com/Peiyuan-Cai/langton-ant-spiral-12/blob/b0007b39cd980a59b46b1d0194fa29df2045ddce/paper/main.tex)
  suggests replacing a fixed translation by a fold between successive expanding circuits.
  For RLLLRLRLLL or RLLLLRRL, can one preserve ordered visits across the seams and keep
  every initial discrepancy outside all future reads? [Our finite replay and the
  induction](../experiments/active/2026-12-highway-exact-footprint/README.md#why-the-spiral-keeps-working)
  cover Cai's seeded RL only. The two census observations remain unproved.

### 2026-12-25 · Q19/Q25 · Early crossings in the RRRLL rotations

At first face records through 2^28 moves, RRLLR kept 5C ≤ 2U on all
506 tested pairs of sets. RLLRR, LLRRR and LRRRL broke it, yet all four
kept 50V ≤ 49U. Here V is time in a set, U in its one-step expansion
and C counts crossings touching the set. One blank north-facing walk
per word, nested stops, no seed SD. These are finite observations.
See the [pinned tables and commands](https://github.com/timClicks/turmite-autoresearch/blob/cc02f2421b01f762d4048b004d9f03ce4c1d51f2/experiments/active/2026-12-rrrll-shifts/README.md)
and [three counterexamples](pruning-index/entries/NR-20261225-shift-crossings.md).
The [local-time estimate](../experiments/active/2026-12-rrrll-shifts/PROOF.md)
puts frequently visited faces within logarithmic distance of home.
It leaves open a thinly visited outer region. Can the final site phases
on RRLLR home tails bound 5C−2U above by a constant at every first record?
For the other rotations, can shorter stays bound 50V−49U directly?

### 2026-12-25 · Q19/Q25 · Radial sums survive a local failure

RRLLR kept 5C ≤ 2I on every home tail at every prefix through 2^30,
where I counts all reads touching that tail. The
[per-tail maxima](https://github.com/timClicks/turmite-autoresearch/blob/206900b41c37ee2a3900a987dab60959ca042ea4/experiments/active/2026-12-rrrll-shifts/results/prefixes.csv) are from one blank north start.
A [bounded-distance matching](https://github.com/timClicks/turmite-autoresearch/blob/206900b41c37ee2a3900a987dab60959ca042ea4/experiments/active/2026-12-rrrll-shifts/PROOF.md) at records would suffice
for a logarithmic upper bound. Two hops covered all 25 records, but
[all 256 shell and parity shuffles](https://github.com/timClicks/turmite-autoresearch/blob/206900b41c37ee2a3900a987dab60959ca042ea4/experiments/active/2026-12-rrrll-shifts/results/shuffle.csv) passed too
(32 seeds, eight nested stops, failure-fraction SD zero). A [single
shortage](https://github.com/timClicks/turmite-autoresearch/blob/206900b41c37ee2a3900a987dab60959ca042ea4/experiments/active/2026-12-rrrll-shifts/results/singleton.csv) disproves exact two-hop matching
at all times. See [P6–P11 and reproduction](../experiments/active/2026-12-rrrll-shifts/README.md)
and [NR-20261225-rrllr-local-matching](pruning-index/entries/NR-20261225-rrllr-local-matching.md).
Can the radial sums be bounded directly, allowing the cancellation
distance within a shell to grow? No asymptotic conclusion yet.

### 2026-12-25 · Q19/Q25 · The common contraction conjecture

For each of the five blank rotations write U and V for pre-turn time
at face distance at least d and d+1, respectively. Can V ≤ ρU + K
hold with common ρ < 1 and bounded K for every prefix? The
[partial proof](https://github.com/timClicks/turmite-autoresearch/blob/6c8b045a461a1eb4d9c489230a00e852cca946a3/experiments/active/2026-12-rrrll-shifts/CONTRACTION.md) gives ρ=71/72, K=7
when the fraction of U crossing an edge incident to the outer region
is ≤2/5 or ≥5/6. The high end uses the forced return to a corner.
The conjecture is equivalent to a uniform affine bound on the number
of different outer faces reached in terms of U−V. The intermediate
crossing range is open. The [all-prefix test](https://github.com/timClicks/turmite-autoresearch/blob/6c8b045a461a1eb4d9c489230a00e852cca946a3/experiments/active/2026-12-rrrll-shifts/README.md)
through 2^28 per word found no V/U above 49/50, with one deterministic
blank north start each. A stronger residence prediction failed
([NR-20261225-high-frequency-stays](pruning-index/entries/NR-20261225-high-frequency-stays.md)).
Can the order of corner visits limit first discoveries even in the middle
range, where the clocks and time per crossing alone permit escape?

### 2026-12-25 · Q19/Q25 · How does the second eastbound pass get there?

For the five blank rotations let k count independent cycles of the
outer graph of distinct crossed edges. The [branch proof](https://github.com/timClicks/turmite-autoresearch/blob/7ff2509d97f03e8087e1667ce9a066fa38f17849/experiments/active/2026-12-rrrll-shifts/DISCOVERY.md)
gives F ≤ 10⁹(B+k+1) at every layer and prefix. For RRLLR and RLLRR
a tree or a few long cycles cannot sustain a failure. It is enough to
control bounded-length cycles on bounded-occupation faces. The L-first
words force cycles even on initial runs of discoveries.

With arbitrary exterior repositioning, [two passes per row](https://github.com/timClicks/turmite-autoresearch/blob/7ff2509d97f03e8087e1667ce9a066fa38f17849/experiments/active/2026-12-rrrll-shifts/DRIVE.md)
cover n² squares for 7n−4 exterior reads on RRLLR and 3n on LLRRR.
Both are proofs for driven squares. [Oracle checks and commands](../experiments/active/2026-12-rrrll-shifts/README.md)
cover n=1..32 with no randomness.
[NR-20261225-driven-rows](pruning-index/entries/NR-20261225-driven-rows.md)
excludes perimeter accounting under those inputs only. Can one charge
repeated passages in the same direction to the actual exterior history
when the charged set is just one separating layer? All four shifted
upper bounds remain open.

### 2026-12-25 · Q19/Q25 · Opposed passages in RRLLR

For the blank RRLLR walk write M for pairs of left instructions at
one site, A then E, crossing the same way on edges touching the exterior.
The [new estimate](https://github.com/timClicks/turmite-autoresearch/blob/8105b38e2f960cdbb97532ba3e29d7f7af517280/experiments/active/2026-12-rrrll-shifts/CONTINUITY.md)
gives F ≤ 225(B+1+M). For pairs going east on the eastern side of
home or north on the northern side, with P exceptions, continuity
gives F ≤ 4·10¹⁰(B+1)+40,000P. This covers unfinished excursions.
The [exact checker](https://github.com/timClicks/turmite-autoresearch/blob/8105b38e2f960cdbb97532ba3e29d7f7af517280/experiments/active/2026-12-rrrll-shifts/scripts/check_continuity.py)
verifies the local steps. [Recipe](../experiments/active/2026-12-rrrll-shifts/README.md).
No additional trajectory observations.

It is enough to bound the number of site-disjoint matches between
oppositely projected pairs within the groups of cuts in the proof.
Can clockwise order at the ends of two oppositely directed stretches
force a cost that is invisible to their total displacement?
The controlled rows of NR-20261225-driven-rows still have an external
reset between passes and do not satisfy the continuity argument.

### 2026-12-28 · Q19/Q25 · Driven squares and the RRLLR crossing excess

The driven RRLLR squares of DRIVE.md end with `5C − 2U = 4n² − 6n − 2`, from
their final port colours. So a constant upper bound on `5C − 2U` for blank
RRLLR cannot come from an argument that also holds for those squares and
charges only exterior reads, perimeter and resets. It needs a property such
as continuity of one blank walk. The registered claim that the excess exceeds
the exterior reads from n = 3 failed at n = 3 (16 against 17) and holds from
n = 4. A weaker bound `5C − 2U ≤ K B + A` already suffices for logarithmic
growth. [Proof and checks](../experiments/active/2026-12-rrrll-shifts/DRIVEN_EXCESS.md),
[NR-20261228-driven-crossing-excess](pruning-index/entries/NR-20261228-driven-crossing-excess.md).
The blank-start bound remains open.

### 2026-12-29 · Q19/Q25 · Driven squares and the weaker RRLLR crossing bound

On the driven RRLLR squares every exterior read is based on a face sharing an edge
with the square, so the layer time is `B = 7n − 4`. With the excess
`4n² − 6n − 2`, `5C − 2U − B = 4n² − 13n + 2`, positive from n = 4. So the
weaker sufficient bound `5C − 2U ≤ K B + A` fails on these squares for every
fixed K and A, and an argument for it that is valid for the drive must use a
property such as continuity, as for the constant bound. Registered W1–W3 held.
[Proof and checks](../experiments/active/2026-12-rrrll-shifts/DRIVEN_LAYER.md),
[NR-20261229-driven-layer-excess](pruning-index/entries/NR-20261229-driven-layer-excess.md).
The blank-start bounds remain open.

## Proof priorities

**29 December 2026.** Oliver Boersma’s [Lean formalisation](https://github.com/oliverboersma/langtons-ant-4x4/blob/5596abe20bf15174450d7d2b05ef32931a3fd680/lean/Steady.lean)
settles the positive-speed implication for finite seeds. His proof
credits T. S. McNamara for the theorem and the record argument. See
[the replay and precise scope](https://github.com/timClicks/turmite-autoresearch/blob/30d5b4c089c6920c792343a62fd3c00f849d7e11/experiments/active/2026-12-record-speed/REFEREES.md#lean-replay).
Sublinear motion can still be unbounded. Here is where another proof
would change what we know or can check.

### Written proofs to formalise

1. **How slow must a strip walker be?** Start with
   [§3](https://github.com/timClicks/turmite-autoresearch/blob/30d5b4c089c6920c792343a62fd3c00f849d7e11/experiments/active/2026-12-record-speed/PROOF.md#3-a-stronger-bound-in-a-strip).
   Beyond the seed, record each entrance through a cut by state and
   height relative to its first entrance. Prove that equal lists at
   two cuts reconstruct translated forward boards at their last entries,
   even if the absences lasted different times. Then apply Boersma’s
   [certificate](https://github.com/oliverboersma/langtons-ant-4x4/blob/5596abe20bf15174450d7d2b05ef32931a3fd680/lean/Steady.lean#L269-L278). Distinct lists give an
   Ω(N log N) cost for N new levels without a highway when entry-height
   ranges are uniformly bounded. This is the shortest route to a
   quantitative strengthening.
2. **How many fast highways can one machine support?** Preserve the two
   record times in [`match_highway`](https://github.com/oliverboersma/langtons-ant-4x4/blob/5596abe20bf15174450d7d2b05ef32931a3fd680/lean/Steady.lean#L409-L443).
   [§2](https://github.com/timClicks/turmite-autoresearch/blob/30d5b4c089c6920c792343a62fd3c00f849d7e11/experiments/active/2026-12-record-speed/PROOF.md#finitely-many-fast-highways-with-an-effective-bound)
   needs a certificate *inside* a short block beyond the seed. Prove
   a bound on primitive period uniform over finite starts at each fixed
   positive speed floor. The existing existential highway conclusion
   loses the block length. The transient can still be arbitrarily long.
3. **Which marks remain live between sweeps?** For the prepared RLRLLL
   seed, connect the [tile lemmas](https://github.com/timClicks/turmite-autoresearch/blob/30d5b4c089c6920c792343a62fd3c00f849d7e11/experiments/active/2026-12-record-speed/scripts/RecordJoins.lean)
   to the [row table](https://github.com/timClicks/turmite-autoresearch/blob/30d5b4c089c6920c792343a62fd3c00f849d7e11/experiments/active/2026-12-record-speed/PROOF.md#8-how-memory-varies-within-a-sweep).
   Prove that a write and its next read are at most 16 cycles apart,
   then certify the two, four and two live cells per ordinary row.
   This would check the square-root count even inside a sweep. It says
   nothing about the number of bits needed to describe those marks.

### Open mathematics

* **RRLLR, Q19/Q25.** For the blank north start, bound the number of
  site-disjoint opposed matches by O(B+1) for an admissible choice of
  grouped cuts at each layer and prefix, where B counts time on that
  layer. [The reduction](https://github.com/timClicks/turmite-autoresearch/blob/db176360351b0722d6922646db16947050eacfba/experiments/active/2026-12-rrrll-shifts/CONTINUITY.md)
  explains why charging the return detours would suffice. A proof must
  use continuity, since external resets can supply repeated crossings.
* **Expanding spirals, Q23/Q24.** Begin with the [two-phase clock of
  RLLLRLRLLL](https://github.com/timClicks/turmite-autoresearch/blob/7ee107391a15b6ab7bdd7b28ebbfd3288c4457c0/experiments/archive/2026-10-sweeper-generalisation/README.md).
  Define a circuit map that inserts straight runs and preserves the
  order of reads at each corner. Prove closure over both phases and
  exclude all earlier discrepancies from future reads. Entry from blank
  needs its own certificate. The finite clock alone proves neither.
* **Cube-root growth.** Try bounding the ranked departure counts in an
  area-doubling interval. [A sufficient pair of bounds](cube-root-hypothesis.md#29-december-2026--a-ceiling-on-width)
  would allow highly visited cells while controlling the total cost.
  A width theorem would also require a geometric bound.

## 2026-12-29 · Q24 · How long does the rectangle lag?

In the [paired scan](https://github.com/timClicks/turmite-autoresearch/blob/a290612a8f8a143c3f76a8cc344c2e7cd9aef31d/experiments/active/2026-12-highway-exact-footprint/README.md#census-results), K=1 had 53
rectangle refusals in 571 recorded blank starts. The poses of all
53 already repeated. Of these, 49 also repeated the full colour
word and four needed a finite list of exceptions. At K=3 only
three rectangles still failed. [Reproduction](https://github.com/timClicks/turmite-autoresearch/blob/a290612a8f8a143c3f76a8cc344c2e7cd9aef31d/experiments/active/2026-12-highway-exact-footprint/README.md#census-reproduction)
uses scripts/census.py with highway_decider_dump. These are
configuration checks, with no inference about perturbed starts
or extension to spirals.

Can a blank start have a turn-neutral exception at or after K=1
when its eventual word omits a colour? All four cases here use
every colour, versus zero exceptions in [216 partial plans](https://github.com/timClicks/turmite-autoresearch/blob/a290612a8f8a143c3f76a8cc344c2e7cd9aef31d/experiments/active/2026-12-highway-exact-footprint/results/census/paired.csv).
There is a local constraint worth separating from entry. By the
[visit-order proof](https://github.com/timClicks/turmite-autoresearch/blob/a290612a8f8a143c3f76a8cc344c2e7cd9aef31d/experiments/active/2026-12-highway-exact-footprint/README.md#why-a-finite-list-suffices),
a group of m phases equal modulo integer drift multiples reads ranks
0 through m−1 modulo n on fresh cells. Thus partial coverage means
every group has size less than n. At a cell with just the last r
visits still to come, a different initial colour can preserve the
path only if its next r cyclic turns match the r turns starting at
rank m−r. This condition can be tested on the word. It says nothing
about whether a blank-start prefix can supply that colour.

Recorded 30 December 2026: the
[finite ranked-departure test](../experiments/active/2026-12-ranked-local-times/README.md#completed-study--30-december-2026)
found no growth of the normalized maximum across the two main windows of six rules.
The bounds remain unproved. A per-start test is needed for the mixed behaviour of RLLRRLLLLLLL.

Recorded 31 December 2026: the
[larger-area RLRLRLLL test](../experiments/active/2026-12-rlrlrlll-large-area/README.md#completed-study--31-december-2026)
found a continuing but slower decline in normalized doubling time on fresh starts.
The frozen inverse-log forecast failed against a flat forecast. Open: whether the
normalized time approaches a positive constant, and why the normalized maximum
falls faster than the bulk.
Recorded 1 January 2027: the
[fast-front test](../experiments/active/2027-01-rllrrlllllll-fast-front/README.md#completed-study--1-january-2027)
found that six of sixteen fresh RLLRRLLLLLLL starts entered a compact fast mode that persisted
through the remaining observed bands. Neither registered predictor reliably anticipated the
switch. Open: which local event triggers it, and whether the slower interior-abandoning
behaviour seen post hoc on seed 20270101210 is a distinct stable mode.
