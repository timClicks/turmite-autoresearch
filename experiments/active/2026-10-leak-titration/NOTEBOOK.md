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
