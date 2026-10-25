# Lab notebook: What carries the interior time budget?

Append-only. Newest entry last. Never edit an old entry; correct it with a new one
(`corrects: <timestamp>`). Tags: intent, assumption, observation, interpretation,
surprise, decision, dead-end, question, deviation. See `experiments/README.md`.

### 2026-10-24 09:58 (+1300) · 11994d0 · intent
Session start. Goal from `notes/ACTIVE.md` Priority 1: explain boundary access. Read the evidence ledger, the
first-passage and boundary-return-map READMEs and `notes/kappa-mechanisms-2026-10-15.md`. Plan: choose one
discriminating test (ACTIVE sequence step 2) before any new run. Candidate: what kind of motion makes up the
long interior excursions. No measurement yet.

### 2026-10-24 09:58 (+1300) · 11994d0 · decision
Pruning preflight: index revision `11994d0397612939d1c8afd7e93c920a0bd2e94d`; queries in README; only candidate
`NR-20261022-additive-laws-order-blind` matched on the substring "transitions" in an extractor description;
membership predicate and objective (additive law group) do not overlap with excursion kinematics. Decision: run,
as analysis of existing data only.

### 2026-10-24 09:58 (+1300) · 11994d0 · assumption
Dropped a first draft that used Kac's lemma as support for a diffusive mechanism: any near-uniform walker gives
`E[T] ~ A/P`, so it is BO-01 again (advisor review). Only `nu` (T given max depth) and the shuffle
mean-preservation `Q(0)` can separate the explanations; `nu - theta_h = 1` is forced by the identity and is used
as an estimator check only. Added a third explanation (rim-running) because RD-04's reach is a Chebyshev
distance, not a depth. Status: untested.

### 2026-10-24 09:58 (+1300) · 11994d0 · observation
Disclosure of what I have and have not seen of the development cohort before registering. Seen: the
boundary-return-map README results (population-weighted `r*`, time-weighted `r*_t`, shallow/deep `G(8)` split by
`maxdepth`). Seen as raw text only: the header of one `dep.csv` and the first three rows of one `rep.csv` and
`hist.csv` (stratum-0 rows). Not computed: `nu`, `theta_h`, `rho`, `Q(r)`. Sampler check:
`examples/boundary_return_map_sampler.rs` computes depth by an uncapped `u32` BFS (only the shuffle classes
saturate at 64+), so `maxdepth` does not saturate.

### 2026-10-24 09:58 (+1300) · 11994d0 · decision
Registered H-D / H-B / H-R, O1-O4, controls (rw:301 identity `Q = 1`, `nu` in [1.7, 2.3]) and decision table in
the README, to be committed before any statistic is computed. Own expectation recorded as `nu` in 1.3-1.8 and
`Q(0) < 0.7`, i.e. that the pre-declared hypotheses will probably not be supported cleanly.

### 2026-10-24 10:12 (+1300) · 7383a35 · decision
Implementation choices fixed BEFORE any statistic is computed (the registration left them open; none changes a
threshold). (1) `hist.csv` bucket k = bit length of T, so strata map to buckets {1,2}, {3,4,5}, {6..9}, {>=10}:
edges align, no stop. (2) Weight `w = N_s / n_s` per (spec, band, stratum), N_s from hist, n_s = sampled rows incl.
censored ones; a stratum with N_s > 0 and n_s = 0 is reported as missing mass, not dropped silently. (3) O1 fit:
unweighted least squares across the qualifying log2-h bins of (weighted mean log2 h, weighted mean log2 T); bins
[4,8),[8,16),[16,32),[32,64),[64,128), needing >= 30 sampled departures; a departure enters its run's range only if
h <= (area/perim)/2. (4) O2: weighted survival at h = 4, 8, 16, 32, 64 with >= 30 sampled departures at or above h,
denominator the total weight of the run set; unweighted LS of log2 S on log2 h. (5) O3: weighted median of
(|dx|+|dy|)/h over stratum 3, uncensored, 4 <= h <= L/2. (6) O4: pooled ratio of weighted population means (all four
strata, censored baselines and replicas at the recorded cap value). (7) Family = first six letters of the rule,
12 families. (8) Sampler eligibility gap, found while reading it: an excursion whose undo log reaches the cap is
never sampled although `hist` counts it (the same kind of gap as RD-05). I will report the share of stratum-3 hist
mass in buckets >= 23 (T >= 2^22) per run, and the share of runs with n_3 < 48. (9) Pooling is departure-weighted,
so high-flux rules dominate; a per-run-normalised variant is run as a labelled post hoc sensitivity, never as the
registered verdict.

### 2026-10-24 10:40 (+1300) · b635bd2 · observation
Built `results/{dev,ctl_rw,ctl_rotor}_{dep,strata}.csv` with `scripts/build.py` (dev: 8252 departures, 72 spec files)
and ran `analyze.py controls`. rw:301 identity: `Q = 1.000` at r = 0, 8, 32, 0 violations of 89 departures.
rw:301 territory: `L = A/P` about 2.6, max interior depth 7, no stratum-3 departures, so `nu` is NaN (no bin has 30
departures in [4, L/2]). Also seen, no prediction registered: rotor point values (`Q0` 0.258, `Q8` 0.231, `Q32` 0.439;
`theta_h` 1.38 from 3 points). I saw these before running anything on the cohort and they do not set a threshold.
The cohort analysis (`analyze.py cohort`) has NOT been run.

### 2026-10-24 10:40 (+1300) · b635bd2 · deviation
The registered rw control for `nu` is not evaluable (above); the registered contingency (more rw seeds) cannot help
because the cause is the walker's ragged territory. Replaced by a synthetic known-answer calibration (planted `nu`,
and a simple random walk in a disc), registered in README "Amendment 1" before it is run. Gate for the cohort
verdict amended there; no threshold of the original decision table changed.

### 2026-10-24 10:40 (+1300) · b635bd2 · question
Rotor `Q0` far below 1 hints that the within-depth-class shuffle shortens rotor excursions a lot (hidden arrows are
rewritten, so this is not a surprise for the rotor). Whether the ant behaves like that is exactly O4. I am noting my
guess here (ants closer to 0.3-0.7 than to 1.0) without it being a prediction; the registered expectation stays
as in the README.

### 2026-10-24 09:59 (+1300) · 67c3e2f · deviation
corrects: the "2026-10-24 10:12" and "2026-10-24 10:40" entries and the README "Amendment 1" heading time. Those
times were guessed, not read from the clock (`date` reads 09:59 when the amendment was committed in 67c3e2f). The
true times are therefore about 09:59-10:00 for both; order of events is unchanged and verifiable from git history:
registration 7383a35, estimator details b635bd2, controls + amendment 67c3e2f, cohort statistic still not run.
All later timestamps in this experiment come from `date`.

### 2026-10-24 10:00 (+1300) · 784275d · observation
Ran `scripts/calibrate.py all` (seed 2026102402, 200 replicates x 72 runs, 15 s; `results/calibration_all.json`).
C-A: weighted `nu_hat` bias vs planted +0.002 (1.0), +0.003 (1.5), +0.008 (2.0), sd 0.016-0.025: passes (<= 0.15).
Naive (unweighted in the stratified sample) bias -0.069, +0.075, -0.065: below the registered 0.2 line, so the
stratification trap is **moot for this estimator** (it bins on h, which removes most of the T-selection); I
reported it as moot, not as a rescue. C-B (simple random walk in a disc, L = 56.7, 0 censored of 60000): unstratified
truth `nu` = 1.957 (in [1.6, 2.4]), `theta_h` = 1.07 (the H-D prediction is 1), weighted bias vs truth -0.002 (<= 0.2):
passes. So H-D's bracket [1.7, 2.3] is a sound reference for a depth-walk in this finite range, and the amended gate
is met. The cohort analysis is about to be run for the first time.

### 2026-10-24 10:02 (+1300) · 2cb2cb1 · deviation
The first `analyze.py cohort` run printed all numbers but withheld the verdict: the script still applied the original
rw-nu gate instead of Amendment 1's gate. This was my code lagging the registered amendment, not an outcome-driven
change. I had **seen the printed pooled numbers** (nu 1.91, Q0 0.32, rho 0.82) before fixing it; the fix only changes which
registered gate is evaluated and adds the two registered named cases, so no verdict logic depends on the numbers seen.
Rerun gives `gate_amendment1_met = true`.

### 2026-10-24 10:02 (+1300) · 2cb2cb1 · observation
Cohort (`results/dev_analysis.json`): pooled nu 1.91 [1.76, 2.17], theta_h 0.86, nu - theta_h 1.04, rho 0.82 [0.74, 1.09],
Q(0) 0.32 [0.21, 0.52], Q(8) 0.53, Q(32) 0.85. Bands agree. Replica cap-censoring 0 at r = 0. Verdict by the registered
table: H-D no (Q), H-B no (nu), H-R excluded; the named case "diffusive depth but needs ordered structure" holds.

### 2026-10-24 10:02 (+1300) · 2cb2cb1 · surprise
nu is **higher** than my recorded expectation (1.3-1.8) and sits on the simple-random-walk value; I had guessed
tortuous or Levy-like transit. Q(0) was as expected. The combination (random-walk exponents, 3x shorter times when the
arrangement is destroyed) is what makes this informative: structure sets an amplitude, not an exponent.

### 2026-10-24 10:02 (+1300) · 2cb2cb1 · interpretation
Reading, confidence moderate: depth diffusion with a field-set amplitude. Alternatives not excluded: (a) the shuffle
changes the *entry* law (which departures go deep) rather than the interior diffusivity; (b) the shuffled field is a worse
reference than a true random walk on the same territory, so "3x" is a statement about the shuffle, not about the ant
relative to a random walker; (c) a few rule classes carry most of the effect (departure-weighted pooling; the
run-normalised variant agrees). Next test that separates (a)/(b): a random-walk interior in the same sampler, and a
per-rule amplitude c_T = median T / h^2 in h in [8, 16) as a candidate predictor for the held-out kappa (Stage 2).

### 2026-10-24 10:06 (+1300) · 4db2f35 · surprise
Review prompted a check I should have done before registering the range: 87.5% of the weighted interior time sits at
max depth h > L, 6.9% at L/2 < h <= L, only 4.9% inside the registered fit range (4 <= h <= L/2); departures with h > L/2 are
1.7% of the total. The median long excursion reaches h ~ 0.86 L and the 90th percentile 2 L. The L/2 cutoff, copied from the
"territory depth" intuition, was wrong for this purpose (a disc has max depth ~ 1.8 L). Registered verdicts stand as computed
but the headline claim about the time budget is not supported by the registered nu.

### 2026-10-24 10:06 (+1300) · 4db2f35 · observation
Post hoc extension (`posthoc_range.py`, seed 2026102403): nu 1.84 [1.70, 2.13] (h <= L) and 1.86 [1.82, 2.18] (h <= 2L), against
the same estimator on the random-walk disc 2.00 and 2.04; theta_h 0.82 / 0.80 against 1.09 / 1.16. So the h^2 law persists
over the range that holds the time. The deviation in theta_h is not yet tested (no interval at extended range).

### 2026-10-24 10:06 (+1300) · 4db2f35 · interpretation
Downgraded in README "Corrections" 1-4: "diffusers" -> "random-walk-like on three summaries, rotor-like compact exploration
not excluded"; "structure sets the amplitude" -> hypothesis (no replica depth was recorded, so shuffled-field exponent never
measured); "no change at r = 32" -> "within error of no change". Open for Stage 2 (not registered): record replica depth to measure the
shuffled exponent; a random-walk interior in the same sampler for a same-territory mean-time comparison; rotor seeds at matched
area through this pipeline; distinct cells per excursion (compact vs diffusive) from the existing `seen` set; a test of the theta_h gap.

### 2026-10-24 10:08 (+1300) · 3804556 · decision
End of session. Built and executed `notebook.ipynb` (`scripts/build_notebook.py`, reads only committed results/); added a
pointer in `notes/ACTIVE.md` step 2. Deliberately NOT done: an evidence-ledger claim (the catalogue pins one common
`source_revision`, so a later-commit claim changes its design: left for the user), a blog post, a Stage 2 registration
(depends on which of the open options is chosen), and any fresh-seed / fresh-family confirmation. No claim here has been attacked
with the falsification harness (the statements are about interior-excursion statistics, not a classification). Tests were not rerun
(no change to src/). Clock for this session was read with date.

### 2026-10-25T19:28:47+13:00 · 68d0535 · deviation

Append-only correction from the replica-depth continuation: actual original run markers give
cap2^20,K16,gap64,reps8, not the cap2^22/K48 used in diagnostic prose/code. Bucket21, not23,
starts at the actual cap. First-K/gap weights require exchangeability, not exact HT sampling.
Small overflow/censor fractions do not bound missing mean time; "up to6%" mean-bias language is
withdrawn. README correction appended; no generated data rewritten. New calibration deliberately
demonstrates selection bias under time drift. New experiment remains gated on release/oracle tests.
