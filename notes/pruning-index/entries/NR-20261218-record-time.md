# NR-20261218-record-time · Minimum advance time without a highway

- Schema: 1
- ID: NR-20261218-record-time
- Registered: 2026-12-18T19:59:00+13:00
- Author: Codex (AI research agent)
- Initial status: active
- Evidence class: proved
- Objective and search keywords: sublinear escape, fixed strip, fast aperiodic progress, crossing sequences, record time, LLRLRL
- Claim and permitted pruning decision: skip attempts to realise the inconsistent specifications below, including at zero limiting speed. No census exclusion.

## Topological dead-end signature

- Model and update semantics: one square-grid ant, turn on the colour, increment mod word length, step along new heading.
- Rule-space vertices and adjacency: nonempty binary L/R words. One substitution at fixed length.
- Membership predicate: the specification demands a non-highway reaching arbitrarily high levels in a fixed signed coordinate and either (i) liminf T(N)/(N log* N) = 0 or (ii) bounded transverse range of entries per cut uniformly over N and cuts, with liminf T(N)/(N log N) = 0. Check stated requirements only. A fixed-width strip along a nonperpendicular axis suffices for the range condition.
- Canonicalization/equivalences: none.
- Invariants: none mined.
- Scope: arbitrary pose and finite perturbation of zero on the infinite plane. Autonomous, deterministic.
- Observable and instrument: T(N) is time between first hits of H and H+N for fixed H beyond support and starting coordinate. Entry heights measured through the latter hit. Base-two iterated logarithm to ≤ 1. Analytic only.
- Horizon and windows: unbounded sequence N → ∞.
- Exclusions: finite-prefix target, bounded progress, infinite programs, several heads, noise, other rates. Aperiodic labels chosen outside the ant are irrelevant.

## Evidence and limits

- Preregistered criterion: deductive, no empirical threshold. Initial question at a5d68ed0fa06616933a754ffe1b7be8be2755065.
- Evidence revision: b676d4418bbff3a41f1f5cc3b1938bcf93983a19
- Inputs/results: [PROOF.md §§1–3](https://github.com/timClicks/turmite-autoresearch/blob/b676d4418bbff3a41f1f5cc3b1938bcf93983a19/experiments/active/2026-12-record-speed/PROOF.md) SHA-256 3978b693e2afec60f099c9d8e0fdee803c3f5c66d6f74487eeec6e317bf6af9b (Git bytes).
- Recipe: read §§1–3. No simulation, seed file or RNG.
- Proof or measured result: cheap histories give repeated half-space data unless retreats consume disjoint depth intervals at successive scales. In a strip, equal entry lists reconstruct the right-hand board at the last crossing, forcing a highway.
- Controls and oracle checks: the general one-head binary counter in §4 reaches strip order. Analytic results, no detection or fitting.
- Confounds: enormous thresholds. Repeated entry states alone omit transverse information. Finite speed estimates cannot certify membership.
- Why the evidence covers the predicate: finite alphabet and control, nested blank half-spaces and passive tape hold for every listed word.

## Reopening and cross-references

- Reopen if: a counterexample meets the complete predicate or a flaw appears in the depth charging or last-entry replay.
- Discriminating next test: construct an L/R strip counter at or above the lower time bound.
- Experiment / lab notebook / scientific note: [README](../../../experiments/active/2026-12-record-speed/README.md), [log](../../../experiments/active/2026-12-record-speed/NOTEBOOK.md), [questions](../../open-questions-hypotheses.md).
- Related signature IDs: NR-20261218-positive-speed-retrieval and NR-20261218-bounded-passage-delays exclude positive-speed retrieval and bounded-passage designs. The new rate exclusions also apply to some zero-speed specifications.

## Amendments (append only)

None at registration.
