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
