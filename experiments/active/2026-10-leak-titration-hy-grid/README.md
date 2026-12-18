# Leak titration: is there a threshold where the ant's compact edge fails?

## Question and registered prediction

Registered 2026-10-28 21:15 NZDT (+1300), base commit `60c59c22b518f367c97e6a2ed91d7e3c7766b80b`,
**before any code for the new walker and before any run**. Requested by the project owner, who framed
it as finding the percolation threshold at which the ant's coherent boundary shatters.

### What is already known (and shapes this design)

From `experiments/active/2026-10-wall-vs-memory/` (six core-class rules, `probe 27 16384`):

- The *leak* is the probability EF that the turn on a fresh (never departed) cell is replaced by a
  fair random R/L. The walker `hy:RULE:0:EF:SEED` is exactly this dial.
- EF = 0 (the ants): compact, early a 0.59-0.71, beta 0.50-0.55. EF = 0.1: all six condition means
  still compact, early a up by +0.028 on average. EF = 1 (F1): all six porous, early a 0.86-0.91,
  beta 0.84-0.89 (`NR-20261026-wall-vs-memory-no-wall-porous`).
- **The forced-L control has already been run as a deterministic policy** (Stages 3 and 3b):
  forced L on fresh ground was never porous (0 of 106 rules). It gave compact growth, or ordered
  structures (highways in 2 of the 6 rules here, square fillers elsewhere). Stage 3c showed
  that *random but bounded* fresh turns ({R, U} or {L, U}) also stay compact (1 porous run in 196),
  while random *unbounded* ones ({R, L}, {R, L, U}) are porous or near it. The best current reading
  is that compactness follows the **bound on fresh runs** (how far the walker can go into fresh
  ground before stepping back onto departed territory), not determinism or the handedness of R.

The dial EF therefore does something specific: for every EF > 0 fresh runs are **unbounded**, with an
exponential tail whose scale ell(EF) shrinks as EF -> 0 (a run continues outward only through R/L
alternations, probability about (EF/2)(1 - EF/2) per pair). At EF = 0 runs are bounded (<= 4 cells).

### The question

A finite-window sweep in EF will show a sigmoid from compact to porous whatever the asymptotics are,
so "where is the tipping point" is only meaningful together with **how the tipping point moves with
time**. The registered question is:

> As the territory grows (octave windows from 2^14 to 2^29 steps), does the EF at which growth turns
> non-compact stay put (a genuine threshold EF_c in (0, 1)), drift towards 0 (every leak eventually
> wins: EF_c = 0, a relevant perturbation with a crossover time t_x(EF)), or drift towards 1 (the
> compact edge eventually absorbs any partial leak)?

This is the finite-size-scaling logic used for percolation thresholds: crossing-probability curves
for different system sizes intersect at p_c and sharpen; if they do not intersect but slide, there is
no threshold at the sizes studied.

### Scenarios

- **H-threshold (EF_c in (0, 1)).** The compact and porous states are each self-sustaining and a sharp
  transition separates them. Predicts: the crossing point EF*(W) is stable across windows and the
  transition width w(W) shrinks.
- **H-down (EF_c = 0).** The leak is a relevant perturbation: any EF > 0 eventually makes growth porous,
  after a crossover time t_x(EF) that grows as EF -> 0. Predicts: EF*(W) decreases with window.
- **H-up (no transition below EF = 1).** The deposited tendrils have a finite scale ell(EF), which a
  growing compact territory sees as surface roughness. The porous look at intermediate EF is a
  transient. Predicts: EF*(W) increases with window.

### Walker `lk:RULE:B:EF:SEED` (to be implemented after this registration)

The ant `RULE`, except on a fresh (never departed) cell: with probability EF the turn is a fair random
R or L, otherwise the fixed *base* turn B (R or L). Revisited cells use the rule. Colour advances as in
the ant. Freshness is the never-departed flag of `HybridWalker` (bit 7). One SplitMix64 draw per step,
consumed on every step: the low 32 bits decide whether the fresh step leaks (`< floor(EF * 2^32)`), and
the high 32 bits pick R (below 2^31) or L, exactly as `HybridWalker`.

On a fresh cell the turn is R with probability 1 - EF/2 under base R, and L with probability 1 - EF/2
under base L.

Exact identities (oracle tests, gate T0, before any measurement):
- `lk:RULE:R:EF:S` = `hy:RULE:0:EF:S` step for step (all rules, EF, seeds);
- `lk:RULE:B:0:S` = `ft:RULE:B` step for step (every seed gives the same trajectory);
- `lk:RULE:L:1:S` = `lk:RULE:R:1:S` = F1 (`hy:RULE:0:1:S`) step for step;
- `lk:` equals an independent sparse reference written from this paragraph.

### Design (frozen)

- **Rules:** the six Stage 1 rules (`experiments/active/2026-10-wall-vs-memory/results/rules.txt`):
  `RLRLLRRLRLR`, `RLRLLRRRRRRR`, `RRLLLRLRRRLL`, `RRLLRLLRLR`, `RRRLLLLR`, `RRRRLLLLLLLR`.
- **Seeds:** 2026102601..2026102608 (the Stage 1 seeds) at every EF. A given seed fixes the draw
  stream, so neighbouring EF values share random numbers until their trajectories diverge (common
  random numbers; this smooths curves in EF and is noted, not corrected).
- **Grid:** EF in {0, 0.05, 0.10, ..., 1.00} (21 values), registered whole now; **no adaptive fine
  sweep** (a fine sweep chosen after seeing the coarse one would need its own registration).
- **Arms:** base R (the user's main dial) at all 21 EF; base L (the forced-L control turned into a dial)
  at EF 0..0.95 (EF = 1 is the same trajectory as base R, identity above). At EF = 0 the walker ignores
  its draws, so one run per (rule, base) is made (seed 2026102601). Total 6 + 960 (R) + 6 + 912 (L) =
  **1884 runs**.
- **Instrument:** `probe 29 32768` (octave windows to t = 2^29; board 32768, 2 GiB per run). The probe's
  `k` is log2 of the window's end t. Rows for k <= 27 equal those of `probe 27 16384` when the run has
  not escaped (the board only sets where a run stops); gate T1 checks this.

### Observables (per run)

From the probe rows (A area, P perimeter including hole edges, w x h bounding box, `new_cells`,
`boundary_steps`), in four disjoint 4-octave windows **W1 = k 14..17, W2 = 18..21, W3 = 22..25,
W4 = 26..29**:

- beta_W: slope of ln P against ln A (compact 1/2; porous towards 1). **Primary.**
- a_W: slope of ln A against ln t (area exponent; 2/3 for the cube-root regime).
- At window ends t = 2^17, 2^21, 2^25, 2^29: L = A/P (the requested compactness, which grows like
  sqrt(A) even for a disc, so it is reported but not used to locate a threshold), and the scale-free
  shape ratio Pi = P / (2(w + h)) (bounded for a compact blob; grows for a porous one).
- c and kappa per octave (c = new_cells / boundary_steps; kappa = (boundary_steps / (t/2)) / (P/A)), and
  their time slopes g_c, g_k per window. **Note:** dA/dt = c kappa P/A is an identity, so it cannot fail.
  A time-flat c·kappa is also expected in *both* phases: its drift is 2a - 1 - a·beta, which is 0 for
  (a, beta) = (2/3, 1/2) and about -0.01 for (0.9, 0.9). So c·kappa is reported as a consistency check
  of the bookkeeping, **not** as a phase diagnostic.

A run is **non-compact in window W** if beta_W > 0.70 (midway between the ants' 0.50-0.57 and F1's
0.84-0.89), or if it escaped the board before the end of W. A compact walker cannot escape: at
2^29 its width is of order t^(1/3) ~ 10^3 cells, far below the 16384-cell half-board. Escapes are
also classified descriptively as highway-like (bounding-box aspect >= 4 at the last row) or not.

### Primary analysis (per base, per window)

Phi(EF, W) = fraction of runs non-compact in W, pooled over rules x seeds (48 runs; 6 at EF = 0).
Fit a logistic Phi = 1 / (1 + exp(-(EF - EF*) / w)) by binomial maximum likelihood over the grid,
giving the crossing point EF*(W) and width w(W). Uncertainty: rule-cluster bootstrap (resample the 6
rules with replacement, keep their seeds), 10,000 resamples, numpy `default_rng(20261028)`, rules sorted
before resampling; 95% percentile intervals. Fits that put EF* outside [0, 1] are reported as "< 0" or
"> 1" (for instance, every leaking condition already non-compact).

**Base R readings** (Delta = EF*(W4) - EF*(W2), with its bootstrap 95% interval):
- **H-threshold:** |Delta| <= 0.05, the interval inside [-0.10, +0.10], and w(W4) < w(W2).
- **H-down:** Delta <= -0.05 and the interval entirely below 0; or Phi(EF = 0.05, W4) >= 0.5.
- **H-up:** Delta >= +0.05 and the interval entirely above 0.
- **Anything else:** unresolved at this horizon (reported as such, with W3).

**Base L** (the forced-L control): primary on the four rules whose `ft:RULE:L` did not form a highway in
Stage 3 (`RRLLLRLRRRLL`, `RRLLRLLRLR`, `RRRLLLLR`, `RRRRLLLLLLLR`); the two highway rules are reported
separately, since an escaping highway counts as "non-compact" for reasons unrelated to porosity.
Fresh-run statistics are mirror-symmetric between the bases (an outward staircase needs R/L alternation,
probability (EF/2)(1 - EF/2) per pair under either base), so the bound reading predicts that
**|EF*_L(W) - EF*_R(W)| <= 0.10 at W2, W3 and W4**, computed on the same four rules. A reading in which
R's handedness builds the wall predicts EF*_L clearly below EF*_R.

**Sensitivity (reported, not scored):** non-compact thresholds 0.65 and 0.75; escapes excluded instead
of counted; per-rule EF* (8 seeds each, coarse).

### Secondary, descriptive: a scaling collapse

The scale ell(EF) is computed independently, from a seeded Monte Carlo of an isolated fresh run in an
empty plane (`scripts/fresh_run_scale.py`: the walker arrives on a fresh cell from a departed one and
turns as the fresh rule does until it steps onto a departed cell; 10^6 runs per EF, seed 20261028). This
ignores the territory, so it is an upper bound on real fresh runs. If H-down holds, I will test whether
Phi(EF, W) collapses as a function of t / ell(EF)^z for a single z, report the best z and the residual,
and set it against the heuristic z = 3 (a tendril matters once the width t^(1/3) reaches ell). If
H-threshold holds, the collapse to try is in (EF - EF_c) t^(y) with one exponent y. Both are
exploratory: no class claim is made from a sigmoid, and none is made from a collapse at these sizes
without a calibrated control.

### Gates (if one fails, nothing is scored)

- **T0:** `cargo test --release --locked --test leak_walker` (identities and sparse reference above).
- **T1:** every `lk:RULE:R:EF:S` row with k <= 27 for EF in {0, 0.1, 1} and the Stage 1 seeds equals the
  committed `hy:RULE:0:EF:S` row in `experiments/active/2026-10-wall-vs-memory/results/probe.csv` field for
  field except the label (EF = 0: seed 0 there, any seed here; Stage 1 rows that stop at an escape are
  compared up to their last k).
- **T2:** every `lk:RULE:L:0:S` row with k <= 27 equals the committed `ft:RULE:L` row in
  `.../results/stage3_probe.csv` up to its last k.

### Predictions and priors (stated before running)

- **Primary (base R):** H-down about 40%, H-threshold about 25%, H-up about 15%, unresolved about 20%.
  For H-down: EF = 0.1 already raised early a by +0.028 in Stage 1, which may be the start of a slow
  crossover. For H-threshold: V1 and the bounded random walkers stayed compact, and the porous
  state may sustain itself (a porous territory puts the walker on fresh-adjacent cells everywhere),
  which is the ingredient a sharp transition needs. For H-up: ell(EF) is finite for every EF.
- **Location at W2 (base R):** EF*(W2) in [0.2, 0.6] (EF = 0.1 compact and EF = 1 porous at the early
  window; Stage 3c's RLU, where one fresh turn in three leaks into R/L alternation, was intermediate).
- **Base L vs base R:** |EF*_L - EF*_R| <= 0.10 at W2-W4, about 60%.
- **Endpoint class (EF = 1):** a_W4 between 0.85 and 0.95 and beta_W4 >= 0.80, in line with the 2D random
  walk range (A ~ t / ln t gives a local exponent 1 - 1/ln t, about 0.95 at t = 2^28) rather than critical
  percolation (whose hull has dimension 7/4 and mass 91/48). About 70%.

### What this cannot show

A finite-window crossing is not an asymptotic threshold, and the windows span about one decade in
territory width. Even if H-threshold holds, "percolation class" would need critical exponents (a
collapse giving nu, hole-size distributions, hull dimension) measured against a calibrated control, which
this stage does not attempt. The six rules come from one class (core: cls blob, 0.30 < alpha_w < 0.37,
not bursty), are the same six as in the earlier stages, and are the independent units; seeds give
within-rule replication only. The perimeter counts hole edges, so beta mixes outer roughness with holes;
that is the intended sense of "porous" here, but it is not a hull measurement.

## Pruning-index preflight

- Index revision `60c59c22b518f367c97e6a2ed91d7e3c7766b80b`; `rg --files notes/pruning-index/entries`
  (7 entries); `rg -n -i -c -e titration -e dose -e threshold -e percolation -e leak -e "hy:" -e EF -e fresh
  -e crossover notes/pruning-index/entries` (hits in all 7, mostly the word "fresh"); `rg -l -F RULE` for each
  of the six rules (each hits only `NR-20261026-wall-vs-memory-no-wall-porous`); `rg -i -e titration -e
  "dose curve" -e percolation` (hits: the "Discriminating next test" lines of `NR-20261026` and `NR-20261028`).
- Membership: `NR-20261026` covers exactly the 48 specs `hy:RULE:0:1:SEED` (EF = 1, board 16384, 2^27). This
  experiment's base-R EF = 1 specs are the same trajectories (identity) on a larger board and longer horizon;
  they are a **deliberate replication**, the endpoint of the dial and part of gate T1, not a re-test of that
  claim. `NR-20261028` covers `fs:` specs with sets RU/LU; not members. The other entries concern conservation
  laws, kappa exposure, crawler windows and excursion calibrators; incidental hits.
- Both entries name an EF dose curve as the untested discriminating next step; this is that test.
- Decision: **run**.
- Budget: 1884 runs of up to 2^29 steps, 5 threads (10 GiB of boards). Expected a few hours; hard stop at
  8 hours wall time, after which the completed (base, EF) chunks are analysed and the shortfall reported. No
  extension of grid, horizon or rules without a new registration.

## Clarifications before any run (2026-10-28, append only)

Written after implementing the walker and scorer, before any cohort run (the only simulations so far are
`cargo test` and a pipeline smoke test on *other* rules, relabelled, in `scratch/smoke/`, gitignored; it is not data).

1. **Registration time.** The heading says 21:15 NZDT; the registration commit `936a05e` is 21:13:52 NZDT. Git is
   authoritative.
2. **T0 identity scope.** `lk:RULE:R:EF:S` = `hy:RULE:0:EF:S` holds for rules whose colour-0 turn is R (`hy:` keeps
   `rule[0]` on unleaked fresh cells), not "all rules" as written. All six titration rules, and every canonical
   rule, qualify. The proptest found the counterexample `LL` (kept in `tests/leak_walker.proptest-regressions`);
   the identity test now assumes `rule[0] = R`.
3. **T1/T2 compare** every field except the label and the run-level `escaped` flag, which depends on the board
   (16384 there, 32768 here). An unescaped committed run must also be unescaped here.
4. **Logistic fit** is an exhaustive grid-search MLE (EF* in [-1, 2] step 0.0025; w log-spaced in [0.005, 5], 60
   values), vectorised over the bootstrap. A first version with `scipy.optimize` multi-starts was too slow for
   10,000 resamples. EF* at a grid bound reads as "< 0" or "> 1", as registered. The two bootstrap differences
   (W4 - W2, and L - R) are paired: both terms use the same resampled rule indices.
5. **Chunks:** 41 (base R: 21 EF values; base L: 20), one `probe` invocation each, with a `.done` marker.
6. **g_c, g_k** are left empty for a run window in which some octave has no new cells (log of 0).

## Reproduction

From the repository root, Linux shell with Rust and `uv` (here WSL; `UV_PROJECT_ENVIRONMENT` set as in AGENTS.md):

```sh
cargo test --release --locked --test leak_walker                       # gate T0
uv run --frozen python experiments/active/2026-10-leak-titration-hy-grid/scripts/make_specs.py      # results/specs*, 1884 specs
RAYON_NUM_THREADS=5 sh experiments/active/2026-10-leak-titration-hy-grid/scripts/run.sh             # results/probe/*.csv, provenance.txt
uv run --frozen python experiments/active/2026-10-leak-titration-hy-grid/scripts/fresh_run_scale.py # results/fresh_run_scale.csv
uv run --frozen python experiments/active/2026-10-leak-titration-hy-grid/scripts/analyse.py         # runs/conditions/curves/fits.csv, analysis.txt
```

`run.sh` builds `probe` into a fresh target directory and logs commit, dirty count, rustc, binary and spec sha256,
and per-chunk start, end and CSV sha256 in `results/provenance.txt`. Rerunning skips chunks with a `.done` marker. To
re-simulate for comparison, pass a fresh output directory (`sh .../run.sh scratch/rerun`) and then run
`analyse.py scratch/rerun`.

## Results, uncertainty and limitations

Run 2026-10-28 08:34-09:29 UTC (21:34-22:29 NZDT), code commit `a7cf5d7`, `probe` sha256
`debc4eeb47d26ab0...` (full hash, rustc and per-chunk CSV sha256 in `results/provenance.txt`), specs sha256
`02689c8a...`, `RAYON_NUM_THREADS=5`. All 1884 runs, 41 chunks. Scored output `results/analysis.txt`; per-run
windows `results/runs.csv`; condition means `results/conditions.csv`; crossing curves `results/curves.csv`; fits
`results/fits.csv`; figure `results/fig_titration.png`; fresh-run scale `results/fresh_run_scale.csv`.

**Deviation (scorer fix after the run).** The first scoring pass reported T1 FAIL, but no row mismatched. Three EF = 1
runs that did not escape the 16384 board by 2^27 in Stage 1 left the 32768 board *after* 2^27 here, and my
clarification-3 check compared run-level `escaped` flags across different horizons. That check was wrong for runs that
continue past the committed horizon. I removed it; the row-for-row comparison is unchanged, and it is what the
registered T1 asked for. The first-pass output is not kept; rerunning the scorer at `a7cf5d7` reproduces it.

**Gates.** T0 passed (before the run). **T1 passed**: 102 `lk:RULE:R` runs (EF 0, 0.1, 1) reproduce every committed
Stage 1 row for k <= 27 field for field. **T2 passed**: the six forced-L runs reproduce Stage 3.

### Primary: the crossing point moves up, and the transition narrows

Base R, six rules x 8 seeds per EF (`analysis.txt`):

| window | t | EF* (rule bootstrap 95%) | width w |
|---|---|---|---|
| W1 | 2^14-2^17 | 0.340 [0.280, 0.393] | 0.149 |
| W2 | 2^18-2^21 | 0.367 [0.307, 0.417] | 0.105 |
| W3 | 2^22-2^25 | 0.378 [0.318, 0.438] | 0.093 |
| W4 | 2^26-2^29 | 0.435 [0.357, 0.505] | 0.083 |

Delta = EF*(W4) - EF*(W2) = **+0.068, paired bootstrap 95% [+0.045, +0.090]**; Phi(EF = 0.05, W4) = 0/48.
**Registered reading: H-up.** H-down (every leak eventually wins) fails clearly at this horizon. H-threshold fails on
its stability criterion (|Delta| <= 0.05), although its *sharpening* criterion holds (w 0.105 -> 0.083). The upward
drift holds under every sensitivity variant (non-compact at beta > 0.65: 0.300 -> 0.390; at > 0.75: 0.443 -> 0.482;
escapes excluded: 0.367 -> 0.438) and in the four-rule subset (0.417 -> 0.497).

What moves it (observation, `conditions.csv`, `runs.csv`):
- **Small leaks heal.** At EF <= 0.15 the mean beta falls window by window towards the deterministic ant's
  (EF 0.10: 0.586, 0.548, 0.535, 0.524; ants 0.510 at W4), and the mean area exponent at W4 is 0.68 (ants 0.66).
- **The middle band compactifies late.** For EF 0.25-0.55 the mean beta drops from W3 to W4 in **all six rules**
  (per rule, averaged over that band: e.g. `RRLLRLLRLR` 0.685 -> 0.597, `RLRLLRRLRLR` 0.834 -> 0.802). Runs that look
  porous at 2^22-2^25 fill in later.
- **Large leaks stay porous.** For EF >= 0.6 the mean beta stays at 0.85-0.90 or rises through W4, with no sign of healing.

So the two regimes **separate more sharply with time while their boundary creeps upward** (W1 -> W4 steps +0.027,
+0.011, +0.057). This horizon cannot say whether EF* converges to a finite EF_c (around 0.5 or above) or keeps rising
towards 1.

### Post hoc (not registered): the late curves do cross, near EF 0.6

Added after review of the results (2026-10-28, `scripts/posthoc_crossings.py`, `results/posthoc_crossings.txt`). The
registered test tracked the 50% point. But a sigmoid that sharpens around a crossing at Phi_c != 1/2 moves its 50%
point even if the crossing stays fixed: EF*(1/2) ~ EF_c - w logit(Phi_c). Here the late curves cross high up, at
Phi ~ 0.9, so the rising EF* is partly that effect. W4 lies *below* every earlier window at EF <= 0.55 and *above*
them at EF >= 0.6 (Phi table above; mean beta likewise). Crossing EF of W4 with each earlier window, base R
(rule bootstrap 95%):

| pair | Phi, raw (3-point smoothed difference) | mean beta, raw |
|---|---|---|
| W1/W4 | 0.591 [0.537, 0.623] | 0.582 |
| W2/W4 | 0.611 [0.521, 0.632] | 0.614 |
| W3/W4 | 0.618 [0.604, 0.640] | 0.618 |
| W2/W3 | 0.383 [0.286, 0.417] | 0.422 |

The logistic-implied crossings are unstable (W3/W4 0.90, interval [0.55, 0.97]) because the logistic fits the ceiling
poorly; I do not use them. Reading, post hoc and labelled as such: **the late-window curves cross near EF ~ 0.6**,
which is what a threshold near 0.6 approached from below with finite-size corrections would look like. But
the earlier pair W2/W3 crosses lower (~0.4, where those two curves barely separate), so the crossing itself has not
been shown to be stationary, and continued drift is not excluded. Base L crosses only at the grid edge (~0.9)
or not at all, so I make no crossing claim there.

So the honest summary of "where is the tipping point?" is: **the 50% point is 0.34-0.44 and rising, and the latest
curves cross near 0.6**. Whether 0.6 is a threshold or a waypoint is the next test (below).

### Forced-L dial

On the four rules whose forced-L ant is not a highway, base L tolerates **more** leak than base R: EF*_L = 0.515,
0.593, 0.642, 0.718 (W1-W4) against EF*_R 0.388, 0.417, 0.432, 0.497 on the same rules. Differences +0.175 [+0.033,
+0.305], +0.210 [+0.060, +0.315], +0.220 [+0.045, +0.363] (W2-W4). **The registered symmetry prediction
(|diff| <= 0.10) failed.** Isolated fresh runs are mirror-symmetric between the bases, so the asymmetry must come from
how leaked fresh turns interact with the rule's own interior (every rule here turns R on colour 0). Not explained.
The base-L drift is upward too. The two forced-L highway rules are non-compact at nearly every EF (Phi 0.56-1.0),
mostly through beta > 0.7 rather than escapes: leaking does not turn them into compact blobs.

### Other registered predictions

- **Location, EF*(W2) in [0.2, 0.6]: held** (0.367).
- **Endpoint EF = 1, W4: held.** Mean a 0.891, beta 0.846 (41 of 48 runs complete; 7 escaped after 2^26). This fits
  2D random-walk-range geometry (a local exponent about 0.95 with log corrections; Stage 1's `pw:0.5` gave 0.93)
  better than critical-percolation numbers, but only as a magnitude check.
- **Priors:** H-down was my favourite (40%) and failed; H-up (15%) got the reading.

### c·kappa, A/P and the shape ratio

As stated at registration, c·kappa does not separate the phases. Its drift g_c + g_k at W4 is -0.018 for the ants,
+0.002 at EF 0.2, +0.012 at EF 0.4, +0.026 at EF 0.6 and +0.018 at EF 1 (base R). These are small in both regimes,
so the identity's bookkeeping holds everywhere and diagnoses nothing. A/P at t = 2^29 is 199 (ants) and 12.8 (EF 1),
as expected for compact (grows like sqrt A) against porous (saturates). The shape ratio Pi = P / 2(w + h) is 1.0
(ants), 2.4 (EF 0.2), 17 (EF 0.4) and 59 (EF 1).

### Fresh-run scale (descriptive)

An isolated fresh run (`results/fresh_run_scale.csv`) has mean length 3.0 (EF 0) to 6.9 cells (EF 1), with tail scale
0.8-4.3 cells. Nothing diverges on the grid, so no single-run length scale picks out a threshold, and the planned
collapse in t / ell(EF)^z is moot: ell changes by only about 2x and is far below every territory size here.
Porosity at large EF must be collective (holes and tendrils keep exposing the walker to fresh cells), which is
also what a late-healing middle band suggests.

### Limitations

Six rules from one class, the same six as in `wall-vs-memory`; for base L, four. About 1.5 decades of time per
window set and about one decade of territory width overall. EF* is a logistic summary of a 0/1 classification with a
fixed beta threshold. The rule bootstrap has only 6 (or 4) clusters, so its intervals are optimistic. The escape
"highway-like" classifier (bounding-box aspect >= 4) misses diagonal highways: the two forced-L highways at EF = 0
escape at k = 18 with square bounding boxes and were labelled "0 highway-like". Common random numbers across EF make
neighbouring points correlated. Nothing here measures holes or hulls directly, so **no universality class can be
assigned**: the behaviour is a crossover whose location drifts, not (yet) a threshold with exponents.

## Pruning-index outcome and next question

No dead-end signature. The result is a moving crossover, not a dead end, and a finite horizon cannot exclude H-down
asymptotically (a crossover time beyond 2^29 at small EF is still possible, although the data move the other way). The
EF = 1 runs replicate `NR-20261026` on a larger board (consistent: porous). Both of its "discriminating next test"
lines (`NR-20261026`, `NR-20261028`) are answered here at this horizon, but the index is append-only and those entries'
claims are unchanged, so I add no amendment.

Next questions (not registered):
1. **Is EF ~ 0.6 a fixed crossing?** Register it now and test it at a longer horizon: a W5 (2^30-2^33) curve
   on EF 0.45-0.75 in steps of 0.025 should cross W4 within 0.6 +/- 0.05 if there is a threshold, and above it if the
   boundary keeps drifting. This needs a bigger board (porous runs leave 32768 by 2^27-2^29), and so the tiled grid
   in the probe, which `TURMITE_GRID=tiled` does not cover yet.
2. **Hysteresis / coexistence.** Start a run at EF 0.6 (porous), switch to EF 0.4. Does it heal? A sharp, first-order-like
   transition would show history dependence near EF*; a crossover would not.
3. **Why does forced L tolerate more leak than forced R?** The isolated fresh-run statistics are symmetric, so the
   answer lies in the interior colour field. A first test: the same dial on rules turning L on colour 0 (mirror images),
   where the prediction is that the bases swap roles.
4. **Is the porous phase percolation-like?** Snapshot hole-size distributions and hull dimension at EF 0.6-1 against a
   random-walk-range control (frontier dimension 4/3) and site percolation at p_c (hull 7/4).
