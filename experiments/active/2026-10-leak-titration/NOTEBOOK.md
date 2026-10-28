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
