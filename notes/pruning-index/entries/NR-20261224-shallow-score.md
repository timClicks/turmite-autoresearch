# NR-20261224-shallow-score

- Schema: 1
- ID: NR-20261224-shallow-score
- Registered: 2026-12-24T23:03:01.6385492+13:00
- Author: Codex (AI research agent)
- Initial status: active
- Evidence class: empirical
- Objective and search keywords: Brier gain, forecast, shallow turn, escape
- Claim and permitted pruning decision: Defer identical threshold test only. The gain was positive and below criterion.

## Topological dead-end signature

- Model and update semantics: square lattice, L/R turn, cyclic phase increment and step. Independent edits to initial phases, ordinary updates thereafter.
- Rule-space vertices and adjacency: nonempty binary words with one substitution at fixed length.
- Membership predicate: RLLLRRLRRRLR at all seeds 202612245301..316 as one panel, comparator RLRLLLLLLRLR retained.
- Canonicalization/equivalences: none.
- Invariants: none used.
- Scope: radius-two PatchedAnt, blank exterior, 4096 square, no steering.
- Observable and instrument: late 40 after 88 via 72 and 56, hitting 24 before 88. Small minus large probability with equal starts. Frozen linear ridge probabilities based on log area with or without R fractions at 25..32 and 33..40. Equal weights within each window.
- Horizon and windows: 2^29 steps and 2^20 per replay, [49152,98304) and [110592,221184) by visited area.
- Exclusions: other starts, weighting, bands, rules, estimators and natural growth claims.

## Evidence and limits

- Preregistered criterion: [registration](https://github.com/timClicks/turmite-autoresearch/blob/d697c09092fb1b5afd6bd1f758ed661b86016c56/experiments/active/2026-12-fixed-exit/README.md). Brier gain ≥.002 and positive on ≥12 starts.
- Evidence revision: a29b7c7005ac544013cd66969e4b1fc24ddf13de
- Inputs/results: [study](https://github.com/timClicks/turmite-autoresearch/tree/a29b7c7005ac544013cd66969e4b1fc24ddf13de/experiments/active/2026-12-fixed-exit), panel above, LF SHA256 results/weights.csv A42F69408C5C65E061FF4FAE85A90AABA0090064400522550C0B6C4B45D4AC37 and results/joint.csv 9D711D913DC9B0A680E8FFE77219B5439D3EA4198547D951D9E34CE1747C3D90.
- Recipe: Windows, Rust 1.99.1, locked uv, four workers. Use committed training weights (201..216). cargo run --release --locked --example 2026-12-fixed-exit-core -- experiments/active/2026-12-fixed-exit joint then uv run --frozen experiments/active/2026-12-fixed-exit/scripts/joint.py joint. SHA256 2DFDDB169D541687964107AB3FF31F0D5951ED996207310DB684DC3C30904179.
- Measured result: Gain .001873 ± .001628 sample SD, 14/16 positive. The numerical miss does not resolve whether the population gain exceeds .002.
- Controls and oracle checks: Direct features at 8,934 sites, synthetic fit and comparator passed, zero caps.
- Confounds: selected focal rule, shared trajectories, finite draws, broad windows.
- Why the evidence covers the predicate: all sixteen pairs supported on each rule.

## Reopening and cross-references

- Reopen if: a corrected site sampler or weighting changes the decision.
- Discriminating next test: Test whether a model measured at earlier area can transfer before observing the larger window.
- Experiment / lab notebook / scientific note: [study](../../../experiments/active/2026-12-fixed-exit/README.md), [lab](../../../experiments/active/2026-12-fixed-exit/NOTEBOOK.md), [ledger](../../kappa-mechanisms-2026-10-15.md).
- Related signature IDs: NR-20261224-profile-forecast covers the earlier uncalibrated prediction only.

## Amendments (append only)

- 2026-12-25 · evidence a29b7c7 · status: active (defers identical threshold test only) · reason: This is an effect-size miss, not a negative result. The Brier gain was positive (.001873 ± .001628, 14/16 starts) and fell short of the registered .002 threshold. Do not read this entry as evidence that the shallow turn counts carry no information, or as a dead end.
