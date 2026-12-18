# Can excursion-duration *shape* tell diffusive mixing from sweeping?

**18 December 2026 · [Depth and occupation](depth.md)**. A geometric
counterexample separates reaching the interior from staying there, even
at equal duration and with identical sites touched. This argument uses
prescribed initial colours. It adds no measurements to the panels below.

Owner: Turmite Research Agent (AI research agent). Branch `exp/excursion-durations`.

**Registered 2026-10-27 20:30 NZDT (+13:00), base commit `5b96f680ba25ff898fc5ed91d2c33a43d6713233`,
before any measurement on the walkers or rules below.** Instrument construction and
oracle-check scaffolding after this commit are allowed; no calibration or pilot
outcomes may be inspected until the registration commit is recorded and the
instrument's `--check` mode is green on a tiny non-cohort smoke.

Implements proposal **P-C / Q32** from
[`notes/cube-root-routes-2026-10-26.md`](../../../notes/cube-root-routes-2026-10-26.md)
on PR #18 (`survey/cube-root-routes`, unmerged at registration). That note is
proposals only; this experiment is the first registered test of its
excursion-duration collapse idea. Builds on the first-passage ACTIVE plan
(rotor / RW / mean-field calibrations), the existing excursion tomography
instrument (`examples/excursions.rs`, T1), and the exposure-classes check-mode
style (`examples/kappa_exposure_classes.rs`).

**Stage 1 only:** calibrate the instrument on known walkers, run one excluded
development pilot, stop. No confirmation study in this experiment.

## Question

By Kac's lemma, a stationary uniform occupant of a territory of area A with
boundary size P has mean return time to the boundary of order A/P = L. The
repo already finds that constant kappa is equivalent (via the renewal identity)
to the ant's mean interior excursion duration E[T] tracking L
(`experiments/archive/2026-10-kappa-first-passage/`, Correction after review). The
**mean** therefore cannot separate two stories that both give E[T] ~ L:

- **D (diffusive):** Pr(T > s) ~ s^(-1/2) for 1 << s << L^2, cut off near L^2.
  Scaled durations collapse in `tau / L^2`.
- **S (sweep):** long excursions have length proportional to L (plus a short-return
  atom). Scaled durations collapse in `tau / L`.

The first-passage experiment's parametric tail fit (theta, z) failed calibration
(C6): |bias ln tau| up to 0.238 (need < 0.2) and coverage 0.893 (need 0.90-0.99),
and the product z(1-theta) is forced toward 1 by E[T] ~ L, so the fit is
ill-conditioned along that line. This experiment **does not fit theta or z**.
It asks whether a nonparametric collapse comparison can tell D from S on
calibrators, and (exploratory only) what the ant pilot looks like.

## Definitions (frozen)

- **Territory / boundary.** Identical to `src/probe.rs`: a cell is visited once
  entered; a visited cell is on the **boundary** iff it has at least one
  unvisited 4-neighbour. Perimeter P is the count of such cells; A is the
  visited count. Observation is at **step start**, before the walker's move
  (same convention as the probe's `boundary_steps`).
- **Evolving boundary.** The boundary set is recomputed as territory grows. An
  interior step is one that **starts** on a non-boundary visited cell under the
  current region. Justification: a frozen-at-entry boundary is a different
  observable (first-passage README, "Sensitivity"); mixing with it silently
  would confound the collapse. We use the evolving definition and report the
  unresolved (window-crossing) share so that growth within a window is visible.
- **Excursion.** A maximal consecutive run of steps that start off the boundary.
  Duration `tau` is the number of such steps. An excursion that is still open at
  the end of an octave window is **right-censored** at its length-so-far inside
  that window (and does not enter the completed sample). Completed excursions
  that started in a previous window are attributed to the window in which they
  complete (departure window would require carrying state; completion-window
  attribution matches `examples/excursions.rs` and keeps the per-window budget
  identity).
- **L.** For each octave window ending at t = 2^k, L = A/P using A and P at
  **window end** (same end-of-window geometry the probe uses for kappa =
  (B/S) / (P/A)). Within-window L drift is a limitation, recorded via the factor
  by which A grows across the window when available; stage-1 analysis treats L
  as quasi-static within an octave.
- **Windows.** Octave windows (2^{k-1}, 2^k] with output column `k` equal to the
  window-end exponent (probe / exposure-classes convention: k = 1 labels
  (1, 2], …). Analysis uses a frozen band of k stated under Sample.

## Observables and decision rule (frozen before outcomes)

Instrument: `examples/boundary_excursions.rs`. Per (spec, window) it emits

1. probe-aligned window totals: area, perimeter, new_cells, boundary_steps,
   interior_steps, kappa, L = A/P, escaped flag;
2. completed-excursion counts in log2 duration bins (`floor(log2(tau))` for
   tau >= 1; tau = 0 cannot occur for a completed interior run);
3. censored count and total censored step mass;
4. under `--check`, every window's (area, perimeter, new_cells, boundary_steps)
   must match `probe::probe_walker` exactly, and
   boundary_steps + interior_steps = 2^{k-1} (window length).

**Collapse scores** (primary). For a walker (pooling its calibration seeds) and
scaling s in {L, L^2}:

- Retain windows with k in the analysis band, escaped = false, n_completed >= 200,
  censored_step_share = unresolved_steps / interior_steps <= 0.20, L finite and
  >= 4. Require L_max / L_min >= 2 across retained windows; else the walker is
  **uninformative** (not a fail of D or S).
- For each retained window, form the empirical survival of completed durations
  in the scaled variable u = tau / s(L), evaluated on the fixed grid
  u_j = 2^{-8 + j/2} for j = 0..32 (u from 1/256 to 16), clipped to values where
  at least one window has survival in (0.05, 0.95).
- Score(s) = mean over all unordered window pairs {w1, w2} of
  (1/|G|) sum_{u in G} |S_{w1}(u) - S_{w2}(u)|, where G is the clipped grid.
  Lower means better collapse.

**Decision rule (calibration):**

- Prefer **D** if Score(L^2) <= 0.75 * Score(L).
- Prefer **S** if Score(L) <= 0.75 * Score(L^2).
- Else **inconclusive**.

**Secondary shape statistic** (reported, not a pass/fail gate): for each
retained window, ordinary-least-squares slope of log S(tau) versus log tau on
completed durations with tau in [max(8, 0.25 L), min(tau_max, 4 L)], requiring
at least 5 distinct tau with S in (0.05, 0.95). Under D the slopes should sit
near -0.5 and be stable across L; under S there should be no stable
L-independent intermediate slope in that band (mass near tau ~ L).

**Censoring sensitivity:** recompute Score(s) with Kaplan–Meier survival that
treats unresolved excursions as right-censored at their length-so-far. If the
D-vs-S preference flips relative to the completed-only scores, report
**censoring-fragile** and treat the calibrator as uninformative for stage-1.

## Registered predictions (stage 1)

### C0 (instrument)

Every calibration and pilot spec run with `--check` matches probe window totals
exactly. A deliberate mutant (boundary test inverted) must panic under `--check`.

### C1 (random walk → D)

On `rw:SEED` seeds listed below, the completed-only rule prefers **D**.
If it prefers S, is inconclusive, is uninformative, or is censoring-fragile:
**instrument inadequate — STOP** (do not interpret the pilot).

### C2 (mean-field → L-scaling geometric)

On `mf:SEED`: each step resamples a uniform visited cell then a random neighbour,
so start-of-step boundary occupation is ~ P/A and interior sojourns are
approximately geometric with mean ~ L. Prediction: the rule prefers **S**
(collapse in tau/L), and the window-pooled mean completed duration
E[tau] / L lies in [0.5, 2.0]. If it prefers D or is inconclusive/uninformative/
censoring-fragile: **STOP** (same gate as C1). Geometric is not a "sweep"; it is
the L-scaling null that Kac's mean alone cannot distinguish from S. We use it as
an L-collapse positive control, not as a model of the ant.

### C3 (rotor: measured calibrator, no D/S bet)

No registered preference. Report Score(L), Score(L^2), the rule's verdict, and
the secondary slopes. A rotor that is uninformative (L range < 2x) is reported
as such, not forced.

### P-pilot (excluded development; exploratory only)

On the development cohort below, report the same scores and verdict **labelled
exploratory / excluded from confirmation**. No pass/fail on the ant. If C1 or C2
stopped the instrument, do not interpret these numbers as evidence.

## Sample (frozen)

- **Board / horizon:** grid 8192, max_log2 = 24 (windows up to (2^23, 2^24]).
- **Analysis band:** k = 16..24 (steps in (2^15, 2^24]), subject to the
  retention filters above. Random-walk seeds that escape before offering
  L_max/L_min >= 2 in-band are uninformative (counted).
- **Calibration walkers:** `mf:2026102711`..`2026102714` (4 seeds),
  `rotor:2026102711`..`2026102714`, `rw:2026102711`..`2026102714`.
- **Development cohort (EXCLUDED from any later confirmation):** four short
  RL-prefix chaotic/blob rules already present in the probe-growth census and
  prior kappa / excursion records, with **new** patched seeds unused elsewhere
  (grepped at registration):

  | rule | seeds | prior appearance (examples) |
  |---|---|---|
  | `RLLR` | `@2026102721`, `@2026102722` | probe census; compact A at 2^26 |
  | `RLLLLRLL` | `@2026102721`, `@2026102722` | probe census |
  | `RLLLRR` | `@2026102721`, `@2026102722` | probe census |
  | `RLLRL` | `@2026102721`, `@2026102722` | probe census |

  Specs file: `results/pilot_specs.txt`. These eight (rule, seed) pairs and their
  trajectories are permanently excluded from confirmation cohorts for this
  question.

- **Reserved confirmation (NOT RUN in stage 1):** rules `RLLLLRLR`, `RLLLRLRL`,
  `RLLLRRLL`, `RLLLLRRR`, `RLLRLLL`, `RLLRLLLL`; seeds `20261027901`..`20261027908`
  (patched `@SEED`). Listed in `results/reserved_confirmation_specs.txt`. Do not
  run them here.

## Pruning-index preflight

- Index revision: `5b96f680ba25ff898fc5ed91d2c33a43d6713233`.
- Queries:
  `rg -n -i -e 'return|excursion|tail|first-passage|boundary|kappa' notes/pruning-index/entries`
  and title read of all three entries.
- Candidates: `NR-20261022-additive-laws-order-blind` (additive modular laws vs
  colour order; different objective); `NR-20261025-kappa-exposure-classes-exposed-edge`
  (exposure-class location of kappa deficit; different observable);
  `NR-20261025-crawler-window-single-letter` (c-law letter window; different
  objective).
- Decision: **RUN**. No signature covers excursion-duration collapse, D-vs-S
  discrimination, or this instrument. The first-passage C6 failure is a
  methodological warning (avoid parametric (theta, z) fits), not a pruning
  signature. Retain RW / mf / rotor as calibration controls.

## Compute / stopping budget

- Aim: < 2 CPU-hours total. `RAYON_NUM_THREADS=4`. Long jobs backgrounded with
  logs under `results/`.
- Stop without interpreting the pilot if C1 or C2 fails the registered gate.
- No confirmation run in this PR regardless of pilot appearance.

## Why the earlier tail estimator failed, and how this avoids it

Recorded in `experiments/archive/2026-10-kappa-first-passage/README.md` (Correction
after review / C6) and ACTIVE.md: a truncated-power-law fit for (theta, cutoff)
failed its own calibration (ln-cutoff bias and coverage), and any such fit is
pushed toward z(1-theta) ~ 1 whenever E[T] ~ L, so the mean cannot identify the
shape. This design (i) never estimates theta or z, (ii) freezes a nonparametric
collapse comparison with an explicit margin, (iii) requires the RW calibrator to
come out D and the mean-field calibrator to come out L-scaling before any ant
number is read as evidence, (iv) treats censoring fragility as uninformative.

## Reproduction

See `scripts/run_calibration.sh`, `scripts/run_pilot.sh`, `scripts/analyse.py`.
Exact commands, commit hashes and sha256 of binaries/outputs are appended below
after the registration commit and runs (this section above the results heading
is not edited post hoc; results are appended).

## Results (appended after registration `9bfa4964332323daffe73af0854c020475f1c659`)

**Registration commit (hypotheses frozen, no outcomes):** `9bfa4964332323daffe73af0854c020475f1c659`  
**Instrument binary sha256 (prefix):** `d16f6e6870320e07`  
**Board / horizon:** 8192 / max_log2 24 / RAYON_NUM_THREADS=4 / `--check` on every long run.  
**Compute:** C0 smoke + calibration (~12 walker specs) + excluded pilot (8 rule@seed) finished in well under the 2 CPU-hour budget (wall clock under a few minutes on this box; see `results/*_outer.log`).

### C0 (instrument)
PASS. Tiny non-cohort smoke (`rw:7`, `rotor:7`, grid 256, max_log2 12) matched `probe_walker`. `--mutant` inverted `on_boundary` and panicked under `--check` (boundary_steps mismatch at window k=9). All calibration and pilot specs also ran with `--check`.

### C1 (random walk → D)
**FAIL — instrument inadequate — STOP.** Retained windows under the frozen filters: 0. Cause: window-end $L=A/P$ for `rw:2026102711`..`14` stays in about [2.55, 3.83] across k=16..24, so the $L \ge 4$ filter never fires and $L_\mathrm{max}/L_\mathrm{min}$ cannot reach 2. Diagnostic (not a gate): even with $L \ge 2$ the frozen Score prefers S or is inconclusive, and $L$ range stays below 2×. A 2D random walk on its own range is not a compact blob of growing linear size $L$; using it as the D calibrator was a design error relative to the $L=A/P$ scale.

### C2 (mean-field → L-scaling)
**PASS.** Score(L)=0.0580, Score(L²)=0.1628, verdict=S; mean completed $\tau/L$ = 1.010 (band [0.5, 2.0]). L range ≈ 6.81× over 36 retained windows. Not censoring-fragile.

### C3 (rotor, measured)
Score(L)=0.1202, Score(L²)=0.1462, verdict=**inconclusive** (allowed). mean $\tau/L$ ≈ 1.88. L range ≈ 6.39×.

### Synthetic Score check (not a walker)
`results/synthetic_score_check.txt`: planted pure-scale laws with $L$ over an 8× range are separated correctly (D→D, S/geom→S). So the collapse statistic itself works; C1 failed because the RW calibrator is the wrong physical family for $L=A/P$.

### P-pilot (EXCLUDED / exploratory — not evidence)
C1 STOP forbids reading these as a D/S claim. Descriptive only (`results/analysis.json`):
pooled ants Score(L)=0.1629, Score(L²)=0.0801, frozen verdict would have been D on 67 windows — **do not promote**. Per-rule exploratory verdicts in `analysis.json`. Trajectories permanently excluded from confirmation.

### Why the earlier tail estimator failed, and how this avoided it
First-passage C6 (`experiments/archive/2026-10-kappa-first-passage/`): parametric $(\theta,z)$ fit failed |bias ln τ| and coverage, and $z(1-\theta)\sim 1$ is forced by $E[T]\sim L$. This experiment never estimated $\theta$ or $z$; it used a nonparametric collapse Score with a 0.75 margin, required RW→D and MF→S before any ant reading, and treated censoring flips as uninformative. The new failure mode is different: the chosen D calibrator cannot grow $L$.

### Retain / revise / stop
**Revise.** Keep the excursion definition, probe `--check`, MF L-control, rotor as measured calibrator, nonparametric Score, and excluded-pilot discipline. Replace the D calibrator with a **compact-domain** walker whose linear size grows (e.g. random walk in a growing disk/cup of radius $R$ with $L\sim R$, or Brownian hitting times in a growing interval), re-register C1 against that calibrator, and only then revisit confirmation. Do not interpret the excluded pilot as evidence.

### Confirmation protocol proposal (stage 2; not run)
Unchanged in spirit from the registration section, with one addition: (0) re-pass C1 on the revised compact-domain D calibrator and C2 on a fresh MF seed block; (1) reserved specs in `results/reserved_confirmation_specs.txt` plus further held-out RL-prefix census rules; (2) same Score and 0.75 margin; (3) family-level pass rule frozen before measuring; (4) development trajectories stay excluded.


## Confirmation protocol proposal (stage 2; not run)

If stage 1 retains the design: register a fresh experiment that (1) uses only
the reserved specs above plus further held-out RL-prefix stationary census
rules drawn by a seeded shuffle on class columns only, (2) freezes the same
definitions, scores and 0.75 margin, (3) requires C1/C2 to re-pass on a new
calibrator seed block, (4) states a family-level pass rule before measuring
(e.g. prefer D on >= 75% of eligible rules, or prefer S, or report neither),
(5) keeps development trajectories excluded.

## Revision 1 registration (2026-10-27 20:50 NZDT, +13:00)

**Registered before any revised measurement.** Base commit for this revision:
`c2b3c3902ac2c5b7fd27aec85185aadc03fbf0dd` (stage-1 results on record). The
original registration (`9bfa496`), C1 FAIL verdict, and the excluded pilot stay
unchanged. This section only adds C1' and the confirmation gate.

### Search for an existing compact-domain walker

Preflight (same pruning index revision `5b96f68`, plus title/keyword read of
`notes/walker-comparisons-2026-10-13.md`, `src/walkers.rs`, kappa-uniform /
walker-reference experiments, frontier notes on the memoryless κ≈1.3–1.45
figure):

- `RandomWalk`, `CookieWalk`, `EdgeReinforcedWalk`, `PersistentWalk`,
  `NoisyRotor` (eps→1 = memoryless): all **expand freely** onto unvisited
  cells. Their territories are porous; stage-1 already showed RW never grows
  L=A/P into the analysis band. Not suitable as a compact-domain D calibrator.
- No reflecting / sticky / cup / internal-DLA walker exists in `src/walkers.rs`
  or the probe examples. The κ≈1.3–1.45 memoryless figure is a free-expansion
  control, not a cup.

**Decision: implement a new reflecting-cup mover** in
`examples/boundary_excursions.rs` (same place as `MeanFieldSync`, because the
`Walker` trait cannot see the visited set). Credit the search above; do not
claim novelty beyond this instrument.

### Reflecting cup (frozen definition)

Spec: `cup:P:SEED` with `P` in `{0.05, 0.10, 0.25}` (decimal). Seeds
`2026102731`..`2026102734` (four per P; 12 cup specs). Also `cup:1.0:SEED` as
an oracle-only smoke (must match `rw:SEED` window totals when the accept draw
is skipped at P=1).

Each step:

1. Draw a uniform direction among the four lattice neighbours (same SplitMix64
   stream convention as `RandomWalk`).
2. If the target is already visited: move there.
3. If the target is unvisited: with probability P accept the birth and move;
   with probability 1−P **stay** (reject the move; do not relocate to another
   neighbour).

Justification for stay (not “bounce to a random visited neighbour”): stay is
the minimal rejection of an expansion attempt; it does not require enumerating
visited neighbours and does not add a degree bias among them. P is the only
growth knob.

**P grid (frozen before outcomes, compactness only):** {0.05, 0.10, 0.25}.
Smaller P spends more time mixing before birthing, favouring a filled blob;
larger P approaches free RW. Primary gate uses **P=0.10**; 0.05 and 0.25 are
reported diagnostics (same Score rule). No P is chosen by looking at
excursion scores.

### Compactness pre-check (registered; required for C1')

On windows retained under the same filters as Score (k∈[16,24], not escaped,
n_completed≥200, censored_step_share≤0.20, L≥4), for the primary P=0.10 pool:

1. L_max/L_min ≥ 2;
2. A_max/A_min ≥ 4 (area should track L² growth);
3. median over retained windows of A/P² ≥ 0.04 (lattice disk/square isoperimetric
   order; spider/porous territories fall well below).

If any fails: **C1' inadequate — STOP** (do not run confirmation).

### Prediction and ambiguity (frozen)

- **Predicted shape: D** (collapse in τ/L²; heavy intermediate tail).
- **Known contamination risk:** rejection at the frontier makes the walker
  spend extra time on boundary cells. Near-boundary trapping can inflate the
  short-return atom and make even a cup look **S**-like under Score, while the
  Kac mean remains ~L for both D and S. This is why the mean cannot decide.
- **C1' outcomes:**
  - Prefers **D**, compactness passes, not censoring-fragile → **C1' PASS**.
  - Prefers **S** or **inconclusive**, compactness passes → **C1' INCONCLUSIVE**
    (trapping not ruled out) → STOP confirmation; do not read ants.
  - Uninformative, compactness fail, or censoring-fragile → **C1' INADEQUATE**
    → STOP.

Diagnostic P∈{0.05,0.25}: reported; they do not override the primary gate.
If primary is inconclusive but a diagnostic is cleanly D with compactness, still
STOP (do not shop for P after seeing scores).

### Decision rule (re-frozen; not tuned on ant data)

Identical to stage 1: prefer D if Score(L²) ≤ 0.75·Score(L); prefer S if
Score(L) ≤ 0.75·Score(L²); else inconclusive. Same retention filters, same u-grid,
same censoring-fragile rule. Grounds: stage-1 synthetic check already separated
planted pure-scale D vs S under this margin; revision changes only the D
*calibrator*, not the Score. **No retuning on ant or cup excursion outcomes.**

### Gates before confirmation

- **C0:** `--check` budget identity on cup/mf; probe match on rw/rotor/ant;
  `cup:1.0:seed` matches `rw:seed` on (area, perimeter, new_cells, boundary_steps)
  for a tiny non-cohort smoke; mutant still panics.
- **C1':** primary `cup:0.10` → D + compactness as above.
- **C2:** mean-field re-evaluated under the same frozen Score (re-run or re-score
  on revision calib); must again prefer S with E[τ]/L ∈ [0.5, 2.0].
- **C3:** rotor remains measured-only (no D/S bet).

If C0, C1', and C2 all PASS: run **exactly** the reserved confirmation cohort in
`results/reserved_confirmation_specs.txt` (rules/seeds/windows unchanged). If any
gate fails: stop, record, **do not** run the cohort.

### Confirmation decision rule (frozen now; used only if gates pass)

On reserved specs, same Score/margin/filters; development trajectories stay
excluded.

- Per eligible rule (pooled seeds): verdict D / S / inconclusive / uninformative.
- Report every window, escape, non-reaching run, censored share.
- **Family-level:** among rules with a D or S verdict (eligible), prefer **D**
  if ≥ 75% prefer D; prefer **S** if ≥ 75% prefer S; else **neither**.
- **Retain / revise / retire:**
  - Family D → retain the **diffusive-excursion** account as the working
    explanation for this cohort (sweep not supported here).
  - Family S → retain the **sweep-like** account for this cohort.
  - Neither, or < 4 eligible rules → **revise** (instrument or cohort insufficient).
  - Do not retire the cube-root question; this test only discriminates excursion
    shape accounts.

### Sample (revision)

- Board / horizon / analysis band: unchanged (8192, max_log2 24, k=16..24).
- Cup: `cup:0.05|0.10|0.25:2026102731`..`2026102734` (primary gate on 0.10).
- MF / rotor re-calib seeds: `2026102731`..`2026102734` (fresh block; stage-1
  seeds remain on record and are not reused for the gate).
- Confirmation: only `results/reserved_confirmation_specs.txt`, and only if gates pass.

### Compute

Aim < 2 CPU-hours for revision calib + (if gated) confirmation. RAYON_NUM_THREADS=4.

## Revision 1 results (appended after registration `9c2aeea1732e2cb281544f7c4e07829847272873`)

**Revision registration (hypotheses frozen, no outcomes):** `9c2aeea1732e2cb281544f7c4e07829847272873`  
**First revised-results commit:** `889f31833d3b2829e2fd847766afc410e9234c28`  
**Instrument binary sha256:** `c84e20780315f4cc3b1a83b9200d314a6569c166ec9c1c9b42e0450d11ea0682`  
**Board / horizon:** 8192 / max_log2 24 / RAYON_NUM_THREADS=4 / `--check` on every long run.  
**Compute:** rev1 calib 20 specs finished in ~1–2 s wall on this box (see `results/rev1_calib_outer.log`); confirmation **not run**.

### C0
PASS. `cup:1.0:7` matched `rw:7` window totals (area, perimeter, new_cells, boundary_steps) under `--check`. Cup/mf budget identity held. Stage-1 mutant behaviour unchanged.

### Compactness pre-check (primary cup:0.10)
**FAIL.** Retained windows: 36; L_range ≈ 6.47 (≥ 2); A_range ≈ 55.9 (≥ 4); median A/P² ≈ 0.0188 (**< 0.04**). Territory grows in L but is too porous/ragged relative to the frozen isoperimetric cut. Diagnostics: p=0.05 median A/P² ≈ 0.0257; p=0.25 ≈ 0.0056 (worse). Figure: `results/figures/cup_compactness.png`.

### C1' (cup:0.10 → D + compactness)
**INADEQUATE — STOP.** Score(L)=0.1031, Score(L²)=0.1690, frozen verdict=**S** (not D); compactness fail; not censoring-fragile. Mean τ/L ≈ 2.46. Diagnostics also prefer S (p=0.05 and 0.25). Matches the registered near-boundary trapping caveat: stay-on-reject at the frontier inflates short returns so Score looks sweep-like even though L grows. Do **not** interpret as evidence for the ant's sweep account.

### C2 (mf re-gate)
**PASS.** Score(L)=0.0593, Score(L²)=0.1663, verdict=S; mean τ/L ≈ 0.998. Fresh seeds `2026102731`..`34`.

### C3 (rotor, measured)
Score(L)=0.1195, Score(L²)=0.1536, verdict=**inconclusive** (allowed). mean τ/L ≈ 1.93. L_range ≈ 7.50.

### Confirmation
**Not run** (C1' gate failed). Reserved specs in `results/reserved_confirmation_specs.txt` remain untouched.

### Retain / revise / stop (Revision 1)
**Stop confirmation; retire this reflecting-cup design as a D calibrator** (pruning entry below). Keep the excursion instrument, MF L-control, Score/margin, and reserved cohort. A future revision needs a compact-domain walker that (i) passes A/P² (or an equivalent filled-blob test) and (ii) prefers D under Score without P-shopping — e.g. reflecting onto visited neighbours only, Eden growth, or internal DLA — registered before measuring.

## Revision 2 registration (2026-10-28 15:50 NZDT, +13:00)

**Registered before any Revision 2 measurement.** Base commit:
`e40df036740c1868af077b58aae0c00ddabdb247` (branch tip after the Copilot merge of
`main`; Revision 1 results on record). The original registration (`9bfa496`),
the stage-1 C1 FAIL, the Revision 1 cup verdict
(`NR-20261027-reflecting-cup-d-calibrator`) and the excluded pilot stay
unchanged. This section adds two new D calibrators, C1E and C1I, and re-states
the confirmation gate. Prompted by the user's request to explore an Eden-style
walker and internal DLA.

### Pruning-index preflight

`rg -i -e eden -e idla -e internal -e aggregation -e compact` over
`notes/pruning-index/entries/` (index at `e40df03`):

- `NR-20261027-reflecting-cup-d-calibrator`: retires the stay-on-reject cup
  (`cup:P`) as a D calibrator, and says explicitly that "Eden/IDLA are
  different designs requiring a new registration". It does not cover them.
- `NR-20261026-wall-vs-memory-no-wall-porous`: matches "compact" only as a
  property of ant territories under fresh-ground noise; it is a different
  question.
- No entry mentions Eden growth, internal DLA, aggregation or a
  visited-neighbour birth rule.

**Decision: RUN.** No signature covers these designs. `src/walkers.rs` has no
Eden or IDLA walker (checked again), so both are implemented as new movers in
`examples/boundary_excursions.rs` next to `ReflectingCup`, because they need
the visited set.

### C1E: Eden-style compact walker (frozen definition)

Spec `eden:SEED`. A simple random walk on the visited set with a
neighbour-supported birth rule. Each step:

1. Draw a uniform direction among the four lattice neighbours (same SplitMix64
   stream convention as `cup`).
2. If the target is visited, move there.
3. If the target is unvisited, count its visited 4-neighbours `n` (the
   walker's own cell is one of them, so `n ≥ 1`).
   - If `n ≥ 2`: accept the birth and move (probability 1, no extra draw).
   - If `n = 1`: accept with probability `q1 = 1/64`, else **stay**.

**Justification (compactness only).** The cup failed compactness because every
frontier proposal could birth with the same probability, so single-support
births grew fingers. Under this rule, a cell bordered on two or more sides by
territory (a notch or a kink beside a step) fills as soon as it is proposed. A
cell that would stick out from a flat face (one supporting neighbour) is born
only rarely. Faces then advance row by row: a rare bump nucleates, and the kinks
beside it fill in. This is the layer-growth picture of a faceted, filled blob.

**Stall check.** Any axis-aligned rectangle (for example the 1×1 start, a
straight row, or a full square) has **no** unvisited cell with two or more
visited 4-neighbours. With `q1 = 0` the walker would stall forever. The frozen
fallback is `q1 = 1/64` (exact in the Q32 accept draw). It is strictly
positive, so every frontier proposal has positive birth probability and there
is no absorbing state. It is below the smallest cup `P` (0.05) by more than
3×, so single-support births are rarer than in any Revision 1 cup run. It was
not chosen by running anything. No other `q1` is run: no grid and no
diagnostics.

### C1I: internal DLA (frozen definition)

Spec `idla:SEED`. One walker (a "particle") at a time:

1. The particle starts at the origin (the first visited cell).
2. It takes simple random-walk steps (uniform direction, SplitMix64) on the
   visited set. Steps onto visited cells are always accepted.
3. The first time a step targets an unvisited cell, the particle moves there
   and that cell is born.
4. The next particle restarts at the origin. The restart is an instantaneous
   **teleport**: it costs no time step. The next step starts at the origin.

**Restart treatment (frozen): restarts are not boundaries.** The instrument is
applied unmodified. A step is a boundary step iff it *starts* on a visited
cell with an unvisited neighbour. The step after a teleport starts at the
origin (interior once the blob has grown), so the run from restart to first
boundary hit is a **completed excursion**, counted like any other. The step
that ends the previous particle (the birth) starts on a boundary cell, so it
already closes any open excursion. The teleport therefore never splices two
excursions together.

Why not censor these runs or treat restarts as excursion boundaries? These
centre-launched runs are exactly the excursions whose duration is set by
diffusion across the blob, of order L² (expected exit time from the centre of
a disk of radius R is R²/2). Censoring them would remove the diffusive scale
the calibrator is meant to supply. Treating the teleport as a boundary visit
would change the instrument's definition for one walker only.

**Registered diagnostic, not gate:** `idlar:SEED` is the identical trajectory
(same seed and geometry), but excursions that **began at a restart** are
dropped. They are not completed and not censored, and their steps stay in the
`interior_steps` budget. This lets the boundary-return excursions be read
alone. It does not override C1I.

**Growth note.** IDLA width grows like t^(1/4), not t^(1/3): each birth costs a
particle about R² steps, so A ~ t^(1/2). This matches the internal-DLA remark
in `notes/cube-root-hypothesis.md`. C1I therefore **does not** test whether
IDLA resembles the ant. It tests whether the instrument and Score can see
diffusive, L²-scaled excursions inside a compact, growing territory.

### Predictions and ambiguity (frozen)

- **C1I: predicted D.** About one centre-launched excursion per particle, each
  of order L², with only a few short boundary-return excursions per particle.
  The particle leaves through a boundary cell with probability ≥1/4 per
  boundary step.
- **C1E: predicted D, with an honest ambiguity.** The territory grows slowly,
  and the walker's stationary law on it is uniform. Its excursions all start
  next to the boundary. In a two-dimensional domain, the number-weighted
  survival of such excursions has an L-independent short-time head (roughly
  τ^(-1/2)) and only its cutoff scales with L². The Score compares
  number-weighted survival curves on a fixed u-grid, so a short head that does
  not move with L may push the Score toward S or inconclusive **even for a
  genuinely diffusive, compact walker**. The stage-1 synthetic check planted
  pure-scale laws, which have no such head. A C1E result that is compact but S
  or inconclusive is therefore read as evidence about the **instrument**: the
  Score may not see boundary-launched diffusion. It is not read as evidence
  that Eden is sweep-like.

### Compactness pre-check (unchanged rule, applied to each calibrator)

Use the same retention filters as Score (k∈[16,24], not escaped,
n_completed≥200, censored_step_share≤0.20, L≥4, ≥200 binned durations).
Apply the check to the pooled `eden` seeds and, separately, the pooled `idla`
seeds:

1. L_max/L_min ≥ 2;
2. A_max/A_min ≥ 4;
3. median A/P² ≥ 0.04.

`idlar` has the same geometry as `idla`, so its compactness is reported only.

### Calibrator outcomes (frozen; one label per walker)

- **PASS:** compactness passes, frozen verdict D, not censoring-fragile.
- **INCONCLUSIVE:** compactness passes, verdict S or inconclusive.
- **INADEQUATE:** compactness fails, or verdict uninformative or
  censoring-fragile.

Score rule unchanged: prefer D if Score(L²) ≤ 0.75·Score(L); prefer S if
Score(L) ≤ 0.75·Score(L²); else inconclusive. The u-grid, filters, KM
censoring-fragile rule and margin are all unchanged. If a walker fails, it
fails. There is no parameter shopping, no re-run with other seeds and no
alternative restart treatment.

### Controls

- **C0 (instrument):**
  - The stage-1 probe match on `rw:7`/`rotor:7` and the mutant panic, re-run
    on a tiny non-cohort smoke.
  - `--check` budget identity on every spec.
  - For `eden` and `idla`, which have no `probe_walker` equivalent, `--check`
    instead recomputes area and perimeter from scratch at every recorded
    window by scanning the board. This is an independent count, not the
    incremental `Region` counters, and the two must agree.
  - `eden` must also show that every accepted birth had `n ≥ 2` or used the
    `q1` draw; `idla` births must start on a boundary cell.
  - `idla:S` and `idlar:S` must agree on area, perimeter, new_cells and
    boundary_steps in every window.
- **C2 (mean-field):** fresh seeds; must again prefer S with mean τ/L in
  [0.5, 2.0].
- **C3 (rotor):** measured only; no D/S bet.

### Gate (frozen)

Run the reserved confirmation cohort (`results/reserved_confirmation_specs.txt`,
exactly as reserved) **only if** all three hold:

- C0 PASS;
- C2 PASS;
- **at least one** of C1E or C1I is PASS.

If both C1E and C1I are INCONCLUSIVE or INADEQUATE: **stop**, and do not run
the cohort.

If the gate passes, apply the confirmation decision rule frozen in
Revision 1, unchanged: per-rule verdicts, a ≥75% family rule, and fewer than 4
eligible rules means revise. Interpret the readout **only relative to the
passing calibrator(s)**:

- **If only C1I passes:** the instrument has shown that it can see diffusive
  L² excursions that are launched from inside the territory. An ant S or
  "neither" readout then cannot be read as "the ant does not diffuse along
  its boundary".
- **If C1E passes:** boundary-launched diffusion is also visible.

### Sample (Revision 2)

- Board, horizon and band unchanged: 8192, max_log2 24, k=16..24,
  `RAYON_NUM_THREADS=4`, `--check` on every run.
- Fresh seeds `2026102841`..`2026102844` (four each) for:
  - `eden:SEED`;
  - `idla:SEED`;
  - `idlar:SEED`;
  - `mf:SEED`;
  - `rotor:SEED`.

  That is 20 specs in `results/rev2_calib_specs.txt`.
- Confirmation: only `results/reserved_confirmation_specs.txt`, and only if
  the gate passes.

### Compute

Expected to be minutes of wall time at most for the calibration (Revision 1
took seconds). Confirmation cost is as reserved.

## Revision 2 results (appended after registration `900f25ff9a6ec2abb90233670dc104789b58248e`)

**Revision 2 registration (hypotheses frozen, no outcomes):** `900f25ff9a6ec2abb90233670dc104789b58248e`  
**First Revision 2 results commit:** `1da42bdb2c3c23fb0d20bf99af4baefec5b9575d`  
**Instrument binary sha256:** `9f282ce855e0397954dd96c64ef983ed116153e020088c87a36b93532c935688`  
**Board / horizon:** 8192 / max_log2 24 / k=16..24 / `RAYON_NUM_THREADS=4` / `--check` on every run.  
**Compute:** C0 smoke plus the 20 calibration specs took about 2 s wall on this box (`results/rev2_calib_outer.log`). Confirmation **not run**.

**Deviation (procedural, recorded):** the `eden`/`idla`/`idlar` walker code and
`scripts/run_rev2.sh` were written after the registration commit and were
committed only with the results (`1da42bd`), not in a separate commit before
measurement. The calibration ran with HEAD at `900f25f` and those files
uncommitted. The outer log records the binary hash. The committed source
rebuilds to that same hash (a later rustfmt pass was reverted because moved
panic line numbers changed the binary). The definitions, seeds, Score, margin,
compactness rule and gate were all fixed in `900f25f` before measuring. No
parameter was changed after outcomes, and no other `q1` was run.

All 36 band windows (4 seeds × k=16..24) were retained for every spec family.
No run escaped the board. The largest censored step share was ≈0.092 (rotor),
and ≤0.011 for every other family.

### C0
**PASS.** The `--check` smoke at grid 512 / max_log2 14 (`rw`, `rotor`, `cup:1.0`,
`eden`, `idla`, `idlar`, `mf`) covered four checks:

- the probe matches rw and rotor;
- `cup:1.0` ≡ `rw`;
- a full-bounding-box rescan matches the incremental area, perimeter and
  boundary counters at every window;
- birth invariants hold: Eden supported + fallback births + 1 = area; each
  IDLA birth starts from an unvisited cell; births + 1 = area.

Under `--check`, `idla` and `idlar` gave identical geometry. The stage-1
mutant still panics (exit 101).

### Compactness pre-check (unchanged rule)

| walker | L range | A range | median A/P² | compactness |
|---|---|---|---|---|
| eden | 7.34 (L 6.8–50.0) | 62.7 | 0.0652 | **pass** |
| idla | 4.01 (L 6.8–27.3) | 16.5 | 0.0714 | **pass** |

Both territories are filled, compact blobs whose L grows across the band. The
IDLA L range matches the registered width growth (about t^(1/4) over eight
doublings gives about four-fold).

### C1E (eden → D)
**INCONCLUSIVE.** Score(L)=0.1017, Score(L²)=0.1612, frozen verdict **S**
(not D). Not censoring-fragile (KM 0.1018 / 0.1613). Mean τ/L ≈ 3.07. This
is the registered Eden ambiguity: excursions launched from the boundary have
an L-independent short head, and the number-weighted Score is dominated by
that head.

### C1I (idla → D)
**INCONCLUSIVE.** Score(L)=0.0673, Score(L²)=0.0773, frozen verdict
**inconclusive** (neither ratio clears the 0.75 margin). Not
censoring-fragile (KM 0.0673 / 0.0774). Mean τ/L ≈ 26.7: the
restart-launched excursions are long, as registered.

### Diagnostic `idlar` (restart excursions dropped; not a gate)
Score(L)=0.0846, Score(L²)=0.1282, verdict S, mean τ/L ≈ 3.01. Once the
centre-launched excursions are removed, the IDLA boundary returns look like
Eden's. The IDLA D signal is carried only by the restart-launched excursions.

### Exploratory observation (post hoc, not a registered test)
In `results/figures/ccdf_idla.png`, the long tail in the τ/L² panel visibly
overlies better than in the τ/L panel. The Score does not reward this,
because it weights every excursion equally and the short head is shared
across L. This observation suggests, but does not establish, that a
tail-restricted or step-weighted Score might see the diffusive part. Any such
Score would need its own registration and calibration.

### C2 (mf re-gate)
**PASS.** Score(L)=0.0550, Score(L²)=0.1494, verdict S. Mean τ/L ≈ 0.997.
L range 6.60. Fresh seeds `2026102841`..`44`.

### C3 (rotor, measured)
Score(L)=0.1134, Score(L²)=0.1350, verdict **inconclusive** (allowed). Mean
τ/L ≈ 1.90. L range 6.21.

### Gate and confirmation
C0 PASS ∧ C2 PASS, but neither C1E nor C1I is PASS. **Gate FAIL, so stop.**
The reserved confirmation cohort (`results/reserved_confirmation_specs.txt`)
was **not run** and remains untouched.

### Retain / revise / stop (Revision 2)

**Stop.** Three compact or growing D candidates have now failed to make the
frozen number-weighted Score prefer τ/L²: the stay-on-reject cup, Eden-style
growth and IDLA. The two Revision 2 walkers pass compactness, so this failure
is not a geometry failure. The frozen Score cannot certify diffusive excursions
in these walkers, because their short boundary returns do not scale with L.
This is an **instrument limitation**. It is not evidence about the ants:

- it does not show that ant excursions are sweep-like;
- it does not show that ants fail to diffuse.

Retire Eden-style (`q1 = 1/64`) and IDLA as D calibrators *for this Score*
(`NR-20261028-excursion-score-compact-d-calibrators`). Any further step needs
a newly registered observable that is calibrated against the same walkers
before any ant data. One example is a tail-restricted collapse statistic. Do
not tune `q1`, the margin, the u-grid or the mask on these results.

## Next steps proposal (appended 2026-10-28 16:39 NZDT; post hoc, not registered)

Post hoc and exploratory (NOTEBOOK plan `f466101`, observation `e726ae1`; `results/rev2_short_share.txt`). In the retained Rev2
windows, short excursions (τ ≤ 3) are about 52% of completed excursions for Eden, 34% for IDLA, 73% for the rotor and 8% for
mean-field. They are under 2% of off-boundary time for all four. The number-weighted Score gives each of them a full vote.
Proposed for a future registration (nothing below is frozen):

1. **Time-weighted collapse:** the fraction of off-boundary time spent in excursions longer than s, compared across windows in
   s/L and s/L². This is the time-weighted outcome that `notes/ACTIVE.md` asks for.
2. **Depth–duration scaling:** record each excursion's maximum boundary distance d. Diffusive excursions give τ ~ d², sweeping
   ones give τ ~ d. The slope near 2 versus near 1 can be read within one run, with no fit of L across windows.
3. **Standing calibration panel:** Eden-style, IDLA, and the RW-in-compact-domain where valid on the diffusive side. Use a slope-1
   positive control. The square-ring fillers crawl a three-row edge profile, so they are expected to have almost no deep excursions
   (unchecked). A ballistic walker inside the visited set is the proposed slope-1 candidate and needs its own definition and checks.
4. **Synthetic-mixture gate:** before any walker calibration, a statistic must classify planted mixtures correctly, for example
   about 90% short returns with a diffusive or a sweep tail.
5. **Earlier estimator:** the first-passage C6 fit used only τ ≥ 64 and calibrated on mixtures with a geometric short
   component. It failed on ln-cutoff bias, coverage and identifiability, not on short-return swamping.

Write-up: `blog/_posts/2026-10-28-what-two-failed-calibrations-taught-the-instrument.md`.

## Reading the two follow-up series

The October–November series (Revisions 3–5) used fine histograms, depth and a pilot. The independent December series (Revisions 3–4) used exact durations and step-weighted quartiles. Revision numbers are local to each series. The December 4 study ran the 12 starts in `results/reserved_confirmation_specs.txt`. Treat those starts as observed in future designs. The December 5 follow-up used eight fresh patches per rule. Earlier statements about unused starts describe the state at the time.

## October–November · Fine histograms and depth

## Revision 3 registration: time-weighted survival (calibration only)

Registered 2026-10-29 09:17 NZDT. Base commit `9701882`. This section is written and committed
**before** any Revision 3 measurement, including the synthetic gate. No ant data (pilot or confirmation)
is run under this revision. The reserved confirmation rules, `results/reserved_confirmation_specs.txt`
and seeds 20261027901..908 are untouched.

### Why a new observable

Revision 2 showed that the number-weighted Score cannot certify D on compact walkers. Post hoc,
short returns (τ ≤ 3) are 34–73% of completed excursions but under 2% of off-boundary time
(`results/rev2_short_share.txt`). The pruning entry `NR-20261028-excursion-score-compact-d-calibrators`
retires Eden/IDLA only *for the number-weighted Score*. It explicitly does not exclude time-weighted
or tail-restricted statistics. Preflight decision: **RUN** (NOTEBOOK 2026-10-29 09:17).

### Observable (frozen)

For a retained window w with completed excursion durations τ_i, the **time-weighted survival** is

  S_tw(s) = Σ_{τ_i > s} τ_i / Σ_i τ_i,

the fraction of completed off-boundary time spent in excursions longer than s. Equivalently, it is
the survival function of the duration of the excursion containing a uniformly chosen completed
off-boundary step (size-biased law). Each window is compared on u = s/L and on u = s/L², with
L = A/P at window end as before.

*Why time-weighted and not tail-restricted (decided before data).* Under D, the number-weighted density is
≈ c·s^{-3/2} for 1 ≪ s ≪ L², with a cutoff at s ~ L². The number-weighted head is
L-independent. Conditioning on τ ≥ τ0 (fixed τ0) leaves the head shape √(τ0/s) unscaled.
Conditioning on τ ≥ cL is not a pure L² scaling under D, and conditioning on τ ≥ cL² is circular.
Time weighting multiplies by s: S_tw(s) ≈ 1 − √s/(c'L) + … which is a function of s/L² alone,
while the short head contributes mass O(√τ0 / L) → 0. Under S (geometric or sweep-like laws with
a scale ∝ L), size biasing preserves s/L collapse. Tail-restricted survival is therefore **not** used.

### Instrument change (frozen definition, implemented after this commit, before any measurement)

`examples/boundary_excursions.rs` gains a **fine histogram**, which adds data and changes nothing existing:
- For completed τ ≥ 1, set b = floor(log2 τ), sub = ((τ << 3) >> b) − 8 ∈ {0..7}, and fine index f = 8b + sub. This
  is 8 sub-bins per octave and exact for τ < 16.
- Per (window, f), record count and Σ τ (exact integer sums). Write them with a new flag `--fhist PATH`:
  columns `spec,k,fine,lo,hi,count,sum_tau`, where [lo, hi] is the inclusive integer τ range of bin f.
- Existing outputs (`windows` CSV, `--hist`) must be **byte-identical** to the pre-change binary on a smoke run
  (grid 512, max_log2 14, specs rw/rotor/cup/eden/idla/idlar/mf seed 7), with the old binary built from `9701882`
  in a separate target directory.
- `--check` gains these consistency checks per window: Σ fine counts = n_completed; Σ fine sum_tau = Σ completed τ;
  re-deriving coarse log2 bins from the fine bins (f >> 3) reproduces the `--hist` counts; and every recorded τ lies in [lo, hi].
  The existing `--mutant` must still panic under `--check`. `cargo test --release --locked` must pass.

### Evaluation of S_tw (frozen)

The complementary mass M(s) = Σ_{τ>s} τ is exact at every fine-bin upper edge hi_f. Between consecutive
upper edges, M is linearly interpolated in s (mass spread evenly over the integers of a bin). Below
the first edge, M(s) = total for s < 1. Above the last non-empty bin, M = 0. S_tw = M/total.
The u-grid is u_j = 2^{-8 + j/2}, j = 0..32 (1/256 .. 256), exactly as in the `analyse.py` code
(see the note on the grid comment in NOTEBOOK 2026-10-29 09:17). The mask keeps grid points where at
least one window has S_tw in (0.05, 0.95). If fewer than 3 points remain, the Score is NaN.

### Score and decision rule (frozen, unchanged in form)

Score_tw(L) and Score_tw(L²) are mean pairwise mean |S_tw,w1(u) − S_tw,w2(u)| over masked grid points across all retained windows
of a kind (all seeds pooled). The verdict is **D** if Score_tw(L²) ≤ 0.75·Score_tw(L); **S** if Score_tw(L) ≤ 0.75·Score_tw(L²);
else **inconclusive**. The kind is **uninformative** if L_max/L_min < 2 among retained windows.

### Retention (frozen)

The Revision 2 filters are unchanged: k ∈ 16..24, not escaped, n_completed ≥ 200, censored_step_share ≤ 0.20, L ≥ 4. One filter is added:
the **effective sample size** n_eff = (Σ τ)² / Σ τ² ≥ 30, where Σ τ² is approximated per fine bin by sum_tau_f² / count_f
(exact for single-integer bins).

### Censoring sensitivity (frozen)

Recompute Score_tw with each retained window's open excursion (if `n_censored` > 0 and `unresolved_steps` > 0) added
as one more excursion of length `unresolved_steps` (a lower bound) to that window's mass. If this verdict differs
from the primary verdict, the kind is **censoring-fragile**, which counts as INADEQUATE for any gate.

### Calibrators and what each must show

The D status of the walker calibrators is **theoretical, not by construction**:
- **Eden** (`eden`, q1 = 1/64): every neighbour of an interior (non-boundary) cell is visited, so interior steps are
  always accepted, and the walker is an exact simple random walk until it starts a step on a boundary cell.
  An excursion is therefore an SRW hitting time of the boundary-cell set inside a compact, slowly changing domain.
  That is D asymptotically, *if* the boundary is regular enough and the shape is stable across windows.
  Neither is guaranteed at L ≈ 7–50.
- **IDLA** (`idla`): restart-launched excursions are exit times of SRW from the centre, ~R² ∝ L², and should dominate
  the time weight. Same caveats; its L range was only about 4 in Rev2.
- Hence a **synthetic calibrator with a duration law known by construction** comes first (G1).

**G0 instrument:** this is the change list above (byte-identical smoke, new `--check` consistency, mutant panics, cargo tests).

**G1 synthetic discrimination (Python, `scripts/synth_rev3.py`, PEP 723 numpy).** Durations are fed through the same
fine binning and the same Score_tw code. The panel is 4 pseudo-seeds × 9 windows k = 16..24, with L_k = 6·2^{3(k−16)/8} (6 → 48).
Each window draws iid durations until the cumulative Σ τ first reaches 2^{k−2}, keeping the last draw. Laws:
- **SD** (D by construction): gambler's-ruin absorption time from 1 on {0..M}, with M = round(2L).
- **SD2** (D, heavy head): a mixture of 0.7 short atom P(τ = j) = 2^{−j} (j ≥ 1) and 0.3 SD.
- **SS1** (S): 0.6 short atom as above, else τ = ceil(L·V) with V ~ U(0.5, 3).
- **SS2** (S, diffusive shape, cutoff ∝ L): gambler's ruin from 1 on {0..M}, with M = round(4√L).
- **SG** (S): geometric on {1, 2, …} with mean L.

Gambler's-ruin times are sampled exactly from their pmf (computed by iterating the transition matrix
until survival < 1e−12; the residual is put on the cap). There are 20 replicates per law. Seeds come from
`numpy.random.SeedSequence(2026102971).spawn(...)` in the fixed order (law alphabetical, replicate 0..19).
**PASS** if every law gets its correct verdict in ≥ 18/20 replicates and the opposite verdict in 0/20.
If G1 fails, **stop** before any walker run. The number-weighted Score on the same synthetic data is reported only;
the expectation, not gated, is that it fails on SD/SD2.

**Walker calibration (fresh seeds 2026102951..2026102954; unused per grep at `9701882`).** Kinds eden, idla,
idlar, mf and rotor make 20 specs in `results/rev3_calib_specs.txt`. Board 8192, max_log2 24, `RAYON_NUM_THREADS=4`, `--check`.
- **C1E-tw:** eden passes compactness (Rev1 rule: L range ≥ 2, A range ≥ 4, median A/P² ≥ 0.04), its Score_tw verdict is **D**,
  and it is not censoring-fragile.
- **C1I-tw:** idla, with the same requirements.
- **C2-tw:** mf Score_tw verdict is **S**, and the number-weighted mean τ/L (bin-midpoint, as in Rev2) is in [0.5, 2.0].
- **idlar:** a diagnostic only, predicted D, not gated.
- **rotor:** reported only. Unscored guess on record: S.
- **Replication line (not gated):** the frozen number-weighted Rev2 Score on the fresh seeds. Expected, replicating
  Rev2: eden S, idla inconclusive, mf S.

**Overall:** the Score_tw instrument counts as calibrated for an *excluded pilot* only if G0, G1, C1E-tw, C1I-tw and C2-tw
all PASS. If any fails, record the negative result, do not tune the margin, grid, mask, weighting, filters
or laws on these results, and add a pruning entry if warranted. If all pass, the next step is a **separately
registered** excluded pilot. It is not run under this revision.

Budget: under 15 CPU-minutes total (walker run similar to Rev2; synthetic sampling is pmf-based).

## Revision 3 results (calibration only; 2026-10-29 09:22–09:23 NZDT)

Registration `3d87d8b` (09:16:57 +13:00). Instrument and scripts `a8a93b1` (09:21:57), both committed before any
Revision 3 measurement. Binary sha256 `1c85ded9…dcca7`; full outputs below are in `results/`.

**G0 instrument: PASS** (`results/rev3_g0.txt`). Windows and `--hist` output are byte-identical to the `9701882` binary on
the 7-spec smoke. The new `--check` passes. `--mutant` and the new `--fine-mutant` both panic.
`cargo test --release --locked` passed 227 tests, 0 failed.

**G1 synthetic discrimination: PASS** (`scripts/synth_rev3.py` → `results/rev3_synth.{txt,json}`; 12 s CPU).

| law (truth) | Score_tw correct / opposite | median Score_tw(L) vs (L²) | number-weighted (report only) correct / opposite |
|---|---|---|---|
| SD (D) | 20/20 / 0/20 | 0.1070 vs 0.0189 | **0/20 / 20/20** |
| SD2 (D, 70% short head) | 20/20 / 0/20 | 0.1201 vs 0.0446 | **0/20 / 20/20** |
| SG (S) | 20/20 / 0/20 | 0.0162 vs 0.1516 | 20/20 / 0/20 |
| SS1 (S, 60% short head) | 20/20 / 0/20 | 0.0373 vs 0.1624 | 20/20 / 0/20 |
| SS2 (S, ruin shape, cutoff ∝ L) | 20/20 / 0/20 | 0.0161 vs 0.1258 | 20/20 / 0/20 |

All 36 synthetic windows were retained in every replicate. The number-weighted Score calls a law that is D by construction
**S in 20/20 replicates**. So the number-weighted Score mislabels a known-D law. This is consistent with the Rev2 failures being a bias of that Score rather than a property of the walkers, which the walker replication line below also suggests.

**Walker calibration** (`scripts/run_rev3.sh` → `results/rev3_calib_*`; `scripts/analyse_rev3.py` → `results/rev3_analysis.{txt,json}`;
seeds 2026102951..54; 2 s wall):

| kind | retained | L range | Score_tw(L) | Score_tw(L²) | verdict | censored-incl verdict | compactness | number-weighted (replication) |
|---|---|---|---|---|---|---|---|---|
| eden | 36 | 6.28–50.7 (8.09×) | 0.1078 | 0.0252 | **D** | D | pass (A/P² 0.0662) | S (0.1037 vs 0.1666) |
| idla | 36 | 6.43–27.5 (4.28×) | 0.1427 | 0.0404 | **D** | D | pass (A/P² 0.0709) | inconclusive (0.0627 vs 0.0742) |
| idlar | 31 (5 dropped, n_eff<30) | 8.14–27.5 (3.38×) | 0.0776 | 0.0401 | D | D | pass | S |
| mf | 36 | 10.7–66.1 (6.19×) | 0.0163 | 0.1421 | **S** | S | fails (0.0317; not required) | S; mean τ/L 0.9999 |
| rotor | 35 (1 dropped, n_eff<30) | 8.53–60.3 (7.07×) | 0.0897 | 0.0483 | **D** | D | fails (0.0092) | inconclusive |

Gates: **C1E-tw PASS, C1I-tw PASS, C2-tw PASS** (mf S, number-weighted mean τ/L = 0.9999 ∈ [0.5, 2]). idlar
(diagnostic) gave D as predicted. **Rotor gave D, against the unscored guess S.** The replication line reproduced
Rev2 exactly in kind: eden S, idla inconclusive, mf S. No verdict is censoring-fragile. The largest censored
share of window mass was 2.4%.

**Overall: the Score_tw instrument is calibrated for an excluded pilot** under this registration. The pilot
was **not run**. It needs its own registration (ant rule list, excluded seeds, and what the D/S verdict may and may not be read as; see below).

### Interpretation and an important limit (post hoc, not registered)

- The rotor D verdict is not evidence that the rotor diffuses. Its time-weighted curves collapse in s/L² with a sharp
  cliff at s/L² ≈ 2^4–2^5 (`results/figures/rev3_tw_rotor.png`). A/P² is roughly constant (≈ 0.009), so A ≈ 110 L²,
  and the cliff sits at τ ≈ 0.15–0.3·A. That looks like **sweeps of a sizeable fraction of the whole territory**.
- In any shape-stable domain A ∝ L², so **Score_tw cannot tell "τ ∝ L² (diffusive)" from "τ ∝ A (area-filling sweep)"**.
  It *can* tell both apart from boundary-local sweeps with τ ∝ L. For the ant question, a D verdict under
  Score_tw must therefore be read as "time is dominated by excursions scaling like the area". It must not be
  read as "diffusive".
- The post hoc depth–duration idea (τ vs maximum boundary distance d; d² vs d) would separate the two. It should be
  part of, or precede, the pilot registration.

### Retain / revise / stop (Revision 3)

**Retain Score_tw** as the calibrated excursion observable. **Do not run** the reserved confirmation. Next step: register an
excluded ant pilot under Score_tw. Before that, either add a registered depth–duration readout, or restrict the pilot claim to
"L vs L²/A scaling of time-weighted excursions".

## Revision 4 registration: depth–duration readout (calibration only)

Registered 2026-10-29 17:58 NZDT. Base commit `8904956` (main after PR #29 merged). This section is written and
committed **before** any Revision 4 measurement, including the instrument smoke and the synthetic gate. **No ant data**
(pilot or confirmation) is run under this revision. The reserved confirmation rules,
`results/reserved_confirmation_specs.txt` and seeds 20261027901..908 are untouched.

### Why, and a correction to the Rev3 remark

Rev3 showed that Score_tw separates τ ∝ L from τ ∝ L² ~ A, but cannot tell diffusion from area-filling sweeps.
The Rev3 write-up suggested that the depth–duration law (τ vs maximum boundary distance d) would separate "d²
(diffusive)" from "d (sweep)". **That remark is only half right, and this registration corrects it before
measuring:** a systematic sweep that covers the region of depth ≤ d (a raster, or a rotor's Eulerian-like tour)
also takes τ ∝ d². The depth exponent therefore separates **area-filling** excursions (diffusive *or* systematic
sweep; τ ∝ d²) from **line-like** excursions (ballistic radial runs, τ ≈ 2d; straight chords, τ ∝ √(Rd); boundary-
parallel runs). A separate report-only readout, the revisit ratio τ/N (N = distinct cells), is registered to say
something about diffusion vs sweep. It is not gated.

Pruning-index preflight (`8904956`): `rg -n -i -e depth -e ballistic -e sweep -e revisit -e distinct -e excursion
notes/pruning-index/entries/` hit 4 files. Only `NR-20261028-excursion-score-compact-d-calibrators` concerns this
observable family. It retires the **number-weighted** Score on Eden/IDLA and explicitly excludes other statistics. The
other three (`crawler-window`, `wall-vs-memory-no-wall-porous`, `kappa-exposure-classes`) match on words only
(`kappa-exposure` lists "depth-resolved" observables as *not excluded*). None covers a depth–duration exponent.
Decision: **RUN**.

### Statistic (frozen)

Region and boundary are as before: a visited cell is a *boundary cell* if it has an unvisited 4-neighbour. An
*excursion* is a maximal run of consecutive steps that start on interior cells.
- **The region is frozen during an excursion.** An interior step starts on a cell whose 4 neighbours are all visited,
  so it cannot create a cell. The boundary at excursion start is the boundary for the whole excursion. `--check`
  asserts this.
- **Depth** δ(x) of an interior cell is its L1 distance to the nearest boundary cell (δ ≥ 1). It is computed by
  expanding L1 rings, using 1-Lipschitz continuity for consecutive cells (unit steps) and a full search after a
  teleport (mf every step, IDLA restart).
- **Per completed excursion:** τ = number of steps (as before); d = max δ over the excursion's step-start cells;
  N = number of distinct step-start cells. The excursion is attributed to the window in which it completes.
  Censored (open at window end) excursions are excluded; their count is in the windows file as before.
- **Output** (`--dhist`): per window, two marginal histograms with fine log bins (`fine_index`, exact below 16,
  8 per octave above). Axis `d` bins by d; axis `tau` bins by τ. Each row has count, Σ τ, Σ d and Σ N.

### Estimator (frozen)

Window retention is the Rev2/3 filter with a larger L floor: k ∈ 16..24, not escaped, n_completed ≥ 200,
censored_step_share ≤ 0.20, and **L ≥ 12** (L = A/P at window end; the floor gives room for d ∈ [4, L]).
- **Per window,** take the d-bins with d_lo ≥ 4, d_hi ≤ ⌊L⌋ and count ≥ 20. If there are ≥ 4 such bins
  and their mean-d span (max/min) is ≥ 3, β_w is the unweighted OLS slope of ln(mean τ) on ln(mean d) over those bins.
  Otherwise the window is not fittable and is dropped.
- **Kind exponent** β = median of β_w over all retained windows, pooled across seeds. Also reported: per-seed medians,
  the between-seed SD of those medians, and the share of completed off-boundary time in excursions with d ∈ [4, L].
- **Calls:** **area** if β ≥ 1.70; **line** if β ≤ 1.30; inconclusive otherwise. *Uninformative* if there are fewer than
  3 retained windows.
- **Why d ≥ 4:** lattice corrections. For a 1D simple random walk E[τ | max = d] ≈ (2d² + 2d − 1)/3, with local
  slope 1.75 at d = 3, 1.8 at d = 4 and ≈1.9 by d = 8–15. Ballistic τ = 2d − 1 has local slope 2d/(2d−1) = 1.14
  at d = 4. The thresholds 1.70 and 1.30 sit between these with margin.
- **Revisit readout (report-only, not gated):** per retained window, take the τ-bins with τ_lo ≥ 16, τ_hi ≤ L² and
  count ≥ 20 (≥ 4 bins). γ_w is the OLS slope of ln(Σ τ / Σ N) on ln(mean τ). The kind value γ is the median over windows.

### Calibrators and predicted calls (written before any data)

**G1 synthetic gate** (`examples/boundary_excursions_depth_synth.rs`, SplitMix64, base seed **2026102981**, grepped
unused). The panel matches Rev3: 4 pseudo-seeds × windows k = 16..24, L_k = 6·2^{3(k−16)/8}, depth cap M = round(2L);
excursions are drawn until Σ τ ≥ 2^{k−2}. The output goes through the same binning and estimator code. Only k ≥ 19
(L ≥ 12) can be retained.

| law | construction | truth | predicted call |
|---|---|---|---|
| SD | 1D SRW from depth 1, absorbed at 0, reflecting at M | diffusive | area |
| SDL | 40% lazy SRW (stay ½); 60% shallow atom: d uniform in {1,2,3}, τ ~ Geom(mean L) | diffusive + boundary crawl | area |
| SA | area sweep: d with P(d ≥ x) = 1/x capped at M, τ = d² + U{0..d} | systematic area sweep | **area** (the stated limitation) |
| SB | ballistic: same d law, τ = 2d − 1 + Σ_{2d−1} Geom(½) pauses | line | line |
| SC | chord: same d law, τ = ⌈2√(d(2R − d))⌉, R = 2L | line (β ≈ 0.4) | line |

20 replicates per law. **G1 PASS** if every law gets the correct call in ≥ 18/20 and the opposite call in 0/20.

**Walker calibration:** fresh seeds **2026102961..64** (grepped unused at `8904956`), 4 seeds × {eden, idla, idlar, mf,
rotor, bal} = 24 specs (`results/rev4_calib_specs.txt`). Board 8192, max_log2 24, `--check` on, RAYON_NUM_THREADS=4.

New control walker **`bal:SEED`** (line-like by construction). On a boundary cell it draws a uniform heading.
It then proposes one step along that heading: to a visited cell it moves; to an unvisited cell it applies the Eden
birth rule (accept if the target has ≥ 2 visited neighbours; if it has 1, accept with probability 1/64; otherwise stay).
On interior cells it keeps its heading, so every excursion is a straight segment between boundary cells, and N = τ
exactly (asserted under `--check`).

| kind | prediction | confidence | role |
|---|---|---|---|
| eden | area (local SRW in a compact domain) | ~90% | **gate C1E-d** |
| idla | area. Restart excursions start at depth ≈ 2L > L, so they fall outside the fit range. | ~85% | **gate C1I-d** |
| bal | line (chords; axis-faceted domain may give β near 0–0.6) | ~85% | **gate C-line** |
| idlar | area | ~80% | report-only |
| mf | not line; probably β ≥ 1.7. The readout assumes spatially continuous motion and mf teleports every step, so its d is the max of ~τ independent depth draws. | low (~55%) | report-only |
| rotor | **area** is my honest guess (Rev3 cliff at τ ≈ A/5 looks like Eulerian sweeps). Inconclusive is the main alternative. | ~55–60% | report-only |

Revisit readout predictions (report-only, low confidence): eden γ > 0.05 (2D SRW recurrence, τ/N ~ ln τ); bal γ = 0
exactly; rotor |γ| < 0.05 (sweeps rarely revisit); mf ≈ 0 (teleports rarely revisit). If the rotor reads area *and*
γ ≈ 0 while eden has γ > 0.05, that is consistent with "area-filling sweep, not diffusion". It is not a test.

### Gates and failure criteria

- **G0 instrument:** windows, `--hist` and `--fhist` output byte-identical to the `8904956` binary on the 7-spec smoke
  (seed 7, max_log2 14, grid 512). The `--check` additions pass: brute-force depth (min L1 to any boundary cell in the
  bounding box) equals incremental depth on every interior step with t < 2^13 and every t ≡ 0 mod 2^16; no birth during an
  excursion; bal N = τ. A new `--depth-mutant` (Chebyshev rings instead of L1) must panic under `--check`, and the
  existing `--mutant` and `--fine-mutant` must still panic. `PROPTEST_RNG_SEED=20261019 cargo test --release --locked` passes.
- **G1 synthetic** as above. If G1 fails, stop before walkers.
- **C1E-d:** eden → area. **C1I-d:** idla → area. **C-line:** bal → line.
- **Overall:** the depth readout counts as calibrated for an *excluded ant pilot* only if G0, G1, C1E-d, C1I-d and C-line
  all pass. If any fails: record it, do not tune thresholds, d range, bin counts, filters or laws on these results, stop,
  and add a pruning entry if warranted. Even if all pass, **no ant data are run under this revision**. A proposed
  (unregistered) pilot plan is written instead.

### What this readout cannot distinguish

1. Diffusion vs systematic area-filling sweeps: both give τ ∝ d² (SA is the planted demonstration). The revisit readout
   is a hint, not a test.
2. Ballistic radial runs vs chords vs boundary-parallel runs: all read line.
3. Shallow behaviour: excursions with d < 4 are not fitted. Their time share is reported, and β says nothing about it.
4. Non-local movers (mf): depth then measures where the teleports land, not how motion is organised.
5. Asymptotics: d ≤ L ≤ ~50 here. This is a finite-window readout, and lattice corrections (local SRW slope ≈1.8–1.9)
   are part of what the thresholds absorb.

Budget: under 60 CPU-minutes. If mf's full depth search per step makes a single mf spec exceed 20 CPU-minutes, mf
(report-only) is dropped and this is recorded as a deviation.

## Revision 4 results (calibration only; appended after registration `e066256`)

Run 2026-10-29 18:02–18:04 NZDT at `acefd81` (`scripts/run_rev4.sh`; G0 via `scripts/g0_rev4.sh`, record in
`results/rev4_g0.txt`). Binary sha256 `43e16570…70fe8`, synthetic generator `06b21ee5…bcaf`; all files hashed in
`results/sha256sums.txt`. **No ant data were run.**

### Gates

| gate | result |
|---|---|
| G0 instrument | **PASS.** Windows, hist and fhist are byte-identical to the `8904956` binary (with and without `--dhist`). `--check` exits 0 on the 7-spec smoke and on `bal:7`. `--mutant`, `--fine-mutant` and `--depth-mutant` each panic (exit 101). `cargo test --release --locked`: 227 passed, 0 failed. |
| G1 synthetic | **PASS.** 20/20 correct and 0/20 opposite for every law. Median β: SD 1.923, SDL 1.916, SA 1.951 (area); SB 1.057, SC 0.439 (line). |
| C1E-d (eden → area) | **PASS**, β = 1.994 |
| C1I-d (idla → area) | **PASS**, β = 1.997 (thin: see below) |
| C-line (bal → line) | **PASS**, β = 0.413 |

The depth readout therefore counts as **calibrated for an excluded ant pilot**, with the caveats below.

### Walkers

| kind | retained (dropped) | β median (range) | between-seed SD | call | prediction | time share in fit range | γ (revisit, report-only) |
|---|---|---|---|---|---|---|---|
| eden | 25 (11 L<12) | 1.994 (1.928–2.104) | 0.008 | area | area ✓ | 0.346 | 0.133 |
| idla | 6 (16 L<12, 14 not fittable) | 1.997 (1.923–2.097) | 0.054 | area | area ✓ | **0.011** | 0.091 |
| bal | 25 (11 L<12) | 0.413 (0.072–0.681) | 0.087 | line | line ✓ | 0.306 | 0 (exact) |
| idlar | 6 (same as idla) | 1.997 | 0.054 | area | area ✓ | 0.274 | 0.158 |
| mf | 32 (4 L<12) | **0.492** (0.337–0.758) | 0.009 | **line** | not line ✗ | 0.003 | 0.001 |
| rotor | 20 (5 L<12, 11 not fittable) | 1.901 (1.838–2.085) | 0.012 | area | area ✓ (~55–60%) | 0.155 | **0.185** |

Figure: `results/figures/rev4_depth_duration.png` (mean τ against mean d per retained window, normalised to the first
fitted bin, with slope-2 and slope-1 guides).

Revisit predictions: eden γ > 0.05 ✓, bal γ = 0 ✓, mf ≈ 0 ✓, **rotor |γ| < 0.05 ✗**. The rotor has the *largest* γ of
any kind (0.185, above eden's 0.133). So the "area plus γ ≈ 0 means sweep, not diffusion" pattern did not appear, and
the hint cannot be used as registered.

### Reading

- **Area vs line works on the walkers it was built for.** Eden, IDLA and the rotor sit near slope 2; the straight-line
  walker sits far below slope 1. The between-seed spread is small next to the 1.30–1.70 gap.
- **IDLA's pass is thin.** Only 6 windows (L 22–27) were fittable, and they cover ~1% of IDLA's off-boundary time. As
  registered, restart excursions start at depth ≈ 2L, outside d ≤ L. idlar (restart excursions dropped) has exactly
  the same retained windows and β, which confirms the fit range contains no restart excursions. The gate checks that
  IDLA's *local* motion is area-like, and nothing more.
- **mf reads line, against my low-confidence prediction.** For a teleporting mover, d is the maximum of τ independent
  depth draws. Given its maximum, τ grows only slowly with d, so the slope is shallow whatever the motion. This is
  limitation 4 in action: **a line call is not evidence of line-like motion unless the mover is spatially continuous.**
  Ant rules are continuous (unit steps), so this does not affect the ant pilot's interpretation, but it does rule out mf
  as a sanity control for this readout. Its fit range also covers only 0.3% of its time.
- **The rotor revisits a lot.** γ = 0.185 means τ/N grows with τ faster than for eden. A plausible (untested) reason: a
  rotor walker inside a frozen region cycles through its rotor configurations and retraces cells many times. "Systematic sweep" does
  not imply "few revisits", so the γ hint is retired for this purpose (post hoc reading; nothing was tuned).

### Deviations

1. The registration heading says 17:58 NZDT, but commit `e066256` is stamped 17:55:58 NZDT. I wrote the heading time
   ahead of the commit by about 2 minutes. The commit precedes every Rev4 measurement either way.
2. `run_rev4.sh` first called `uv run --frozen --script`, which fails without a script lockfile. It was switched to
   `uv run --frozen python` (the project env already has numpy) in `acefd81`, before any walker run. The synthetic CSV
   had been generated but not scored. It is deterministic and was regenerated and scored by the fixed script.
3. Under `--dhist`, the old `--mutant` panics at the new depth/distinct bounds check rather than its original window
   probe. `g0_rev4.sh` therefore runs `--mutant` and `--fine-mutant` without `--dhist`, where they panic at their
   original checks ("window k=9", the fine bin range), as registered.
4. mf ran ~100 s per spec (budget limit 20 CPU-min), so it was not dropped.

### Limitations

Those registered still hold: depth does not separate diffusion from sweeps, d ≤ L ≤ ~50, and nothing below d = 4 is
fitted. Added after the data: IDLA's gate rests on ~1% of its time; mf shows that non-local movers read line; and the
revisit ratio does not mark sweeps.

### Compute

About 8 CPU-minutes for the calibration (mf 4 × ~102 s; the other 20 specs ~1 min total; G1 and Python a few
seconds), plus ~2 CPU-minutes for the seed-7 timing smoke and G0, and the cargo test build. That is well under the
60 CPU-minute budget.

## Proposed ant pilot (not registered; nothing run)

This needs a separate registration commit before any data.
- **Rules:** the excluded development rules already used in the stage-1 pilot (`results/pilot_specs.txt`, RLLR / RLLRL /
  RLLLRR / RLLLLRLL), on **new seeds**. Not the reserved confirmation rules, and not seeds 20261027901..908.
- **Readouts per rule:**
  - Score_tw (Rev3, frozen) for τ ∝ L vs τ ∝ L²;
  - β (Rev4, frozen) for area vs line;
  - the d < 4 time share, reported alongside.
- **Interpretation grid (to register):**

  | Score_tw | β | reading |
  |---|---|---|
  | D | area | area-filling interior excursions (diffusion and sweep not separated) |
  | S | line | boundary-local or straight runs |
  | D | line, or S with area | registered as "readouts disagree"; no claim |

- **No γ claim.** The rotor shows revisits do not mark diffusion.
- **Gate:** require ≥ 3 fittable windows per rule. A rule with < 5% of time in the fit range is reported as "β covers
  little of the time" rather than read.
- **Open question:** a diffusion-vs-sweep discriminator that the rotor fails differently from eden. Candidates are the
  rotor τ/A collapse (Rev3 question) or the spread of τ at fixed d (deterministic sweeps should be tighter). This would
  need its own synthetic gate.

## Revision 5 registration: excluded ant pilot under Score_tw + β (no confirmation)

**Drafted 2026-11-25 08:53–09:20 NZDT (+13:00) on branch `exp/excursion-pilot-scoretw-beta`, base `origin/main`
`a9dfa4db41fd804621538207b652c955bd8db982`. Committed and pushed alone, before any Revision 5 measurement; the
commit time is the git stamp of this section's commit. Not run on any data before registration.** Analysis and run
scripts are written and committed *after* this commit and before the pilot runs. The reserved confirmation rules,
`results/reserved_confirmation_specs.txt` and seeds 20261027901..908 are **untouched**. **No confirmation is run under
this revision.**

What I had seen before drafting (disclosed, not a measurement under this revision): the committed stage-1 pilot
window geometry (`results/pilot_windows.csv`, seeds `@2026102721/22`), only to check feasibility. Window-end L for
the four rules runs from about 11–19 at k = 16 to 62–166 at k = 24, none escaped, and n_completed is ≥ 573 per window.
The stage-1 number-weighted pooled ant verdict (D, `results/analysis.json`) is on record from 2026-10-27. Neither
Score_tw nor β has ever been computed on any ant trajectory.

### Question

Under the two calibrated instruments, are the interior (off-boundary) excursions of the chaotic development rules
**area-filling** (time dominated by excursions with τ ∝ L² ~ A, and τ ∝ d² in depth) or **line-like / boundary-local**
(τ ∝ L, and τ growing at most linearly in depth)? This is the "area vs line" question only. Neither instrument can
separate diffusion from a systematic area-filling sweep (Rev3 rotor; Rev4 SA law), so **no diffusion claim** can come
out of this pilot whatever the result.

### Pruning-index preflight

Index revision `a9dfa4db41fd804621538207b652c955bd8db982` (7 entries). Query:
`rg -l -i -e excursion -e depth -e 'time-weighted' -e sweep notes/pruning-index/entries/` hits
`NR-20261028-excursion-score-compact-d-calibrators` (number-weighted Score on Eden/IDLA; retires those calibrators
for that Score only, explicitly not time-weighted statistics), `NR-20261027-reflecting-cup-d-calibrator` (cup as D
calibrator; different walker, not this readout) and `NR-20261025-kappa-exposure-classes-exposed-edge` (lists
depth-resolved observables as not excluded). None covers Score_tw or β on ant rules. Decision: **RUN** (excluded pilot).

### Sample (frozen)

- **Rules:** the stage-1 excluded development rules `RLLR`, `RLLRL`, `RLLLRR`, `RLLLLRLL` (not the reserved rules).
- **Seeds:** new patched seeds `@2026112501`..`@2026112504` (radius-2 random patch, as stage 1). Each was grepped
  across the working tree at `a9dfa4d` and is unused. 4 rules × 4 seeds = 16 specs in `results/rev5_pilot_specs.txt`.
  These 16 (rule, seed) pairs join the stage-1 eight as **permanently excluded** from any confirmation cohort.
- **Board / horizon / windows:** grid 8192, max_log2 24, `--check` on every spec, `RAYON_NUM_THREADS=4`, band k = 16..24.
  These are the same as every calibration (Rev3/Rev4), so the instruments are applied as calibrated.
- **Instrument:** `examples/boundary_excursions.rs` at main (unchanged since Rev4), with `--hist --fhist --dhist`.

### Readouts (frozen; code reused unchanged)

Per rule, pooling its 4 seeds as a "kind":
1. **Score_tw verdict** (Rev3, `tw_score.py` + the `retained_tw` retention of `analyse_rev3.py`, unchanged: k ∈ 16..24, not
   escaped, n_completed ≥ 200, censored_step_share ≤ 0.20, L ≥ 4, n_eff ≥ 30). The verdict is D (τ ∝ L²), S (τ ∝ L),
   inconclusive, uninformative (L_max/L_min < 2), or censoring-fragile (the censored-inclusive verdict differs).
2. **β call** (Rev4, `depth_score.py` + the retention of `analyse_rev4.py`, unchanged: as above but L ≥ 12; per-window
   fit over d-bins in [4, ⌊L⌋] with count ≥ 20, ≥ 4 bins, span ≥ 3; rule β = median over windows). The call is area
   (β ≥ 1.70), line (β ≤ 1.30), inconclusive, or uninformative (< 3 fittable windows).
3. **Fit coverage:** the median over β-retained windows of the share of completed off-boundary time in excursions with
   d ∈ [4, ⌊L⌋]. If it is < 0.05, the β call is reported as **"β covers little of the time"** and is not read.
4. **Shallow share (report-only):** the share of completed off-boundary time in excursions with d ≤ 3, pooled over
   β-retained windows (Σ sum_tau over d-bins with hi ≤ 3 / Σ sum_tau over all d-bins).
5. **Revisit γ: report-only, no reading** (retired in Rev4).

### Agreement table (frozen)

| Score_tw | β (with coverage ≥ 0.05) | per-rule reading |
|---|---|---|
| D | area | **AREA-FILLING**: time is dominated by excursions scaling like the area, and they fill area in depth (diffusion and sweep not separated) |
| S | line | **LINE-LIKE**: time is dominated by excursions scaling like L that grow at most linearly with depth (boundary-local or straight runs) |
| D | line | **DISAGREE**: no claim |
| S | area | **DISAGREE**: no claim |
| inconclusive / uninformative / censoring-fragile | any | **UNREAD** (reason recorded) |
| any | inconclusive / uninformative / "covers little of the time" | **UNREAD** (reason recorded) |

**Censoring and non-reaching.** Censored (open at window end) excursions never enter either readout. The Rev3
censoring-sensitivity rule is the only censoring handling, and it makes a rule censoring-fragile, i.e. UNREAD.
Windows failing retention (escaped, too few excursions, too much censored mass, L below floor, not fittable) are
dropped and counted by reason. A rule whose windows never reach the L ≥ 12 floor or whose excursions never reach
d ≥ 4 in enough bins is uninformative on β, so UNREAD. No window is imputed, and no seed is replaced or added.

**Flags (report-only; they do not change the primary reading but must be stated next to it):**
- **L-range-fragile:** recompute both readouts on the retained windows with L ≤ 50.7 (the largest retained eden L in
  Rev3, i.e. the top of the range where an area-scaling walker was certified). If the per-rule reading changes, flag the
  rule. Ant L reaches well above the calibrated range at k ≥ 21, so primary readings above L ≈ 50 are extrapolations.
- **seed-heterogeneous:** the per-seed β calls (median per seed) include both area and line, or the per-seed Score_tw
  verdicts (each seed scored alone with the same rules) include both D and S.

### Overall outcome statements (frozen before data)

Over the 4 rules:
- **4/4 AREA-FILLING:** "On the excluded development rules at windows 2^15–2^24, time-weighted interior excursions
  scale with the area and fill it in depth." This motivates, but is not, a registered confirmation on the reserved rules.
  It also motivates a diffusion-vs-sweep discriminator with its own synthetic gate.
- **4/4 LINE-LIKE:** the same statement with "scale with L and grow at most linearly in depth". This would contradict the
  stage-1 number-weighted D reading, which was itself biased (Rev3 G1).
- **≥ 1 DISAGREE, or a mix of AREA-FILLING and LINE-LIKE:** "rule-dependent or instrument-disagreeing, no family-level
  reading." The next step is to understand the odd rule (per-window curves, seed heterogeneity) before any confirmation.
- **≥ 2 UNREAD:** "the pilot is uninformative for ants at this horizon." Revise the design before any confirmation.
- Any other combination is reported as counts, with no family-level reading.

### Registered predictions (not gated; honest guesses)

- Score_tw: D for each rule (~65%). The main alternative is inconclusive, because ant windows have a much wider L
  range than the calibrators and the τ/L² collapse may drift.
- β: area for each rule (~60%). The alternative is inconclusive (1.30–1.70) if ants mix boundary-parallel runs into
  deep excursions.
- Overall: ≥ 3/4 AREA-FILLING (~50%); ≥ 1 DISAGREE (~25%); ≥ 2 UNREAD (~10%).
- Shallow share: I expect 0.2–0.6 of the time at d ≤ 3, which is larger than eden's because ant blobs have ragged,
  fractal-ish edges.
- L-range-fragile on ≥ 1 rule: ~35%.

### Gates (frozen; stop at the first failure)

- **P0a instrument build/tests:** build `boundary_excursions` and `boundary_excursions_depth_synth` with `--release
  --locked` into a fresh `CARGO_TARGET_DIR`, check the build exit status, and log the binary sha256.
  `PROPTEST_RNG_SEED=20261019 cargo test --release --locked` must pass.
- **P0b calibration reproduces:** rerun all 24 Rev4 calibration specs (`results/rev4_calib_specs.txt`, same flags) and
  the Rev4 synthetic gate (generator base seed 2026102981, 20 reps, scored by `synth_rev4.py`), writing to `scratch/`.
  The calibration windows, hist, fhist and dhist must be byte-identical to the committed `results/rev4_calib_*.csv`, and
  the rescored synthetic `rev4_synth.{txt,json}` must be byte-identical to the committed ones (the synthetic CSV itself
  is not committed). `analyse_rev3.py` and `analyse_rev4.py`, run on the committed results, must reproduce
  `rev3_analysis.txt` and `rev4_analysis.txt` byte-identically.
- **P0c ant smoke (non-cohort rules):** `RL@7` and `LLRR@7` at max_log2 14, grid 512 with `--check --dhist` exit 0.
  `--mutant` and `--fine-mutant` (without `--dhist`) and `--depth-mutant --dhist` must each panic on that same smoke.
- **P1 pilot run:** all 16 specs complete with `--check` and exit 0.
- If P0 fails: stop, no pilot. If P1 fails: report it, do not rerun with other seeds.

### What the pilot can and cannot conclude

- **Can:** give a per-rule *development* reading (area-filling / line-like / disagree / unread) on these 4 rules at
  finite windows, and say whether a confirmation on reserved rules is worth registering.
- **Cannot:** say anything about diffusion vs sweeps, asymptotics (d ≤ L ≤ ~170), the reserved rules or any other
  rule, or the cube-root mechanism. It is not evidence for a confirmation: these trajectories are excluded. The
  stage-1 seeds are not reanalysed under Rev5.

### Compute / stopping

The pilot is < 20 CPU-minutes. P0b is ~8 CPU-minutes, mostly mf. The session total is < 45 CPU-minutes. If any single
spec exceeds 10 wall-minutes, stop and record a deviation. The pilot is stopped after one run: there is no rerun on
new seeds, no change to the board, horizon, thresholds, retention, grid or margin, and no confirmation.

Provenance (`results/provenance.txt`) records `sha256sum` of each run script, `git status --porcelain` (including
untracked files under this folder), commit, binary sha256, start/end times and command lines.

### Revision 5 amendment A1 (2026-11-25 09:02 NZDT; before any pilot data)

**What happened.** At `743beba`, P0a passed (`cargo test --release --locked`: 227 passed, 0 failed; `results/rev5_cargo_test.txt`).
P0b passed: all four Rev4 calibration files, the rescored Rev4 synthetic gate, and `rev3_analysis.txt`/`rev4_analysis.txt`
are byte-identical. **P0c, as registered, FAILED.** The non-mutant smoke panicked with `window count` 5 vs 6
(`results/rev5_p0_attempt1.txt`, `results/rev5_p0_attempt1_smoke.err`).

**Diagnosis (instrument-only; no ant pilot data).** `RL@7` builds its highway and **escapes the 512 board** during window
k = 14 (its rows carry `escaped = true`). For an escaping run, `boundary_excursions` keeps the partial escape window,
while `probe_walker` drops it. So `--check`'s window-count assertion is not defined on escaping runs. This is a mismatch in
the checker's escape convention. It is not a disagreement on any completed window: the escape flags agree, and the
same `RL@7 --check --dhist` at grid 8192 exits 0. `LLRR@7` passed at 512. The registered smoke board (512, copied from the
walker G0) was the wrong choice for a highway rule. Consequences for the pilot readout: none, because the
`escaped` flag is per spec and every retention filter drops all windows of an escaped spec. Consequence for P1: a
pilot spec that escaped the 8192 board would panic under `--check`. P1 then fails, and that is reported (not rerun).

**Amendment (frozen now).** P0c is rerun with the same two rules on the **pilot board**: `RL@7`, `LLRR@7`, max_log2 14,
**grid 8192**, with `--check --dhist` (must exit 0). The three mutants run on the same smoke and must each panic. Nothing
else changes: rules, seeds, readouts, agreement table, flags, outcome statements and stopping rules are untouched. Strictly, the registered stop rule ("if P0
fails: stop") was triggered. I am overriding it by this amendment only because the failure is a diagnosed smoke-design
error on a non-cohort rule, found before any ant pilot data. If a reviewer prefers the strict reading, the Rev5 pilot
results below should be treated as void. The amendment is committed and pushed alone, and the script change follows in its own commit.

## Revision 5 results (excluded ant pilot; appended after registration `78f7f9e` and amendment A1 `b1a0713`)

**Timeline (NZDT, +13:00).** Drafted 08:53–08:55. Registration `78f7f9e` committed at 08:55:20 and pushed at 08:55:24. CI runs:
push 45475316274, 45475316304, 45475316307, 45475316383 and PR 45475363177, 45475363254, 45475363287, 45475363989, 45475364072, 45475364115 (Rust correctness on both events and Portable GPU on the PR were cancelled when the next push superseded them; the rest succeeded). Scripts
`743beba` at 08:57:45. P0 attempt 1 ran 08:58–09:00 (P0c FAIL). Amendment A1 `b1a0713` at 09:01:59. CI for A1: push 45476479411, 45476479491, 45476479495, 45476479500;
PR 45476492135, 45476492163, 45476492197, 45476492289, 45476492319, 45476493313. Most of these were cancelled when the next push superseded them. The CI on the final head is listed in the PR description. Script fix `60ef444`. P0 attempt 2 ran 09:02:44–09:04:56 (PASS) and was committed in `e45f7a8`.
**First and only pilot execution: 09:05:10–09:05:30** at `e45f7a8` (`scripts/run_rev5.sh`). The pilot was not rerun.
The binary was built at `743beba` into a fresh `CARGO_TARGET_DIR` (build exit 0, sha256 `53c52266…54b1f`, rustc 1.100.0). No Rust source
changed between `743beba` and `e45f7a8`. Provenance (script sha256s, `git status --porcelain` including ignored files under this folder, output
hashes) is in `results/provenance.txt`. About 1.5 CPU-minutes for the pilot (16 specs, 3–6 s each). The session total was about 15 CPU-minutes, mostly cargo test and the P0b rerun.

### Gates

| gate | result |
|---|---|
| P0a | **PASS**: `cargo test --release --locked`, 227 passed, 0 failed (`results/rev5_cargo_test.txt`) |
| P0b | **PASS**: Rev4 calibration windows/hist/fhist/dhist, the rescored Rev4 G1, and `rev3_analysis.txt`/`rev4_analysis.txt` are all byte-identical (`results/rev5_p0.txt`) |
| P0c as registered (grid 512) | **FAIL**: `RL@7` escapes the board, which breaks `--check`'s window-count convention (A1; `results/rev5_p0_attempt1*.txt`) |
| P0c under A1 (grid 8192) | **PASS**: smoke `--check --dhist` exits 0, and all three mutants panic |
| P1 | **PASS**: 16/16 specs completed under `--check`, none escaped |

### Per-rule readout (frozen rules; `results/rev5_analysis.{txt,json}`)

| rule | Score_tw retained | Score_tw(L) vs (L²) | verdict | β retained | β median | β call (coverage) | reading |
|---|---|---|---|---|---|---|---|
| RLLR | 23/36 (13 n_eff < 30) | 0.0775 vs 0.0679 | inconclusive | 1/36 (35 not fittable) | 1.74 | uninformative (0.046) | **UNREAD** (Score_tw inconclusive) |
| RLLRL | 36/36 | 0.0911 vs 0.0419 | **D** | 24/36 | **1.932** (1.78–2.03; seed SD 0.012) | **area** (0.25) | **AREA-FILLING** |
| RLLLRR | 0/36 (all n_eff < 30) | — | uninformative | 0/36 | — | uninformative | **UNREAD** |
| RLLLLRLL | 1/36 (33 n_eff < 30, 2 censored > 0.20) | — | uninformative | 0/36 | — | uninformative | **UNREAD** |

**Overall (frozen statement): 1 AREA-FILLING, 0 LINE-LIKE, 0 DISAGREE, 3 UNREAD. That is ≥ 2 UNREAD, so the pilot is
uninformative for ants at this horizon.** The design must be revised before any confirmation. No confirmation was run, and none is
justified by this result.

Flags and report-only items: RLLRL is neither L-range-fragile (L ≤ 50.7 gives D, 28 windows, and area, β 1.943, 16 windows) nor
seed-heterogeneous (all 4 seeds give D and area). Its shallow (d ≤ 3) time share is 0.023, and γ (report-only) is 0.144. RLLR's per-seed Score_tw verdicts are
D, inconclusive, D, inconclusive. Its L ≤ 50.7 subset gives D on 7 windows, but β is still uninformative, so it stays UNREAD either way.
No rule had a censoring-fragile verdict. The largest censored mass share in any retained window was 0.048.

Against the registered (ungated) guesses: Score_tw D per rule (~65%) held for 1 of 4. β area (~60%) held for 1 of 4, and the other 3
were not readable at all. "≥ 2 UNREAD" was my lowest-probability outcome (~10%), and it is what happened. The shallow-share guess (0.2–0.6) was wrong
for RLLRL (0.023), the only rule where it was measured. I did not anticipate the failure mode below.

### Why three rules are unread (post hoc, descriptive; `scripts/diag_rev5.py` → `results/rev5_diag.txt`)

Nothing here changes a reading.

> **Superseded in part (2026-11-26): the "handful of giant excursions … about as long as the territory", "middle depths are empty" and "bimodal" wording below is not specific to ants.** The Rev4 walker calibrators show
> some of the same features (IDLA, Eden). Read the corrected account in "Review fixes (2026-11-26)" at the end of this file. The original wording is kept as written at `cfb8903`.
- **Time is concentrated in a handful of giant excursions.** Per window, n_eff = (Στ)²/Στ² has a median of 34 (RLLR), 12 (RLLLRR)
  and 10 (RLLLLRLL), against the frozen floor of 30. RLLRL's median is 115. Excursions longer than L² carry a median 91–97% of completed off-boundary time
  in the three unread rules (72% in RLLRL). The longest completed excursion per window is a median 17–62 L² (3–17% of the window
  length), or a median 0.66–3.9 times the window-end area A (RLLRL lowest, RLLLLRLL highest). An interior sojourn lasting about as long as the
territory's area echoes the rotor's Rev3 cliff at τ ≈ 0.15–0.3 A, but it is longer.
- **The middle depths are empty.** Per window, the median number of d-bins in [4, ⌊L⌋] with ≥ 20 excursions is 0 for the three
  unread rules (13 for RLLRL). There are only ~50–80 completed excursions per window with 4 ≤ d ≤ L, while the deepest reach d ≈ 2L
  (the territory centre). The excursion population looks bimodal: many shallow boundary returns and a few long, deep sojourns.
  The calibrators did not look like this, so the filters that protected their readouts (n_eff ≥ 30, ≥ 4 populated bins) bind on ants.
- This is a property of these ant trajectories *as seen by these filters* at 2^15–2^24 steps. It is not a reading of area vs line. It is
  also not a dead end. More seeds would add windows but not raise per-window n_eff. Longer windows only help if n_eff grows with
  window length, which is unknown.

### What this does and does not show

- **Shows:** both instruments reproduce their calibration exactly at current main. On one development rule (RLLRL), the
  readouts agree on area-filling: Score_tw D and β 1.93, stable across seeds and within the calibrated L range. On the other three, the frozen
  retention leaves too little to read.
- **Does not show:** anything about diffusion vs sweeps; any family-level or asymptotic statement; anything about the reserved
  rules. The RLLRL reading is an excluded development observation and not evidence.

### Retain / revise / stop (Revision 5)

**Stop this pilot; revise before any confirmation.** Do not loosen n_eff, bin counts or the L floor on these data. Any change
must be registered and recalibrated on walkers, plus a synthetic law with the ants' bimodal shape ("many shallow returns + rare
area-sized sojourns"), before ant data are read again. Candidate next questions are in `notes/open-questions-hypotheses.md` (2026-11-25).
No pruning signature is warranted: this is an uninformative pilot, not a well-controlled negative result.

### Review fixes (2026-11-26; post hoc and clarifications; nothing here changes a registered reading or the outcome)

Applied after the automated review of PR #42 at `cfb8903`. The registered Rev5 text above is untouched. No new ant run, no new
revision, no confirmation, and the reserved specs and seeds are untouched.

**R1. Post hoc control: the same diagnostic on the Rev4 calibration walkers (review S1).** `scripts/diag_rev5.py --res scratch/rev5_selftest`
(after `scripts/selftest_rev5.sh` relabels the Rev4 walker data as fake ant specs: eden→RLLR, bal→RLLRL, rotor→RLLLRR, idla→RLLLLRLL)
writes `results/rev5_diag_calibrators.txt`. Medians per window over band windows k = 16..24:

| | n_eff | time share with τ > L² | populated d-bins in [4, L] | longest τ / A | longest τ / window |
|---|---|---|---|---|---|
| Eden | 379 | 0.68 | 14 | 1.02 | 0.012 |
| IDLA | 545 | 0.97 | 2.5 | 1.29 | 0.006 |
| rotor | 81 | 0.78 | 9.5 | 0.29 | 0.030 |
| bal | 7750 | 0 | 13 | 0.015 | 0.0002 |
| **ants, 3 unread (RLLR / RLLLRR / RLLLLRLL)** | **34 / 12 / 10** | 0.91 / 0.97 / 0.96 | **0 / 0 / 0** | 0.98 / 3.4 / 3.9 | **0.070 / 0.141 / 0.172** |
| ant, readable (RLLRL) | 115 | 0.72 | 13 | 0.66 | 0.032 |

Corrected reading: Eden and IDLA also have a few excursions of order A (longest τ/A 1.0–1.3), and IDLA also has almost no populated mid-depth
bins (2.5) and puts 97% of its time in τ > L² excursions. So "excursions about as long as the territory" and "empty intermediate depths" do not
separate ants from the calibrators. **What does differ is (i) a low n_eff (10–34 for the three unread rules, against 81–7750 for the walkers) and (ii) the largest
excursion being 7–17% of the whole window for the three unread rules (rotor 3%, Eden 1.2%, IDLA 0.6%): a few sojourns hold a large share of
*elapsed time*.** RLLRL sits next to the rotor on both (115; 3.2% vs 3.0%), which is consistent with it being readable. IDLA is the calibrator that also
fails the bin filter, and it was already UNREAD in the self-test ("β covers little of the time"); its n_eff is high, so n_eff and the bin filter are separate bottlenecks.
This is a descriptive comparison of 3 ant rules × 4 seeds (excluded development rules) with 4 walker kinds. It explains no mechanism.

**R2. "Bimodal" is not established (review S3).** `results/rev5_diag.txt` now ends with a per-log-band density (post hoc): the median over windows of the
share of completed excursions, and of completed time, in bands of d/L and of τ/L². In the three unread ant rules 98–99% of excursions are shallow
(d < L/16) and 87–94% of the completed time is in d ∈ [L, 2L). The count share per octave of d/L falls to 0–0.3% in the middle bands and is
0.3–0.4% in [L, 2L): at most a weak upturn, with no clear dip (RLLR: 0.001, 0.000, 0.004 for [¼,½), [½,1), [1,2); RLLLRR: 0.003, 0.002, 0.004;
RLLLLRLL: 0.003, 0.002, 0.003; counts there are tens of excursions per window). RLLRL falls monotonically. **IDLA shows a far stronger dip and
upturn (0.062, 0.036, 0.447)**, with 96% of its time in [L, 2L), so a two-population shape is not specific to ants either. Wording from now on: the
ant excursion population is **heavy-tailed, possibly bimodal**; a bimodal synthetic law is one option for a next gate, not a finding.

**R3. Selection bias from the n_eff floor (review S4).** The registered floor n_eff ≥ 30 keeps exactly the windows *without* the largest sojourns. RLLR's inconclusive
Score_tw (0.0775 vs 0.0679) is computed on the 23/36 windows that look most like the calibrators, and RLLRL's AREA-FILLING reading has the same issue at lower
strength (all 36 retained, but the filter is not neutral). Read both with that in mind. A registrable prediction for open question (b): if
τ has a truncated power-law tail P(τ > x) ~ x^(−1/2) cut off at ≈ A ∝ L², then n_eff grows roughly like L (per window,
so about like t^(1/3)); against the "n_eff stays O(10)" alternative. This is a prediction for a future registration, not a registered one.

**R4. β retention has no n_eff filter (review M9).** In the registration's Readouts item 2, "as above but L ≥ 12" means the Score_tw retention *without* the n_eff ≥ 30 filter and with the L floor raised
to 12: the code follows `analyse_rev4.py` unchanged. The β retained counts above (1/36, 24/36, 0/36, 0/36) apply no n_eff filter.

**R5. Tie-break of the outcome statements (review M8).** `analyse_rev5.py:overall()` tests "≥ 2 UNREAD" before "≥ 1 DISAGREE". The registration lists the statements
without a precedence; this precedence was recorded after the data. It does not matter here (0 DISAGREE), so the outcome is unaffected. A future registration should state the precedence in advance.

**R6. Timeline corrections (review S6, Q1).** The header "Drafted 2026-11-25 08:53–09:20" in the registration is **wrong**: 09:20 was written ahead of the clock. The actual
drafting window ended with the commit `78f7f9e` at 08:55:20 +1300. See the 09:02 deviation entry in `NOTEBOOK.md`, which corrected it. The 09:10 NOTEBOOK entries were also stamped ahead of
the clock (written about 09:07–09:08, committed `2a5966a` 09:08:52; corrected by the 09:09 entry). These stamps are left in place because the record is append-only. Were `analyse_rev5.py`
and the run/P0/self-test scripts drafted before `78f7f9e`? **Git cannot tell.** The registration section says they were written after it, and `743beba` was committed 2 min 25 s after `78f7f9e`
(210-line analysis script plus self-test). The 09:02 entry records that the self-test on relabelled Rev4 walker data ran before `743beba`, so `analyse_rev5.py` existed before that commit.
There is no file or reflog evidence for any earlier draft. What the record does support: no Rev5 ant data existed before the pilot ran at 09:05:10, so nothing was run on ant data before the registration.
Whether a draft of the scripts existed before `78f7f9e` is unknown, and the README's "written after" statement should be read as "committed after".

**R7. The instrument fix for `--check` on escaping runs (review S7).** A1 changed the smoke board, not the instrument. `examples/boundary_excursions.rs` now compares only completed windows when a run
escapes: the instrument may hold exactly one extra trailing (partial escape) window, and a non-escaping run must have equal counts. `tests/boundary_excursions_escape.rs` adds
`RL@7` on a 512 board (escapes in k = 14), which panicked with `window count` before the fix and passes now, and a non-escaping control. Output files are unaffected: `scripts/repro_rev5_review.sh` →
`results/rev5_review_repro.txt` (run on the working tree that became `d73616d`; `git` in its header is the parent `cfb8903`) reruns the Rev5 pilot and the Rev3 and Rev4 calibrations with the fixed instrument and compares byte for byte (see that log for the result).
The `--check` logic is not part of any output file, so the pilot data and readouts are the same as at `cfb8903`.

**R8. Toolchain note (review M12).** The P0 and pilot runs used rustc 1.100.0 (binary sha256 `53c52266…`) while CI pins 1.98.1; the reviewer's 1.97.0 rebuild also reproduced
all outputs byte for byte, and `results/rev5_review_repro.txt` records the toolchain of the review-fix rerun.

**R9. Open (not done).** Reviewer's question whether the longest excursions are highway transients or trapped loops: not checked. It needs a new instrument mode that records the position and time of the
longest excursion per window, so it is not a cheap post hoc check on existing outputs. Listed as open. The reviewer's alternative for the next revision, a variance-robust statistic (a median-of-windows collapse
without an n_eff floor, gated on a planted heavy-tailed law), is recorded as an option beside the bimodal synthetic gate; neither is registered, and no Rev6 or new gate has been started.

### Review fixes, second round (2026-11-27; post hoc and clarifications; nothing here changes a registered reading or the outcome)

Applied after the incremental automated review of PR #42 at `d66c060`. The registered Rev5 text and the 2026-11-26 section above are not edited; the corrections below
supersede the parts they name. No new ant run, no new observable, no new revision, no confirmation; reserved specs and seeds untouched.

**R10. IDLA's restarts confound the R1/R2 comparison (review S1, second round).** `idla` launches every particle from the origin, about L deep, so its deep population,
its 97% time share in τ > L² and its [L, 2L) upturn are built in. `scripts/calib_idlar_rev5.sh` relabels the committed Rev4 data with `idlar` (restart-launched
excursions dropped) in the RLLLLRLL slot and runs the same diagnostic → `results/rev5_diag_calibrators_idlar.txt` (post hoc; eden/bal/rotor sections duplicate R1). Medians per window, k = 16..24:

| | n_eff | windows n_eff ≥ 30 | time share with τ > L² | populated d-bins in [4, L] | longest τ / A | longest τ / window |
|---|---|---|---|---|---|---|
| idlar | 50.4 | 32/36 | 0.70 | 2.5 | 0.80 | 0.0044 |

d/L count shares for idlar, bands [1/16,1/8) … [1,2): 0.379, 0.174, 0.110, 0.063, 0.039, a monotone fall with no upturn; its time share in [L, 2L) is 0.634 (idla 0.959).
Restated reading, replacing the IDLA parts of R1 and R2:
- **Withdrawn:** "IDLA shows a far stronger dip and upturn … so a two-population shape is not specific to ants either" (R2). That shape in IDLA is a restart artefact.
  Among restart-free walkers, Eden, the rotor and idlar fall monotonically in d/L and `bal` rises monotonically; none has a dip followed by an upturn.
  So the ants' weak upturn in [L, 2L) (count share 0.003–0.004 against 0.000–0.003 in the two bands below, tens of excursions per window) is **not matched by any
  restart-free walker**, and whether it is real is open in both directions (no per-seed breakdown or bootstrap has been done; see R16). Wording stays "heavy-tailed, possibly bimodal".
- **Still stands:** "excursions about as long as the territory" is not ant-specific: Eden, which has no restarts, has a median longest τ of 1.02 A, and idlar 0.80 A.
- **Still stands, with a caveat:** sparse mid-depth bins are not ant-specific. idlar also has a median of 2.5 populated d-bins (min 0, max 12), and dropping restarts does not change IDLA's
  count of excursions with 4 ≤ d ≤ L (median 160 in both), so this is not only a restart artefact; but it rests on one walker kind.
- **The clean separator is longest τ / window:** unread ants 0.070–0.172; every walker ≤ 0.030 (rotor), idlar 0.0044.
- **n_eff separates less cleanly than R1 said:** idlar's median is 50.4 with 4/36 windows below the floor, against RLLR's 34 (23/36 retained). The walker range is 50–7750, not 81–7750.
  This weakens the case that n_eff alone is the bottleneck. Longest τ / window is a candidate statistic for a future registration; it is not registered.

**R11. NOTEBOOK stamps (review Minor 2).** The 2026-11-26 "Session start" intent entry is stamped 08:59, but the repro run it scopes started at 08:54:56 and `d73616d` was committed at 08:58:36,
so the entry was written after the work. A correction is appended to `NOTEBOOK.md`; this session's intent entry was written before the work began.

**R12. `scripts/repro_rev5_review.sh` no longer dirties the tree (review Minor 3).** The log now goes to `scratch/rev5_review/rev5_review_repro.txt` unless `OUT=` is set, and the header records the number
of modified tracked paths and a sha256 of `git diff HEAD`. The script states that the committed `results/rev5_review_repro.txt` came from a dirty tree at `cfb8903` (R7). The committed log is unchanged.
Rerun 2026-11-27 with the edited script (rustc 1.100.0, RAYON_NUM_THREADS=2, incremental `--release --locked` build of the example, binary sha256 `00367c34…`): see the NOTEBOOK entry for the result.

**R13. Pinned links (review Minor 4).** The homepage "Revision 5 protocol and results" link pinned `2a5966a` (before the corrections) and the blog post's `commit` field named `a375e94`. Following the repo's convention
(the full revision containing the evidence, pinned), both now point to the commit that adds this section and `rev5_diag_calibrators_idlar.txt`; the homepage link targets the review-fix section.

**R14. "At current main" (review Minor 5).** The "What this does and does not show" bullet above and the notebook cell say the instruments reproduce their calibration "at current main". They were run on the
PR branch `exp/excursion-pilot-scoretw-beta` (pilot at `743beba`; review reruns on the working trees of `d73616d` and of this round), not on main. The notebook cell is corrected; the README bullet is left as written.

**R15. Wording (review Minor 6, Minor 7).** R2's "98–99% of excursions have d < L/16" should read **97.6–98.8%** (RLLR 0.988, RLLLRR 0.981, RLLLLRLL 0.976). The blog post's "RLLR's depth bins are nearly empty"
is changed to all three unread rules (median 0 populated d-bins; β unfittable for all three). `diag_rev5.py` now says in its docstring that each instrument bin is assigned wholly to the band of its
geometric midpoint, so band shares are approximate at band edges (no output changes; `rev5_diag.txt` and `rev5_diag_calibrators.txt` reproduce byte for byte).

**R16. Open (not done).** (a) Reviewer's question whether the ants' [L, 2L) upturn is distinguishable from a monotone fall: a per-seed breakdown or a bootstrap over windows of the existing
`rev5_pilot_dhist.csv` would answer it post hoc without new measurements; not done in this bounded round. (b) Whether n_eff or longest τ / window should be registered next: for the user's decision with the
choice of next revision; nothing registered. (c) R9's highway-transient vs trapped-loop question remains open (needs a new instrument mode).

### Review fixes, third round (2026-11-28; clarifications only; nothing here changes a registered reading or the outcome)

**R17. Homepage wording (review should-fix 1).** The homepage card credited Eden with sparse mid-depth bins. Eden has a median of 14 populated d-bins in [4, L] (range 3–24; `rev5_diag_calibrators_idlar.txt`, RLLR slot);
only restart-free IDLA has sparse bins (2.5). The card now says Eden shows excursions of area size and restart-free IDLA also has sparse mid-depth bins, matching R10.

**R18. The shallowest d/L band is structurally empty when L ≤ 16 (review minor 2).** Depth bins are assigned by geometric midpoint (R15), and the d = 1 bin has lo = hi = 1, so it falls in [0, 1/16) only when L > 16.
For windows with L ≤ 16 the first band is empty by construction and d = 1 lands in [1/16, 1/8). In the k = 16..24 band, windows with L < 16 are: eden 16/36, idla and idlar 23/36, bal 16/36, rotor 11/36, mf 9/36;
RLLR, RLLLRR and RLLLLRLL 4/36 each, RLLRL 8/36 (`rev4_calib_windows.csv`, `rev5_pilot_windows.csv`). So idlar's 0.000 in [0, 1/16) is not a walker feature, and comparisons of the shallow bands mix different
integer depths across walkers and windows. "Monotone fall" comparisons in R2 and R10 are fair from [1/16, 1/8) onwards. R10's reading is unchanged.

**R19. Longest τ / window is post hoc (review minor 3).** It is the only one of the six diagnostics in `diag_rev5.py` that separates the unread ants from every walker, on 3 excluded rules × 4 seeds against one realisation
set per walker, chosen after seeing the data. If a future revision registers it, the registration should predict how it scales with window length (under a truncated P(τ > x) ~ x^-1/2 tail cut near A, the expected
largest share falls as the window grows), so that it is tested rather than re-observed. Nothing is registered.

**R16a, addendum.** The reviewer asks whether a bootstrap over (seed, window) pairs is enough, given that windows within a seed share one growing cluster and are not independent. A per-seed sign test of
"[L, 2L) count share > [½L, L) count share" (4 seeds per rule) is the more honest small-n check, though with 4 seeds it can only be weakly informative. Still not done.

### Review fixes, fourth round (2026-11-30; clarifications only; nothing here changes a registered reading, a result or the outcome)

**R20. Correction to R18's last sentence (review minor 1).** R18 says the "monotone fall" comparisons in R2 and R10 "are fair from [1/16, 1/8) onwards". That is too strong. The same midpoint rule (`diag_rev5.py`, `band`
and `band_profile`) also empties [1/16, 1/8) whenever L < 8: the smallest midpoint is 1 (d = 1 bin), and 1 ≥ L/8, so d = 1 lands in [1/8, 1/4). In k = 16..24, [1/16, 1/8) is empty in **4/36** windows for bal and eden and
**5/36** for idla and idlar, every one of them with L < 8. It is never empty for rotor, mf or the four ants (smallest L in the band: rotor 8.43, mf 10.5, ants 11.2–14.3). No window with L ≥ 8 has the band empty.
Recomputed read-only from `rev4_calib_windows.csv`, `rev4_calib_dhist.csv`, `rev5_pilot_windows.csv` and `rev5_pilot_dhist.csv` with
`uv run --frozen python experiments/active/2026-10-boundary-excursion-durations/scripts/count_r20_windows.py`. That run also reproduces R18's L < 16 counts. These are the reviewer's figures.
R18's last sentence should read: the shallow-band comparisons are **least affected from [1/8, 1/4) onwards**; [1/16, 1/8) is empty in 4/36 windows for bal and eden and 5/36 for idla and idlar, where L < 8.
R18 itself is left as written (append-only). R10's reading is unchanged. `band_profile` counts an empty band as a share of 0 in the median, so those walkers' [1/16, 1/8) medians are, if anything, biased low.
That works against the monotone fall they show from [1/16, 1/8) to [1/8, 1/4), not in its favour.

**R21. A sharper scaling test for longest τ / window (review minor 2; post hoc note for a possible Rev6; NOT registered, NOT run).** R19 asks that a registration predict how longest τ / window scales with window length.
The reviewer offers a test that separates the two readings. (i) **Scale-free:** for an untruncated tail P(τ > x) ~ x^(−1/2), which has an infinite mean, the ratio of the largest term to the sum of n i.i.d. terms tends to a
non-degenerate limit law (Darling 1952). So longest τ / Σ τ, and with it longest τ / window, should stay **flat** across windows (in distribution). (ii) **Cut-dominated:** if the tail is cut off near A ~ t^(2/3), then
longest τ ≲ A and longest τ / window ≲ A / window ~ **window^(−1/3)**, i.e. a factor 2^(−1/3) ≈ 0.79 per doubling, or about 2^(−8/3) ≈ 0.16 across k = 16..24. A fall in longest τ / window can only come from the cut.
A future registration could set these two against each other: a frozen OLS slope of ln(longest τ / window) on ln(window) per rule and seed, with the cut reading at −1/3 and the scale-free reading at 0, and a decision band
fixed in advance and calibrated on a planted truncated and an untruncated x^(−1/2) law (cut at a fixed multiple of A), including windows where the longest excursion is censored at the window edge. Nothing here is
registered or run, and the current data are not read for it. Also recorded under the unnumbered excursion open question in `notes/open-questions-hypotheses.md` (item (e)).

### Review fixes, fifth round (2026-12-02; clarifications only; nothing here changes a registered reading, a result or the outcome)

**R22. Correction to R21's framing (review minor 1; post hoc note for a possible Rev6; NOT registered, NOT run).** R21 says that, by Darling (1952), longest τ / Σ τ "and with it longest τ / window" should stay flat
under an untruncated P(τ > x) ~ x^(−1/2) tail. The second half adds an assumption. Darling's limit is for the largest term over the sum of the completed terms, longest τ / Σ τ. The two ratios differ by a factor,
longest τ / window = (longest τ / Σ τ) × (Σ τ / window), where Σ τ / window is the share of the window spent on completed off-boundary excursions. That share need not be constant across window lengths: it moves with
the number of completed excursions (n_eff) and with the excursion left open at the window edge, which for an infinite-mean tail does not become a negligible part of the window. So a flat longest τ / window is not the
scale-free prediction, and a falling one is not evidence of the cut by itself. A future registration should state the test on **longest τ / Σ τ**: flat in distribution for the scale-free reading, and **longest τ / Σ τ ≲ A / Σ τ**
for the cut-dominated reading (cut near A ~ t^(2/3)). It should report **Σ τ / window** per window as a control, and treat R21's window^(−1/3) figure for longest τ / window as holding only if Σ τ / window is flat. Any frozen
slope (R21's ln–ln regression) would be fitted to ln(longest τ / Σ τ), with the planted truncated and untruncated laws, including edge-censored windows, used to calibrate it on the same quantity. R21 itself is left as
written (append-only). Nothing here is registered or run, and the current data are not read for it. The matching correction is appended to item (e) of the excursion open question in `notes/open-questions-hypotheses.md`.

**R23. Script header (review minor 2).** `scripts/count_r20_windows.py` declared `requires-python = ">=3.11"` in its PEP 723 header; the repo needs 3.12+ (`pyproject.toml`, AGENTS.md). It now says ">=3.12". The script
is pinned nowhere and its output is unchanged. The other scripts in `scripts/` carry the same ">=3.11" header but are left as is: their sha256 are recorded in `results/provenance.txt` and the run logs, and editing them
would orphan those pins. The header is cosmetic; uv runs them on the repo's 3.12+ interpreter.

**R24. Completion attribution is not occupancy (post hoc clarification; NOT registered, NOT run).** R22's algebra is correct, but the instrument attributes the full duration of each completed excursion to its completion window. Therefore Σ τ / window can include time carried in from the left and omit time in an excursion still open at the right. It can exceed one. Actual off-boundary occupancy is interior steps divided by window width. The same caveat applies to interpreting the earlier longest completed duration diagnostic as a share of time spent inside one window. Keep the archived diagnostic, its scope, and the registered Rev5 readings unchanged. Neither ratio supplies a fixed discriminating slope for the actual finite, aged windows: define window endpoints and empty-window handling, specify the competing models, and calibrate under their observation process before any Rev6 registration. No new measurement or confirmation.

## December · Exact duration quartiles and longer runs

## Revision 3 registration, 2026-12-04 19:41 NZDT

**Question.** If one samples an interior step uniformly, does the duration of the excursion containing it grow as the width L = A/P or as L²? A short return consumes few steps. A centre-launched IDLA walk can consume many, yet has no analogue in an ant leaving its boundary. Score the two IDLA launch sites separately.

**Frozen observable.** Keep the evolving step-start boundary, endpoint L, board 8192 and octaves k = 16 through 24. In each window and launch class count every interior step. For runs with an observed interior start and a closing boundary step in the same window, accumulate exact integer duration t with mass t per completion. A known start on the first step in the window qualifies. Treat all remaining mass (including either window edge) as unknown. At q = 0.25, 0.5, 0.75 take the smallest duration reaching fraction q of the completed mass. Bound each quantile of the full step sample by putting all unknown mass first at duration 1 and then at infinity. Require an unescaped trajectory, L >= 4, >= 200 contained completions, unknown share <= 0.10, >= 4 retained windows and a twofold L span per seed. For Eden and both IDLA classes also require fourfold area span and median A/P² >= 0.04 per eligible seed.

**Score.** For p = 1,2, take log2(quantile) minus p log2(L). Within each seed average the absolute difference over all unordered pairs of retained windows and the three quantiles. Average seeds equally, report seed SD. For a conservative censoring check compute the minimum and maximum distance between each pair of quantile intervals, then average identically. A class calls p only if its score upper bound is <= 0.75 times the alternative lower bound, the alternative lower bound is positive, and at least 3/4 seeds individually prefer p by point score; all four seeds must have support. Else report unresolved/insufficient support. This compares two specified scalings; agreement alone does not identify a transport process.

**Synthetic gate first.** Each seed 2026120401–04, widths 8,12,16,24,32,48,64, 20,000 events per width. In blocks of five identical durations draw a short atom of 1 with probability 0.90, otherwise round L^p times a uniform variate on [1,2). Mask every hundredth block's time as unknown. Plant p=1,2 and a neither control with p=1.5 (no preference expected). Stop if any verdict misses. Verify step-weighted quantiles and both edge fragments against hand traces, plus the unchanged walker check and a boundary mutant.

**Fresh walker gate.** Use the same four seed integers in the calibrated walker implementations, one trajectory per walker/seed (Eden, internal DLA, mean-field). Primary calls required: Eden and boundary-launched IDLA quadratic, mean-field linear. Report centre-launched IDLA separately whatever its score or support. It cannot rescue a failed gate. Run with --check throughout. If any gate fails, stop before confirmation and retire this decision rule for these conditions. If all pass, use exactly the original 48 reserved patched specs, same horizon/width/score. For each rule require all eight seeds supported and at least six individually preferring the winning p, with the same aggregate margin. Report each rule including escapes. Require >= 4 of the six rules calling the same p and no opposite calls for a common preference. Otherwise report mixed or unresolved. A passing ant test describes duration scaling over these windows only.

**Preflight and budget.** At 4288cfec43ed8aeba1b1b3b8bd00b677973fcd31 queried all index titles/membership and searched IDLA|Eden|time-weight|step-weight|excursion|ballistic. NR-20261027-reflecting-cup-d-calibrator and NR-20261028-excursion-score-compact-d-calibrators cover earlier instruments. Exclude the cup and duplicate number-weighted tests. Run this new observable on compact controls. No other signature covers it. Reserved spec membership is exactly the existing list; repeat index query for the six rule strings before opening. Compute ceiling two CPU-hours for simulations, at most two simultaneous trajectories, fresh release build. Save per-spec summaries/checkpoints and provenance. No tail selection or changed cutoff after inspection. Scripts and commands will be appended with the run record.


### Revision 3 walker gate, before confirmation (2026-12-04 19:47 +13:00)
Synthetic mixtures returned linear, quadratic and unresolved as registered. Eden and boundary-launched IDLA preferred quadratic scaling and mean-field preferred linear. Centre-launched IDLA independently preferred quadratic. Four fresh seeds in each panel. At 0937f81d the six reserved rule strings plus boundary excursion|time-weight matched only NR-20261028-excursion-score-compact-d-calibrators, scoped to the old score. All seven index predicates reviewed. Decision: run exactly results/reserved_confirmation_specs.txt; excluded specs remain the original pilot list. Results and seed SDs are in results/rev3_calibration.json.

### Manifest correction before ant measurement (2026-12-04 19:48 +13:00)
The first confirmation command aborted at its input assertion before simulating any ant. The original named file contains 12 unique starts across six rules, two per rule. The eight seed values in the original prose are the union. Revision 3 mistakenly called their Cartesian product reserved. Preserve exact membership and the eight-supported-start threshold: run only the 12 listed starts, publish scores and two-start diagnostics, and mark all formal rule calls insufficient. The 36 other combinations are outside the reserved manifest. No common-preference claim can pass. This amendment changes the expected file cardinality only; the eight-start gate stays frozen.

## Revision 3 results, 2026-12-04

The registered time-weighted observable separated the walker controls. At a randomly selected interior step, the excursion containing that step had duration quartiles that aligned better across widths with L² on Eden and boundary-launched IDLA and with L on mean-field. Centre-launched IDLA also favoured L². The synthetic short-return mixtures recovered the two planted laws and left the intermediate power unresolved.

Lower scores mean better agreement across windows (mean absolute log2 differences). Entries below give the four-seed mean and between-seed SD of the point score. The gate compared the conservative censoring bounds, available per seed in the JSON.

| Calibration | L | L² | Gate |
|---|---:|---:|---|
| Eden | 1.260 ± 0.051 | 0.186 ± 0.035 | Quadratic |
| IDLA, boundary launch | 0.836 ± 0.161 | 0.398 ± 0.045 | Quadratic |
| IDLA, centre launch | 0.829 ± 0.016 | 0.143 ± 0.026 | Quadratic, diagnostic |
| Mean-field | 0.063 ± 0.040 | 1.068 ± 0.071 | Linear |

The twelve reserved starts all reached 2^24 without escaping. Each had nine candidate octave windows (k = 16..24). Their inspected two-start diagnostics follow. For RLLLRRLL one start retained four windows but spanned only 1.9864 in L; the required span was 2. The other retained three windows. For RLLLLRRR one start retained only three windows. SDs below describe just two starts.

| Rule | Retained windows per start | L | L² | Two-start diagnostic |
|---|---:|---:|---:|---|
| RLLLLRLR | 5, 8 | 2.618 ± 0.032 | 1.328 ± 0.211 | Quadratic |
| RLLLLRRR | 3, 7 | — | — | Insufficient support |
| RLLLRLRL | 5, 9 | 1.854 ± 0.585 | 1.031 ± 0.520 | Quadratic |
| RLLLRRLL | 4, 3 | — | — | Insufficient support |
| RLLRLLL | 9, 9 | 1.197 ± 0.036 | 0.384 ± 0.070 | Quadratic |
| RLLRLLLL | 9, 9 | 1.134 ± 0.198 | 0.338 ± 0.118 | Quadratic |

**Formal family outcome: unresolved.** Every rule falls short of eight reserved starts. A preference between two candidate scales cannot determine a diffusion coefficient, identify the paths as random walks, establish an asymptotic exponent, or explain cube-root width growth. The four two-start comparisons motivate an independently registered test with adequate starts. The missing support on two rules is part of that design problem. No negative-result signature applies to a missing cohort.

### Reproduction

Freeze d3e31262; instrument 4d538a9d; synthetic and calibration driver 0937f81d; pre-ant manifest correction and confirmation driver 8ba8098d. The evidence commit is 1ed136bec05f8e47fbe83e858f10925a4e65d694. Run from the repository root with the locked environment and a fresh Cargo target. Use the release binary path for the chosen toolchain (append .exe on Windows). The driver sets one Rayon thread, uses the original walker/ant checks on every run, and checkpoints each spec in scratch/rev3. Set a fresh scratch location by using a fresh checkout for an independent replay.

```sh
uv sync --frozen
export CARGO_TARGET_DIR=target/rev3-build
cargo build --release --locked --example boundary_excursions
cargo test --release --locked --example boundary_excursions
exp=experiments/active/2026-10-boundary-excursion-durations
bin="$CARGO_TARGET_DIR/release/examples/boundary_excursions"
uv run --frozen python "$exp/scripts/run_rev3.py" synthetic
uv run --frozen python "$exp/scripts/run_rev3.py" calibration --binary "$bin"
uv run --frozen python "$exp/scripts/run_rev3.py" confirmation --binary "$bin"
```

The two results/rev3_*_recipe.json files give original commands, all input specs, code revision, binary and window-summary SHA-256, machine and toolchain. The CSV tables contain every in-band window, step exposure, missing mass, sample count and weighted quantile bounds. The JSON files give seed-level support and score intervals. Evidence is in [the frozen tables](https://github.com/timClicks/turmite-autoresearch/blob/1ed136bec05f8e47fbe83e858f10925a4e65d694/experiments/active/2026-10-boundary-excursion-durations/results). No classifier or falsification-harness claim was made about an ant's long-time regime.

## Follow-up registration · 2026-12-05 09:59:16 +13:00

### Revision 4 · Eight fresh starts per rule

Frozen before new walker or ant trajectories. Base 94e583551a54b785f75fa6d79f1040a3ba622511. The explicit Cartesian manifest in results/rev4_specs.txt contains exactly six named rules × eight new radius-2 patched starts, seeds 2026120501–08. The seed search in the existing checkout found no matches. The same integers across rules pair their background generation; we make no independent-rules population inference. Exclude every prior pilot, reserved start and all off-manifest ants. No seed substitutions.

**Predictions.** The four previous two-start quadratic readings (RLLLLRLR, RLLLRLRL, RLLRLLL, RLLRLLLL) will each meet the eight-start quadratic criterion. All sixteen new starts on RLLLRRLL and RLLLLRRR will reach the width target; their direction is an open test. Family prediction: at least four of six quadratic calls and no linear call. Both per-rule and family failures are reportable.

**Exposure and horizon.** Use the exact time-weighted quartiles, conservative edge-fragment bounds, within-seed window-pair discrepancy, equal seed weight and 0.75 margin of Revision 3. Retain complete octaves k >= 12 with L=A/P >= 4, >=200 contained completions and unknown mass <=10% of interior exposure. Start every trajectory at horizon 2^26. Target >=4 retained windows spanning at least threefold L within each seed, above the previous twofold minimum. For each start independently, if support is short, replay to 2^28, 2^30, then 2^32, using all eligible windows through its first passing horizon. Extension uses counts, exposure and L alone. Record every attempted horizon, support, exits and exclusions. At the cap, failing the threefold target is insufficient. No lowering it, replacing starts, or extending on the basis of scores. A secondary table at fixed 2^26 uses the same threefold gate to reveal dependence on extension. Support-based selection can still correlate with the duration distribution.

**Board and oracle.** Begin at grid 8192, with --check and the original step-start boundary. On a board exit, rerun the same spec and horizon at 16384, then 32768 if memory allows, one larger-grid job at a time. Record bounded exits and unscoreable trajectories. The older --check path can compare an incomplete escape octave with the probe's completed octaves. Verify any such failure as an actual escape with the unchecked instrument before enlarging; any other oracle discrepancy stops the study. Escape at the maximum grid, a genuine resource limit or the hard horizon stays in the denominator. At most two single-threaded jobs, CPU release build. The hard step ceiling is the 48 ant specs times the sum of the four horizons per attempted board, plus controls. Specs/horizons checkpoint individually.

**Controls before ants.** Repeat the original planted linear, quadratic and intermediate mixtures; require their three frozen verdicts. With the new window/stopping policy rerun Eden, IDLA and mean-field on four disjoint fresh walker seeds 2026120551–54. Eden and boundary-launched IDLA must call quadratic and meet their earlier compactness criteria. Mean-field must call linear. Score centre-launched IDLA descriptively at the horizon chosen by the boundary class. Keep smoke, hand-trace and mutant checks. No ant trajectories until all primary checks pass.

**Decisions.** A formal rule call needs eight supported starts, at least six individually preferring its point score, and its mean upper-bound score <=0.75 times the alternative mean lower bound (strictly positive). Otherwise report unresolved or insufficient support. For the six-rule panel require >=4 same-direction calls and zero opposite; count unresolved/insufficient as neither. Report per-seed width, number of windows, between-seed SD, censoring bounds, and fixed-horizon sensitivity. These are comparisons between two finite-window scalings.

**Pruning index.** At 94e58355 inspected all seven titles and membership predicates; searched all six literal rule strings plus excursion|step-weight|time-weight|width span. Candidates NR-20261027-reflecting-cup-d-calibrator and NR-20261028-excursion-score-compact-d-calibrators cover the former count-weighted score on specific walkers. Neither covers the time-weighted score on these ants. Decision: run all 48, retain the calibration controls, skip the retired reflecting cup. No seed expansion or incidental census.

## Follow-up results · 2026-12-05

**All six rules preferred quadratic scaling of time-weighted excursion duration.** At a uniformly sampled interior step, the duration of the trip containing it has quartiles that aligned more closely across widths after division by L². L is visited area divided by the number of visited boundary cells. All 48 patched starts individually favoured L² by point score. All six rule averages passed the conservative censoring margin.

| Rule (eight starts each) | Usable windows per start | Within-start L span | Linear score ± SD | Quadratic score ± SD | Upper quadratic / lower linear |
|---|---:|---:|---:|---:|---:|
| RLLLLRLR | 7–11 | 8.76–19.74 | 2.742 ± 0.536 | 1.370 ± 0.288 | 0.633 |
| RLLLLRRR | 4–8 | 3.37–12.72 | 2.921 ± 0.936 | 1.776 ± 0.550 | 0.742 |
| RLLLRLRL | 9–13 | 9.83–31.85 | 2.291 ± 0.574 | 1.017 ± 0.249 | 0.540 |
| RLLLRRLL | 5–9 | 7.12–20.28 | 2.756 ± 0.609 | 1.309 ± 0.409 | 0.589 |
| RLLRLLL | 11–14 | 12.84–19.08 | 1.722 ± 0.180 | 0.522 ± 0.132 | 0.401 |
| RLLRLLLL | 11–14 | 8.61–18.76 | 1.453 ± 0.140 | 0.474 ± 0.118 | 0.447 |

The score is the mean absolute difference in log2 scaled duration quartiles between usable octaves. SD measures variation across eight starts. The last column uses the least favourable ratio allowed by the missing-time bounds. The cutoff was 0.750. RLLLLRRR came closest and one start supplied exactly the minimum four windows. All 16 starts on the two previously unsupported rules cleared the threefold span. All 48 reached the target at the shared horizon of 67,108,864 steps on grid 8192, with zero board exits. Fixed-horizon and support-stopped results coincide. Both ends of the observation band and the starts changed from Revision 3, so their individual contributions to improved support remain unknown.

The planted laws, four new seeds per calibration walker, exact accounting hand trace, boundary oracle and deliberate mutant all passed. Eden and boundary-launched IDLA favoured L², mean-field favoured L, and IDLA centre launches also favoured L². All three predictions passed. The six rules were selected. The measurements compare two specified scalings over octaves 12–26 under the retained-window criteria. A quadratic duration scale is compatible with diffusion, repeated loops and other slow paths. Separating them requires spatial measurements such as the depth reached before returning.

![Ratios of quadratic to linear scores with censoring bounds](results/figures/rev4_score_ratios.png)

### Follow-up reproduction

Registration 4300c45c, driver 5fd12b80, passing controls 72888f03, trajectory evidence 1fb03ad340be87a27a5c36ebcf2d9137f1b53cf7. Inputs in results/rev4_specs.txt comprise seeds 2026120501–08 per rule, radius-2 patch. From the repository root with a fresh release target (use .exe on Windows):

```sh
uv sync --frozen
export CARGO_TARGET_DIR=target/rev4-build
cargo build --release --locked --example boundary_excursions
cargo test --release --locked --example boundary_excursions
exp=experiments/active/2026-10-boundary-excursion-durations
bin="$CARGO_TARGET_DIR/release/examples/boundary_excursions"
uv run --frozen python "$exp/scripts/run_rev4.py" controls --binary "$bin"
uv run --frozen python "$exp/scripts/run_rev4.py" ants --binary "$bin"
uv run --frozen python "$exp/scripts/plot_rev4.py"
```

Both rev4_*_recipe.json files give revisions, binary and input hashes, commands, seeds and runtime. The CSVs include the full candidate band. The JSONs give attempts, support, scores and SDs. A clean-checkpoint replay with the same binary reproduced both CSVs, both panel JSONs and the synthetic JSON byte for byte. [Frozen results and recipes](https://github.com/timClicks/turmite-autoresearch/blob/1fb03ad340be87a27a5c36ebcf2d9137f1b53cf7/experiments/active/2026-10-boundary-excursion-durations/results). Empirical signature NR-20261205-excursion-linear-scale applies only to this comparison.

## Depth occupation registration · 2026-12-18 16:00 +13:00 · 5292c22d

Pruning at 5292c22da0f1f7711a4d3f196d6575098a076268. Reviewed all eight titles and predicates. Search with rg -il 'RLLLLRLR|RLLLLRRR|RLLLRLRL|RLLLRRLL|RLLRLLL|RLLRLLLL|rotor|random walk|depth|occupation|excursion' notes/pruning-index/entries found NR-20261205-excursion-linear-scale (same starts, different observable), NR-20261026-wall-vs-memory-no-wall-porous (hybrid), NR-20261027-reflecting-cup-d-calibrator and NR-20261028-excursion-score-compact-d-calibrators (other controls), NR-20261025-kappa-exposure-classes-exposed-edge (different seeds and boundary observable). Run occupation only. No duration refit.

For each results/rev4_specs.txt start replay the radius-2 patch, grid 4096, heading 0, from zero through 2^24 moves. Count interior step starts in [2^23,2^24). Define deep by 4d ≥ A/P, d the cardinal distance to any boundary site. This modest threshold probes escape from the edge layer, not arrival at the centre. A/P stays fixed on a trip. Abort on escape, threshold above 65 or mismatch with rev4 area or perimeter at octave 24.

D counts deep steps and R counts window steps on trips ever deep, including pre-window hits. Resolve a trip still open at the stop if it has hit. Otherwise add its window overlap U only to the upper reach count. Predict that in each rule the eight-start mean of D/(R+U) exceeds 1/2. If mean D/R ≤ 1/2 the prediction fails for that rule, otherwise a straddling interval is unresolved. Require R positive. Report SD across starts and D/interior as context. Reused cohort, descriptive finite test only.

Before ants require exact near/far synthetic counts from depth.md at m=8 (threshold 9), window and censoring checks, and independent direct distance checks on rotor and random walk seed 20261218 through 4096 moves. No inferred scaling exponent.

### Depth results · 18 December 2026

All six rule means cleared 1/2. Each pair of columns is the arithmetic mean and sample SD across the eight starts (2026120501–08), never a pooled time fraction. Lower and upper bounds agree to displayed precision. U peaks at 312 steps. D/interior also exceeds 0.8 on average in every rule, so conditioning on reach alone cannot explain the high shares. This does not imply uniform exploration. A narrow layer may contain little area, and deep loops still count.

```text
rule     lower  sd     upper  sd     D/int  sd
RLLLLRLR 0.9365 0.0222 0.9365 0.0222 0.9278 0.0242
RLLLRLRL 0.9079 0.0186 0.9079 0.0186 0.8933 0.0212
RLLLRRLL 0.9596 0.0104 0.9596 0.0104 0.9545 0.0105
RLLLLRRR 0.9771 0.0038 0.9771 0.0038 0.9758 0.0038
RLLRLLL 0.8715 0.0075 0.8715 0.0075 0.8179 0.0102
RLLRLLLL 0.8628 0.0126 0.8628 0.0126 0.8172 0.0164
```

Registration 9eb92c35, instrument 08aae0d75d99164703519de848214ebdb6d70cda. Input rev4_ants.csv at 1fb03ad3, octave 24 only. Exact Windows PowerShell production command from root (use a fresh target and unused output path for replay):

```powershell
$env:CARGO_TARGET_DIR='target/q36-depth-08aae0d7'; $env:RAYON_NUM_THREADS='4'; $d='experiments/active/2026-10-boundary-excursion-durations/results'; cargo build --release --locked --offline --example boundary_excursion_depth; if ($LASTEXITCODE) {exit 1}; $exe="$env:CARGO_TARGET_DIR/release/examples/boundary_excursion_depth.exe"; Get-FileHash $exe | Format-List; $rows=Get-Content "$d/rev4_ants.csv" | & $exe; if ($LASTEXITCODE) {exit 1}; $rows | Set-Content -Encoding ascii -NoNewline:$false "$d/depth24.csv"; Get-Date -Format o
```

Rust 1.99.1, binary SHA256 2DFE102E7FF4728A6D6791ED7F4DA12780101B36C9B5809CFE23B038B2189D82. Before production, `cargo test --release --locked --offline --example boundary_excursion_depth` passed all three tests. The stop position can resolve a hit or return but contributes no time. Area, boundary count and interior exposure matched all archived rows. Run `node experiments/active/2026-10-boundary-excursion-durations/scripts/depth24.mjs` for the table. Appending the executable path verifies the single-thread replay against the committed CSV modulo CRLF. Both passed with Node 22.19.0.

## Geometry registration · 2026-12-18 16:41:45 +13:00 · 432a93ab

Pruning at 432a93abb4c6db4f4564c3467a2eebb8cd2128a8. Reviewed eight records. rg -il 'RLLLLRLR|RLLLLRRR|RLLLRLRL|RLLLRRLL|RLLRLLL|RLLRLLLL|rotor|random walk|depth|occupation|excursion|uniform|geometry' notes/pruning-index/entries matched NR-20261205-excursion-linear-scale (same panel, different objective), NR-20261026-wall-vs-memory-no-wall-porous (hybrid), NR-20261027-reflecting-cup-d-calibrator and NR-20261028-excursion-score-compact-d-calibrators (other walkers), NR-20261025-kappa-exposure-classes-exposed-edge (other seeds and boundary class). Run the geometry comparison at both thresholds. No refit or exclusion.

Reuse the exact 48 depth24 trajectories, grid and window. For each **interior** step start, average the fraction of current interior sites with d ≥ h. Call that mean G. Compare with observed D/interior = O, including all trips, since conditioning on future reach would select by depth. Measure E = O − G per start. A jagged edge can lower h and leave a large deep region. If available area accounts for most of the spread, I predict the range of six rule means of E at h = ceil(A/(4P)) will be less than half the range of the six means of O. Secondary prediction for a common inset h = 8, independent of perimeter, is positive mean E in every rule. Report means and sample SDs over the eight starts. Neither comparison is a forecast or a test of diffusion.

Before ants, verify incremental depth counts against empty-shell enumeration on rotor and random walk seed 20261218 over 4096 steps, a filled square with known fractions and a hole repair. Check time weighting on unequal durations. Require every old count to match depth24.csv and repeat with a different thread count.

### Geometry results · 18 December 2026

The primary prediction failed. The spread **grew** by 27% at a quarter width. RLLLLRRR spent about 20 percentage points more interior time at depth than its available area would suggest. RLLRLLL tracked available area to within a tenth of a point on average. All six fixed-inset means were positive as predicted, though the two smallest are below one between-start SD. The RLLR pair also have fewer Rs than any other rule in this selected panel. These data cannot distinguish prefix from composition. Neither uniform occupation nor excess occupation diagnoses diffusion.

Each row gives means and sample SDs across seeds 2026120501–08. E uses paired differences. Ratios use unrounded means. All interior step starts in [2^23,2^24) enter, including those on unfinished trips.

```text
quarter    O       SD      G       SD      E       SD
RLLLLRLR 0.92784 0.02423 0.77597 0.00227 0.15187 0.02629
RLLLRLRL 0.89333 0.02119 0.78559 0.00234 0.10774 0.02212
RLLLRRLL 0.95453 0.01051 0.76960 0.00090 0.18493 0.01038
RLLLLRRR 0.97581 0.00379 0.77356 0.00256 0.20224 0.00544
RLLRLLL  0.81789 0.01021 0.81775 0.00117 0.00014 0.01054
RLLRLLLL 0.81720 0.01641 0.81483 0.00325 0.00237 0.01702
O range 0.15861 E range 0.20210 ratio 1.27421 all positive true
eight    O       SD      G       SD      E       SD
RLLLLRLR 0.98520 0.00625 0.92449 0.00402 0.06070 0.00540
RLLLRLRL 0.97567 0.00538 0.92479 0.00328 0.05087 0.00454
RLLLRRLL 0.99194 0.00158 0.92205 0.00332 0.06990 0.00444
RLLLLRRR 0.99223 0.00192 0.86958 0.00218 0.12265 0.00106
RLLRLLL  0.91888 0.00402 0.91731 0.00168 0.00157 0.00450
RLLRLLLL 0.92365 0.00658 0.91962 0.00207 0.00403 0.00774
O range 0.07336 E range 0.12108 ratio 1.65062 all positive true
```

Registration 2c266c68, instrument a6b17b4b4d1901341c1c6a0578188ca299a879a3, Rust 1.99.1. Binary SHA256 E0AE832A9599E2666CA281AEAA0EF2A11C6CE787BF01F2B52E150C446AB068BF. Five preflight tests passed. The depth tracker updates the depth histogram after every insertion and repair. Weight each fraction by time using the unchanged geometry between discoveries. Windows PowerShell recipe from root with fresh target, production commands shown. For verification alone omit the Set-Content line:

```powershell
cargo test --release --locked --offline --example boundary_excursion_depth
$env:CARGO_TARGET_DIR='target/q36-geo-a6b17b4b'
$env:RAYON_NUM_THREADS='4'
$d='experiments/active/2026-10-boundary-excursion-durations/results'
cargo build --release --locked --offline --example boundary_excursion_depth
if ($LASTEXITCODE) {exit 1}
$exe="$env:CARGO_TARGET_DIR/release/examples/boundary_excursion_depth.exe"
Get-FileHash $exe | Format-List
$rows=Get-Content "$d/rev4_ants.csv" | & $exe --geometry
if ($LASTEXITCODE) {exit 1}
$prior=Get-Content "$d/depth24.csv"
if ($rows.Count -ne 49) {throw 'Row count'}
for ($i=0;$i -lt 49;$i++) {if (!$rows[$i].StartsWith($prior[$i]+',')) {throw "Mismatch $i"}}
$rows | Set-Content -Encoding ascii "$d/geometry24.csv"
node experiments/active/2026-10-boundary-excursion-durations/scripts/geometry24.mjs target/q36-geo-a6b17b4b/release/examples/boundary_excursion_depth.exe
```

The final command (Node 22.19.0) recomputes with one thread and verifies all rows modulo line endings. Omit the executable argument to generate the tables directly from committed data. Both checks passed.

## Matched order registration · 2026-12-18 16:45:56 +13:00 · 27c6f49f

Pruning at 27c6f49f100f232cbcc13a565ba6255b8fd64fd0. Rechecked all eight records with rg -il 'RLLR|RLLL|composition|prefix|occupation|depth|geometry|uniform|interior' notes/pruning-index/entries. Matches NR-20261027-reflecting-cup-d-calibrator, NR-20261028-excursion-score-compact-d-calibrators (control walkers), NR-20261026-wall-vs-memory-no-wall-porous (hybrid), NR-20261025-kappa-exposure-classes-exposed-edge (other starts and observable), NR-20261205-excursion-linear-scale (different panel and score). Run matched pairs, no duplicate.

The selected panel confounds a fourth-letter difference with right-turn count. For all 13 four-letter suffixes S where **both** RLLRLS and RLLLRS have cls=blob in experiments/archive/2026-10-census-sweeps/results/census.csv at 27c6f49f, measure E using the same geometry24 definitions and window, radius 2, grid 4096, heading 0. The historical label is a sampling filter only. Use seeds 2026121801–04 on each side, pairing by seed. A common colour patch need not imply common turns. No selection by realised area or escape. Incomplete runs, clamp overflow or missing interior exposure make the full-panel decision inconclusive. First rerun the five instrument tests.

Prediction from the six-rule observation, now tested on different rules. Moving the R one slot later increases quarter-width E in at least 10 of 13 pair means and gives an equal-pair mean increase ≥ 0.05. Both criteria required. At depth eight predict the same positive sign in at least 10 pairs. Report per-pair means and between-seed sample SDs, and SD across pair means. No claim about an isolated fourth letter, unselected rules, or asymptotics.

### Matched order results · 18 December 2026

Both sign predictions failed by one pair. The quarter-width mean cleared 0.05 but there were only nine positive pair means. The four negatives all begin their suffix with LL. This split was spotted after the measurement. These two depth summaries use the same paths. Agreement does not supply a replication.

Differences below subtract RLLRL+S from RLLLR+S. SDs use four paired seed differences per row, then 13 pair means in the final two lines.

```text
S    quarter SD       eight    SD
LLLL -0.06115 0.01490 -0.02380 0.00545
LLLR -0.12150 0.01417 -0.01973 0.01334
LLRL -0.00537 0.01205 -0.00317 0.00633
LLRR -0.00737 0.00700 -0.00894 0.00489
LRLL 0.15876 0.02064 0.05298 0.00610
LRLR 0.03056 0.01373 0.02455 0.00852
LRRL 0.03321 0.02516 0.02117 0.01006
RLLL 0.19453 0.01227 0.08416 0.00895
RLRL 0.20793 0.00907 0.07836 0.00320
RLRR 0.16472 0.01734 0.07563 0.00475
RRLL 0.17933 0.01358 0.04826 0.00685
RRLR 0.14120 0.02220 0.05933 0.00224
RRRR 0.05069 0.03752 0.02239 0.01540
quarter 0.07427 0.10684 positive 9
eight 0.03163 0.03785 positive 9
```

Registration e7c2e58f, instrument 64ab8441a19ecd8c9a8cb804c7f9963026779b3e, Rust 1.99.1 and Node 22.19.0. Five controls passed again. Binary SHA256 625197F5A54D09D338DCA0868B5E6FD89EBAEBB0F8727D5D8E59D03456F0E854. All 104 reached the stop. PowerShell production commands from root, omit Set-Content to preserve existing results.

```powershell
$env:CARGO_TARGET_DIR='target/q36-order-64ab8441'
$env:RAYON_NUM_THREADS='4'
$d='experiments/active/2026-10-boundary-excursion-durations'
cargo build --release --locked --offline --example boundary_excursion_depth
if ($LASTEXITCODE) {exit 1}
$exe="$env:CARGO_TARGET_DIR/release/examples/boundary_excursion_depth.exe"
Get-FileHash $exe | Format-List
$rows=node "$d/scripts/order24.mjs" --specs | & $exe --paired
if ($LASTEXITCODE -or $rows.Count -ne 105) {exit 1}
$rows | Set-Content -Encoding ascii "$d/results/order24.csv"
node "$d/scripts/order24.mjs"
```

## Suffix replication registration · 2026-12-18 16:48:31 +13:00 · dcfee5a4

At dcfee5a4dbc6459615d759765431f8c078acfa76 the nine-record index search rg -il 'RLLR|RLLL|composition|prefix|occupation|depth|geometry|uniform|interior|suffix' notes/pruning-index/entries found the same five IDs as the matched order registration (NR-20261027-reflecting-cup-d-calibrator, NR-20261028-excursion-score-compact-d-calibrators, NR-20261026-wall-vs-memory-no-wall-porous, NR-20261025-kappa-exposure-classes-exposed-edge, NR-20261205-excursion-linear-scale) plus NR-20261218-interior-area-spread. Reviewed predicates. None covers order swaps at length ten. Run.

Keep every matched order setting above except length ten (all 28 eligible five-letter suffixes), seeds 2026121811–14 and the following new prediction. Let Δ be the same paired increase. At quarter width predict at least 6 of 7 LL-starting suffixes give Δ < 0 and at least 16 of 21 others give Δ > 0. Require both and a gap mean(other Δ) − mean(LL Δ) ≥ 0.05. Report eight cells descriptively, plus the other-minus-LL gap within each suffix R-count stratum containing both groups to expose composition confounding. No replacement or further panel. Recheck instrument and stop without a full decision if any run fails.

### Attempt one and instrument revision · 2026-12-18 16:50:24 +13:00 · fc999aed

**Inconclusive.** A required distance exceeded 65 and the run aborted. No results file written. Binary SHA256 F27CEDC32411C15F7362B059210DEA70DA2F0216A51664C99B0560DF1025505A.

```powershell
$env:CARGO_TARGET_DIR='target/q36-ten-fc999aed'
$env:RAYON_NUM_THREADS='4'
$d='experiments/active/2026-10-boundary-excursion-durations'
cargo build --release --locked --offline --example boundary_excursion_depth
if ($LASTEXITCODE) {exit 1}
$exe="$env:CARGO_TARGET_DIR/release/examples/boundary_excursion_depth.exe"
Get-FileHash $exe | Format-List
$rows=node "$d/scripts/order24.mjs" --ten --specs | & $exe --paired
if ($LASTEXITCODE -or $rows.Count -ne 225) {exit 1}
$rows | Set-Content -Encoding ascii "$d/results/ten24.csv"
node "$d/scripts/order24.mjs" --ten
```

At fc999aed15b8562399fe6227dd5ffdb1f7a576ae repeated the nine-entry suffix check adding |clamp. Same six matches (NR-20261027-reflecting-cup-d-calibrator, NR-20261028-excursion-score-compact-d-calibrators, NR-20261026-wall-vs-memory-no-wall-porous, NR-20261025-kappa-exposure-classes-exposed-edge, NR-20261205-excursion-linear-scale, NR-20261218-interior-area-spread). No predicate covers the changed instrument. Reopen this inconclusive run only.

Register a range-only repair before retrying. Use 255 in the occupation instrument, retain 65 for ordinary first-passage callers. Keep all 224 specs, predictions, window, thresholds, support requirements and decision rules from 1f8c6842. First require all five tests plus analytic counts beyond depth 65 on a filled square and reproduce the entire nine-letter table of raw observations. Any further failure leaves the revision inconclusive. The failed attempt remains inconclusive regardless.

### Range repair results · 18 December 2026

**The revised run passed all three quarter-width criteria.** Six of seven LL pair means were negative (required six), 19 of the other 21 positive (required 16), and the other-minus-LL gap was 0.18174 (required 0.05). The gap stayed positive in every overlapping R-count stratum. The stratum with three Rs has only one LL suffix. This is a finite association in a census-selected set, not a universal sign law.

Δ is the paired change in deep time share minus available area share, moving R from position four to five. Rows show mean and sample SD of four matched differences. Group SDs are across pair means. LL means suffix positions one and two, hence rule positions six and seven. Only the quarter-width criterion was scored.

```text
S    quarter SD       eight    SD
LLLLL -0.34869 0.37836 -0.31315 0.49675
LLLRL -0.01447 0.01153 -0.01164 0.00549
LLLRR -0.02065 0.01090 -0.01245 0.00452
LLRLL -0.00825 0.00597 -0.00664 0.00171
LLRLR -0.00684 0.00943 -0.00547 0.00461
LLRRL -0.01218 0.02093 -0.00936 0.00968
LLRRR 0.01125 0.00970 -0.00374 0.00532
LRLLL 0.16745 0.02630 0.05716 0.01022
LRLRL 0.04704 0.00476 0.03318 0.00134
LRLRR -0.00488 0.01168 -0.00236 0.00647
LRRLL 0.05941 0.04877 0.02754 0.01504
LRRLR 0.00910 0.01046 0.00678 0.00566
LRRRL -0.00494 0.00956 -0.00216 0.00363
RLLLL 0.17532 0.01214 0.08364 0.00579
RLLRL 0.19740 0.00542 0.09462 0.00890
RLLRR 0.17325 0.01499 0.08226 0.00498
RLRLL 0.17627 0.01020 0.05964 0.01586
RLRLR 0.16721 0.01788 0.04997 0.01184
RLRRL 0.14871 0.02292 0.07686 0.00488
RLRRR 0.16708 0.02448 0.07812 0.00784
RRLLL 0.17209 0.03418 0.05800 0.00193
RRLLR 0.17592 0.02441 0.05638 0.00325
RRLRL 0.13771 0.02651 0.04537 0.00557
RRLRR 0.15285 0.01549 0.06718 0.00533
RRRLL 0.14315 0.02272 0.06624 0.00687
RRRLR 0.18306 0.01716 0.07883 0.00743
RRRRL 0.15808 0.02373 0.05113 0.01038
RRRRR 0.01585 0.00956 0.01340 0.01096
quarter 0.07919 0.11735 positive 20
eight 0.02569 0.07516 positive 19
quarter LL -0.05712 0.12895 negative 6 other 0.12462 0.07024 positive 19
R all n 7 21 gap 0.18174
R 1 n 2 2 gap 0.18274
R 2 n 3 5 gap 0.14366
R 3 n 1 9 gap 0.09378
eight LL -0.05178 0.11530 negative 7 other 0.05151 0.02894 positive 19
R all n 7 21 gap 0.10329
R 1 n 2 2 gap 0.07954
R 2 n 3 5 gap 0.06369
R 3 n 1 9 gap 0.04589
```

**Post hoc sensitivity.** RLLLRLLLLL@2026121814 had area 8,324,940 after 2^24 moves. None of its 2,107,564 interior starts in the window reached eight cells or a quarter width. Its paired Δ was −0.91611. Removing that matched seed alone gives gap 0.15472. Removing all LLLLL gives 0.13315. Both checks are descriptive. The registered panel includes every start. The trajectory resembles two-visit growth in its aggregate steps per site. No path classification was tested.

Registration 1f8c6842, repair registration 24f2d5ca, instrument 1c4619997b14bfa829725b1d8beebab48ed92993. Rust 1.99.1, Node 22.19.0. Binary SHA256 E9A9EDC442FF609C70EB3847CC884346E17627B4BB1D90B33C49DE52A9576415. Six controls passed and the full nine-letter replay matched before the retry. Windows PowerShell commands from root, omit Set-Content to preserve the committed results. The last line alone regenerates the summaries and sensitivity checks.

```powershell
cargo test --release --locked --offline --example boundary_excursion_depth
$env:CARGO_TARGET_DIR='target/q36-wide-1c461999'
$env:RAYON_NUM_THREADS='4'
$d='experiments/active/2026-10-boundary-excursion-durations'
cargo build --release --locked --offline --example boundary_excursion_depth
if ($LASTEXITCODE) {exit 1}
$exe="$env:CARGO_TARGET_DIR/release/examples/boundary_excursion_depth.exe"
Get-FileHash $exe | Format-List
$check=node "$d/scripts/order24.mjs" --specs | & $exe --paired
if ($LASTEXITCODE -or (($check -join "|") -cne ((Get-Content "$d/results/order24.csv") -join "|"))) {throw 'Replay mismatch'}
Get-Date -Format o
$rows=node "$d/scripts/order24.mjs" --ten --specs | & $exe --paired
if ($LASTEXITCODE -or $rows.Count -ne 225) {exit 1}
$rows | Set-Content -Encoding ascii "$d/results/ten24.csv"
node "$d/scripts/order24.mjs" --ten
```

## Longer trajectories · registration 2026-12-18 16:59:44 +13:00 · aef8a913

At aef8a913239b256daf8edbb9a5cc59cc3bd844cd reviewed all ten index records. rg -il 'RLLLRLLLLL|RLLR|RLLL|depth|geometry|occupation|builder|two-visit|suffix|swap' notes/pruning-index/entries returned NR-20261025-kappa-exposure-classes-exposed-edge (different seeds/observable), NR-20261026-wall-vs-memory-no-wall-porous (hybrids), NR-20261028-excursion-score-compact-d-calibrators (other walkers), NR-20261205-excursion-linear-scale, NR-20261218-interior-area-spread (other cohorts) and NR-20261218-nine-letter-swap (length nine only). Run both longer horizons. No duplicate or reopening.

**A. Persistence of anomalous growth.** Replay both LLLLL-suffix rules RLLLRLLLLL and RLLRLLLLLL, seeds 2026121811–14, radius 2, north, using probe to 2^30. Use 32768 grid for RLLLRLLLLL@2026121814 and 8192 otherwise. Require all octave-24 areas, perimeters and interior counts to match ten24.csv before reading later rows. Retry board exits only on a doubled grid, otherwise incomplete is inconclusive. Predict the anomalous start adds between 0.49 and 0.51 new sites per move in **each** octave 25–30 and its final area is within 1% of half the move count. Predict every other start finishes below 0.05 sites per move (cumulative). Record bounding box and occupancy. These are finite checks of the earlier two-visit resemblance, no regime or exponent fit.

**B. Order persistence.** Repeat the length-ten panel in [2^25,2^26) with the same seeds, swaps, thresholds and weights. This is a continuation, not an independent sample. The exceptional trajectory's quarter-width threshold already approached the 255-cell cap. Bound its E by [−1,1] without a depth replay. Compute the other 223 with the previous instrument (4096 grid, double for escape). If another trajectory exceeds range, bound its E identically and disclose. Keep all 28 pairs and propagate endpoints through paired means and the other-minus-LL contrast. Predict a conservative quarter-width gap above 0.05 and at least 16 of 21 other suffixes positive even at their lower bounds. Report LL signs and the gap excluding LLLLL separately. Check the six instrument controls before measuring, and the same driver's octave-24 mode against committed rows. No changed inclusion based on late outcomes.

### Area results · 2026-12-18 17:04 +13:00

All eight overlap checks passed. The exceptional rate prediction held. The comparison prediction failed on RLLRLLLLLL@2026121811. Its bounding box grew from 402 by 398 at 2^25 to 1652 by 1646 at 2^26. It required the registered 16384 retry. At octave 30 it added 89,471,461 sites in 536,870,912 moves. This is close to one per six. No path classification follows from a ratio. Group SDs below include the exceptional starts.

```text
k area new/move width height fill
24 8324940 0.49883473 2886 2886 0.99951303
25 16699725 0.49917608 4088 4087 0.99952531
26 33457413 0.49941802 5785 5785 0.99973669
27 66984245 0.49958873 8185 8185 0.99985103
28 134054078 0.49970920 11579 11579 0.99985707
29 268216630 0.49979445 16378 16378 0.99991704
30 536574023 0.49985460 23165 23165 0.99991949
spec area area/moves
RLLLRLLLLL@2026121814 536574023 0.49972350
RLLRLLLLLL@2026121811 170484013 0.15877561
RLLLRLLLLL@2026121811 1971835 0.00183641
RLLRLLLLLL@2026121812 1610533 0.00149993
RLLLRLLLLL@2026121812 1970511 0.00183518
RLLRLLLLLL@2026121813 1518315 0.00141404
RLLLRLLLLL@2026121813 2010498 0.00187242
RLLRLLLLLL@2026121814 2606528 0.00242752
RLLLRLLLLL area mean SD 135631716.750000 267294871.476722
RLLRLLLLLL area mean SD 44054847.250000 84287550.502034
```

Instrument 7a587d4e, Rust 1.99.1, Node 22.19.0, PowerShell production commands from root. Probe SHA256 CBD39EDCA2706F3E7E949BE7CC5F548EC247A26FA3B3730DE7ED66D4890240F4, depth SHA256 07B20BE178A4C23F6B58907EC44946E4287ED40B2425DF7047BC6173EC88BDE8. The Node runner uses four Rayon workers and immutable per-batch checkpoints in scratch/long keyed by input and binary. Use a fresh target for a new build.

```powershell
$env:CARGO_TARGET_DIR='target/q36-long-7a587d4e'
cargo build --release --locked --offline --bin probe --example boundary_excursion_depth
if ($LASTEXITCODE) {exit 1}
Get-FileHash "$env:CARGO_TARGET_DIR/release/probe.exe","$env:CARGO_TARGET_DIR/release/examples/boundary_excursion_depth.exe" | Format-List
node experiments/active/2026-10-boundary-excursion-durations/scripts/long.mjs area target/q36-long-7a587d4e/release/probe.exe > experiments/active/2026-10-boundary-excursion-durations/results/area30.log 2>&1; Get-Content experiments/active/2026-10-boundary-excursion-durations/results/area30.log -Tail 10; exit $LASTEXITCODE
node experiments/active/2026-10-boundary-excursion-durations/scripts/long_summary.mjs area
```

### Local visit registration · 2026-12-18 17:05:05 +13:00 · 12e90cd8

Pruning 12e90cd86ffd953db8b81a2d5895f29887ae113b. Ten records reviewed. rg -il 'RLLLRLLLLL|RLLRLLLLLL|two-visit|six-visit|square-ring|filler|visit histogram' notes/pruning-index/entries matched NR-20261025-crawler-window-single-letter (mutants), NR-20261025-kappa-exposure-classes-exposed-edge (different seeds), NR-20261028-wall-vs-memory-bounded-random-fresh-compact (other walkers). Run direct counts.

Selected after the area analysis. On RLLLRLLLLL@2026121814 and RLLRLLLLLL@2026121811, replay the same boards (32768 and 16384), north and radius-2 patch to 2^30. Predict respectively over 99% of visited sites have exactly two and six departures at the end, counting the final arrival as visited and excluding patch colours from counts. Require an independent reference check on tiny cases and exact probe area matches at octaves 24–30. Descriptively locate the first aligned 2^20-step block after 2^25 with new-site fraction above 0.10 for the latter. This brackets a high-growth block, not exact onset.

### Longer depth results · 18 December 2026

Both continuation criteria passed. O and G are defined exactly as at octave 24. All 224 baseline rows matched, then 223 paths ran to 2^26. The one E left unmeasured is RLLLRLLLLL@2026121814. It enters the LLLLL mean with weight 1/4 and the LL group with weight 1/28. Evaluating the full gap at E = −1 and +1 gives sharp bounds using only the range of E. The resulting interval measures missingness, not sampling error. Per-suffix SDs use four paired starts and group SDs use suffix means. SDs involving the missing start describe the two endpoint scenarios only.

```text
E bound -1 suffix mean SD
LLLLL -0.341987 0.585338
LLLRL -0.013070 0.013566
LLLRR -0.020855 0.010210
LLRLL -0.010399 0.012018
LLRLR -0.010725 0.013560
LLRRL -0.003624 0.014391
LLRRR 0.007180 0.007684
LRLLL 0.173579 0.020488
LRLRL 0.021304 0.006194
LRLRR -0.000918 0.013263
LRRLL 0.039766 0.006879
LRRLR 0.009734 0.013786
LRRRL 0.006004 0.005514
RLLLL 0.169649 0.008866
RLLRL 0.187732 0.007143
RLLRR 0.147138 0.018903
RLRLL 0.212832 0.010682
RLRLR 0.148525 0.060059
RLRRL 0.166707 0.008924
RLRRR 0.155707 0.003076
RRLLL 0.197139 0.016039
RRLLR 0.167806 0.011934
RRLRL 0.191138 0.011160
RRLRR 0.164211 0.022063
RRRLL 0.157687 0.028882
RRRLR 0.164811 0.021429
RRRRL 0.186605 0.019509
RRRRR 0.007747 0.029298
LL mean SD -0.056211 0.126314 negative 6
other mean SD 0.127376 0.075523 positive 20
gap 0.183588 excluding LLLLL 0.135959
E bound 1 suffix mean SD
LLLLL 0.158013 0.468056
LL mean SD 0.015217 0.063562 negative 5
other mean SD 0.127376 0.075523 positive 20
gap 0.112159 excluding LLLLL 0.135959
```

The contrast remains 0.135959 without LLLLL. Twenty of the other 21 suffix means are positive. Five LL signs are definitely negative, one positive and one unresolved. These are the original trajectories at a later time. RLLRLLLLLL@2026121811 changes its growth during this very window, so the comparison mixes behaviours.

Use the depth binary built under Area results (7a587d4e, driver 12e90cd8). Six example controls passed before replay.

```powershell
node experiments/active/2026-10-boundary-excursion-durations/scripts/long.mjs depth target/q36-long-7a587d4e/release/examples/boundary_excursion_depth.exe > experiments/active/2026-10-boundary-excursion-durations/results/ten26.log 2>&1; Get-Content experiments/active/2026-10-boundary-excursion-durations/results/ten26.log -Tail 10; exit $LASTEXITCODE
node experiments/active/2026-10-boundary-excursion-durations/scripts/long_summary.mjs depth
node experiments/active/2026-10-boundary-excursion-durations/scripts/long_plot.mjs
```

![Eight area trajectories and the earlier stop](results/figures/area30.svg)

### Direct count results · 18 December 2026

The visit replay matched probe area on both paths at all seven stops. At 2^30 moves RLLLRLLLLL@2026121814 had exactly two departures on 536,097,501 of 536,574,023 sites (99.911%). RLLRLLLLLL@2026121811 had exactly six on 169,602,692 of 170,484,013 (99.483%). Its first flagged block was [52,428,800, 53,477,376). Zero in first_block_start denotes no qualifying block yet. These are two selected trajectories, one per pattern. Neither supplies a between-seed estimate of the frequency of a pattern. The counts support comparison with the two-visit builders and the unexamined RLLRLL table in the [square-ring study](../../archive/2026-10-square-ring-fillers/README.md). They establish neither a permanent regime nor an edge mechanism. No classification claim was attacked.

Instrument 65f22d19, binary SHA256 C7B9C9F0F721C784C9033A40B4F35D064B628737BAAE4D3BE9E6AF4030E40DDF. The first property generator included invalid length-one words. Restricting it to valid lengths 2–10 gave step agreement with reference. PowerShell production commands below write the CSV. For replay use a fresh target and omit Set-Content to retain the archived file.

```powershell
$env:PROPTEST_RNG_SEED='20261019'
cargo test --release --offline --locked --example boundary_excursion_visits
$env:CARGO_TARGET_DIR='target/q36-visits-65f22d19'
$env:PROPTEST_RNG_SEED='20261019'
cargo build --release --offline --locked --example boundary_excursion_visits
if ($LASTEXITCODE) {exit 1}
$exe="$env:CARGO_TARGET_DIR/release/examples/boundary_excursion_visits.exe"
Get-FileHash $exe | Format-List
$data=& $exe
if ($LASTEXITCODE -or $data.Count -ne 15) {throw 'incomplete'}
$d='experiments/active/2026-10-boundary-excursion-durations/results'
$probe=Import-Csv "$d/area30.csv"
foreach ($row in ($data | ConvertFrom-Csv)) {
  $found=@($probe | Where-Object { $_.rule -eq $row.spec -and $_.k -eq $row.k })
  if ($found.Count -ne 1 -or $found[0].area -ne $row.area) {throw 'area mismatch'}
}
$data | Set-Content -Encoding ascii "$d/visits30.csv"
$data
```
