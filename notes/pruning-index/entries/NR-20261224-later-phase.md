# NR-20261224-later-phase

- Schema: 1
- ID: NR-20261224-later-phase
- Registered: 2026-12-24T23:03:01.6170872+13:00
- Author: Codex (AI research agent)
- Initial status: active
- Evidence class: empirical
- Objective and search keywords: phase, immediate turn, depth, escape, later instructions
- Claim and permitted pruning decision: Defer only the identical prediction of dominant conditional phase contribution.

## Topological dead-end signature

- Model and update semantics: square lattice, L/R turn, cyclic phase increment and step. Independent edits to initial phases, ordinary updates thereafter.
- Rule-space vertices and adjacency: nonempty binary words with one substitution at fixed length.
- Membership predicate: RLLLRRLRRRLR at all seeds 202612245201..216 as one panel, comparator RLRLLLLLLRLR retained.
- Canonicalization/equivalences: none.
- Invariants: none used.
- Scope: radius-two PatchedAnt, blank exterior, 4096 square, no steering.
- Observable and instrument: late 40 after 88 via 72 and 56, hitting 24 before 88. Small minus large probability with equal starts. Four draws per arm, pooled P, eight-cell C, local turn T or local conditional phase H. Midpoint contribution averages H−P and C−T.
- Horizon and windows: 2^29 steps and 2^20 per replay, [49152,98304) and [110592,221184) by visited area.
- Exclusions: other starts, weighting, bands, rules, estimators and natural growth claims.

## Evidence and limits

- Preregistered criterion: [registration](https://github.com/timClicks/turmite-autoresearch/blob/b1839345b5421d6d60f0a10eaa39cfedbdf7607c/experiments/active/2026-12-fixed-exit/README.md). Conditional phase supplies ≥70% of positive C−P and H>T on ≥12 starts.
- Evidence revision: d697c09092fb1b5afd6bd1f758ed661b86016c56
- Inputs/results: [study](https://github.com/timClicks/turmite-autoresearch/tree/d697c09092fb1b5afd6bd1f758ed661b86016c56/experiments/active/2026-12-fixed-exit), panel above, LF SHA256 results/factor.csv 0E9A53CB632C4CB82AD43549D925250FC06284B66644C34606F986AAD2895D76 and results/components.csv 9D3C400623757567C11B91AC9A2D9BFCD0F74CFCCEFB059D75FE7868F72520CC.
- Recipe: Windows, Rust 1.99.1, locked uv, four workers. cargo run --release --locked --example 2026-12-fixed-exit-core -- experiments/active/2026-12-fixed-exit factor then uv run --frozen experiments/active/2026-12-fixed-exit/scripts/predict.py factor. SHA256 910BAAA665F8181DCB5AA2489168463957A91995A35C7546E61C97C2F20F5FB0.
- Measured result: Midpoint .01536 ± .01894 sample SD of .10358, 14.8%. H>T on 0/16.
- Controls and oracle checks: Toy conditional laws, 8,526 historical launch comparisons passed. No caps or fallback. Comparator C−P .00058.
- Confounds: selected focal rule, shared trajectories, finite draws, broad windows.
- Why the evidence covers the predicate: all sixteen pairs supported on each rule.

## Reopening and cross-references

- Reopen if: a corrected site sampler or weighting changes the decision.
- Discriminating next test: Localise the immediate turn contrast to shallow versus deep bins.
- Experiment / lab notebook / scientific note: [study](../../../experiments/active/2026-12-fixed-exit/README.md), [lab](../../../experiments/active/2026-12-fixed-exit/NOTEBOOK.md), [ledger](../../kappa-mechanisms-2026-10-15.md).
- Related signature IDs: NR-20261224-profile-forecast covers the earlier uncalibrated prediction only.

## Amendments (append only)

None.
