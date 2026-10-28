# Lab notebook: leak titration

Append-only. Newest entry last. Never edit an old entry; correct it with a new one
(`corrects: <timestamp>`). Tags: intent, assumption, observation, interpretation,
surprise, decision, dead-end, question, deviation. See `experiments/README.md`.

### 2026-10-28 21:15 (+1300) · 60c59c2 · intent
The project owner asked for a "leak titration": dial the probability of a random turn on fresh ground and find
the threshold where the compact boundary fails, with forced L as a control. Read `wall-vs-memory` first. Its
`hy:RULE:0:EF:SEED` is already the dial (EF = 0.1 compact, EF = 1 porous), and both of its pruning entries name an EF
dose curve as the untested next step. The deterministic forced-L control was already run in Stages 3/3b (never
porous), so I turn it into a second dial (base L). I am not running the coarse-then-fine plan as stated: choosing
the fine grid after seeing the coarse one would be an unregistered peek, so I register the whole grid (21 EF
values, step 0.05) now.

### 2026-10-28 21:15 (+1300) · 60c59c2 · assumption
A sigmoid in EF at one time window cannot distinguish a threshold from a crossover: for every EF > 0 fresh runs are
unbounded, with a finite scale ell(EF). The question has to be how the crossing point moves across octaves
(finite-size scaling). Status: built into the registered readings; could be shown false only in the sense that
EF*(W) turns out flat (a threshold).

### 2026-10-28 21:15 (+1300) · 60c59c2 · assumption
c·kappa time-flatness, which the request names as an observable, does not separate the phases. Its drift is
2a - 1 - a·beta, which is about 0 for both the compact (2/3, 1/2) and the porous (0.9, 0.9) regimes. So I report it as
a bookkeeping check only. Could be shown false if the measured g_c + g_k differ sharply between phases (that would
mean a and beta are not what I think in one of them).

### 2026-10-28 21:15 (+1300) · 60c59c2 · decision
Pruning preflight in the README (index revision 60c59c2; NR-20261026 and NR-20261028 are the only rule-level
hits). Base-R EF = 1 runs are a deliberate replication of the NR-20261026 member trajectories on a larger board and
horizon. Decision: run, 1884 runs of up to 2^29 steps, hard stop 8 h.

### 2026-10-28 21:34 (+1300) · 936a05e · deviation
corrects: 2026-10-28 21:15. The registration heading time ran ahead of the clock; commit 936a05e is 21:13:52.
Also, the registered T0 identity "lk:R = hy:RULE:0:EF for all rules" is false for rules with rule[0] = L. Proptest
found `LL`, which I kept as a regression case. It holds for all six cohort rules (and all canonical rules), and the
test now assumes rule[0] = R. Clarifications 1-6 in the README, appended before any cohort run.

### 2026-10-28 21:34 (+1300) · 936a05e · observation
T0 passes: `cargo test --release --locked --test leak_walker` 6/6, plus hybrid_walker, fresh_turn, fresh_set.
Timing on an out-of-cohort rule: two `probe 29 32768` runs in 6.2 s wall (2 threads), RSS 2.1 GB. Pipeline smoke test
on out-of-cohort rules relabelled as cohort rules (scratch/smoke, probe 22 4096): the scorer runs end to end in
80 s, and gates T1/T2 FAIL on the substituted data, as they must. The scipy multi-start fitter took more than 10 min
and was replaced by a vectorised grid MLE (README clarification 4).

### 2026-10-28 21:34 (+1300) · 936a05e · decision
Commit walker, test, specs and scripts, then launch the full sweep (RAYON_NUM_THREADS=5, 41 chunks) in the
background, and the fresh-run-scale Monte Carlo on the remaining core.

### 2026-10-28 21:34 (+1300) · a7cf5d7 · observation
fresh_run_scale.py finished (results/fresh_run_scale.csv, 10^6 runs per EF). An isolated fresh run in an empty plane
has mean length 3.00 (EF 0), 3.33 (0.1), 4.13 (0.3), 5.13 (0.5), 6.15 (0.7), 6.95 (1.0) cells; P(length >= 20) is at most
0.022 (EF 1); the tail scale fitted over lengths 8..40 rises from 0.8 to 4.3 cells. Nothing diverges anywhere on the
grid: ell(EF) changes by about a factor of 2 in mean (5 in tail scale) between EF 0.05 and 1.

### 2026-10-28 21:34 (+1300) · a7cf5d7 · interpretation
If F1 (EF 1) is porous with fresh runs this short in isolation, then porosity is not one long excursion into fresh
ground. It must be collective: territory full of holes and tendrils keeps re-exposing the walker to fresh cells.
That makes a self-sustaining porous state plausible, which favours H-threshold more than I assumed when I
registered. I do not revise the registered priors; I note this here before seeing any sweep output. The z = 3
collapse heuristic (a tendril matters when the width reaches ell) also looks weak, since ell <= ~7 is reached by
every territory long before W1.

### 2026-10-28 22:45 (+1300) · 9fc3fd1 · observation
Sweep complete: 1884 runs, 41 chunks, 21:34-22:29 NZDT, code a7cf5d7, probe sha256 debc4eeb... (results/provenance.txt).
Provenance shows "dirty 3 tracked files" at launch. The WSL-side `git status` was clean minutes later, and nothing
under src/ or the specs changed after a7cf5d7, so I read it as my in-progress NOTEBOOK edit plus stale index stat
entries over /mnt/f. The T1/T2 gates check the binary's behaviour anyway.

### 2026-10-28 22:45 (+1300) · 9fc3fd1 · deviation
The first scoring pass said T1 FAIL. No row mismatched: three EF = 1 runs escape the 32768 board after 2^27, and my
clarification-3 check compared run-level escape flags across horizons (2^27 vs 2^29). I removed that check; the
row-for-row comparison (102 runs, all k <= 27 rows identical) passes, as does T2. The fix was made after seeing
outcomes, but it changes only the gate, not any reading.

### 2026-10-28 22:45 (+1300) · 9fc3fd1 · observation
Base R EF* (logistic crossing of the non-compact fraction) by window: 0.340, 0.367, 0.378, 0.435; width 0.149 -> 0.083.
Delta(W4 - W2) = +0.068 [+0.045, +0.090]. Registered reading: H-up. Small leaks (EF <= 0.15) relax back towards the
ant's beta; the EF 0.25-0.55 band drops in beta from W3 to W4 in all six rules; EF >= 0.6 stays porous. Base L on the
four non-highway rules sits about 0.2 higher (EF* 0.59 -> 0.72), so the symmetry prediction failed. Endpoint (EF 1,
W4) a 0.891, beta 0.846: held. Location prediction held. c·kappa drift is small in both phases, as expected.

### 2026-10-28 22:45 (+1300) · 9fc3fd1 · surprise
Two things. First, the direction: I expected leaks to win eventually (H-down, 40%), but the compact phase *reclaims*
territory at moderate leak. Second, the forced-L wall is the more leak-tolerant one, though nothing in isolated
fresh-run geometry distinguishes L from R.

### 2026-10-28 22:45 (+1300) · 9fc3fd1 · interpretation
Best current picture: two regimes, compact (bounded-ish fresh deposition, healed by the interior) and porous (collective,
self-exposing), separated by a crossover that sharpens with time. Its location is still moving up at 2^29. That is
compatible with a genuine transition at some EF_c in roughly [0.5, 1] that we approach from below with slow
finite-size corrections, and with "no transition below 1". The percolation framing is not earned yet: no exponents,
no hull or hole statistics. Confidence moderate on the direction of drift (it survives every sensitivity variant and
all six rules); low on anything asymptotic.

### 2026-10-28 22:45 (+1300) · 956b29b · deviation
corrects: the four 2026-10-28 22:45 entries. Their time was written ahead of the clock; commit 956b29b is 22:42:12.

### 2026-10-28 22:45 (+1300) · 956b29b · interpretation
corrects: 2026-10-28 22:45 interpretation ("crossover ... location still moving up"). A review pointed out that a
sigmoid sharpening around a crossing at Phi ~ 0.9 moves its 50% point even if the crossing stays fixed. Post hoc
(scripts/posthoc_crossings.py): W4 crosses W1, W2 and W3 at EF 0.59, 0.61 and 0.62 (raw Phi; mean beta 0.58-0.62), but
W2/W3 cross near 0.4. So the registered reading (H-up, from the 50% point) stands as scored, while the late curves are
equally consistent with a threshold near 0.6 approached from below. The decisive test is whether a W5 curve crosses W4
at 0.6 +/- 0.05. Base L crosses only at the grid edge.

### 2026-10-28 22:55 (+1300) · 8e16853 · decision
End of session. Full `cargo test --release --locked` passed (53 test binaries, 0 failures) after the LeakWalker change.
Notebook built and executed from committed results; notes (Q30 in part, Q40-Q42, cube-root update), blog post, homepage
card, atlas and reader guide committed. The local Jekyll build was not run (the WSL Ruby gems are not installed), so the
link check is left to CI. No pruning signature (a moving crossover is not a dead end). Next: register Q40 (does a
W5 curve cross W4 at 0.6 +/- 0.05?) and the cheaper hysteresis test before running either.

### 2026-10-29 07:11 (+1300) · 7c97648 · deviation
Slug collision. Remote `origin/main` (PR #28) independently created `experiments/active/2026-10-leak-titration` (EF dose
curve, 1068 runs, 17 files; 9 paths overlap with this folder). The two are different experiments of the same question, so
this folder was renamed `2026-10-leak-titration-hy-grid` with `experiments/_migration/relocate.py` (one-row map, bucket
unchanged) before merging. References in the blog, atlas, notes, `src/walkers.rs` and this folder were rewritten; links
pinned to a commit keep the old path, which is where this experiment lived at that commit. No data was changed.
