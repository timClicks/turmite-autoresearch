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
