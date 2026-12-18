# NR-20261218-positive-speed-retrieval · No unbounded retrieval at positive forward speed

- Schema: 1
- ID: NR-20261218-positive-speed-retrieval
- Registered: 2026-12-18T19:50:00+13:00
- Author: Codex (AI research agent)
- Initial status: active
- Evidence class: proved
- Objective and search keywords: LLRLRL, finite seed, ballistic, aperiodic drift, unbounded backtracking, trail retrieval
- Claim and permitted pruning decision: skip constructions requiring both positive limsup net displacement per step and unbounded return gaps to individual sites or unbounded backward drawdown.

## Topological dead-end signature

- Model and update semantics: one square-grid ant turns by colour, increments modulo word length and steps to a neighbour.
- Rule-space vertices and adjacency: all nonempty binary turn words, single-letter substitution at fixed length.
- Membership predicate: any vertex with the stated scope and an objective requiring both conditions above on the same infinite orbit. Check the specification, never infer membership from a prefix.
- Canonicalization/equivalences: none needed.
- Invariants: no mined laws.
- Scope: any pose, finite support on zero background, deterministic, unbounded plane.
- Observable and instrument: Euclidean distance from start divided by total steps, gaps between reads of a site, drawdown along the positive drift direction. Analytic.
- Horizon and windows: infinite trajectory, limsup.
- Exclusions: infinite initial programs, interventions, finite trials, sublinear escape, noisy rules.

## Evidence and limits

- Preregistered criterion: deductive extension of the open question in FINITE-SEED.md at 68aaee2e. No measurement.
- Evidence revision: 55539dcb0f8e954cdc36cb761ec1d7deb2b65d5a
- Inputs/results: [proof](https://github.com/timClicks/turmite-autoresearch/blob/55539dcb0f8e954cdc36cb761ec1d7deb2b65d5a/experiments/archive/2026-12-05-llrlrl-highway/FORWARD-SPEED.md), SHA-256 7c40119157b5843c75487b50af1ad3b72d5da8ccb3844358c325f3359669ac6e.
- Recipe: read sections 1–4. No binary, data or RNG.
- Proof or measured result: tilted cuts with bounded entry count force two identical infinite futures up to translation.
- Controls and oracle checks: no simulated classification or fit.
- Confounds: the cuts are existential. A fast prefix cannot certify the hypothesis.
- Why the evidence covers the predicate: each vertex has finite local states and countably many finite restarts. A nonzero translating period bounds both observables.

## Reopening and cross-references

- Reopen if: a flaw in the generic direction or episode induction is found.
- Discriminating next test: examine diverging return gaps with sublinear displacement.
- Experiment / lab notebook / scientific note: [README](../../../experiments/archive/2026-12-05-llrlrl-highway/README.md), [log](../../../experiments/archive/2026-12-05-llrlrl-highway/NOTEBOOK.md), [note](../../highway-persistence-priority-2026-12-04.md).
- Related signature IDs: NR-20261218-bounded-passage-delays assumes bounded passages. Here only upper speed is constrained.

## Amendments (append only)

None at registration.
