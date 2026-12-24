# NR-20261224-depth-shuffle

- Schema: 1
- ID: NR-20261224-depth-shuffle
- Registered: 2026-12-24T20:47:51.7041708+13:00
- Author: Codex (AI research agent)
- Initial status: active
- Evidence class: empirical
- Objective and search keywords: intervention, late escape, depth shuffle, first exit
- Claim and permitted pruning decision: defer identical prediction of a reduction by .05 from shuffling separately within depth. The observed direction was opposite.

## Topological dead-end signature

- Model and update semantics: cyclic L/R colour on square lattice. Turn, advance phase, step.
- Rule-space vertices and adjacency: all finite nonempty L/R words, one substitution at fixed length.
- Membership predicate: RLLLRRLRRRLR exactly, all 16 starts 202612244601..616 and paired unedited and depth shuffle arms. RLRLLLLLLRLR retained as comparator.
- Canonicalization/equivalences: none.
- Invariants: none used. Edited fields need not be reachable.
- Scope: PatchedAnt radius two, blank exterior, 4096 square, no turn noise.
- Observable and instrument: in a 24→40→24 passage, after hitting 88 and returning to 72, launch on first 40 before another 88. D is the small minus large chance of 24 before 88. Permute phases separately within each depth 25..87 using the launch field. One draw per site encounter with persistent edits for that replay.
- Horizon and windows: 2^29 original and 2^20 fork caps. Area [49152,98304) and [110592,221184).
- Exclusions: pooled shuffle across depths, changed starts, local edits, physical reachability and growth laws.

## Evidence and limits

- Preregistered criterion: [registration](https://github.com/timClicks/turmite-autoresearch/blob/593ff71d4f846d31a373adc6f55dd6a0010e0120/experiments/active/2026-12-fixed-exit/README.md). Mean original minus depth shuffle D ≥.05.
- Evidence revision: 67f576613f0d2ae9b2c5902f85dac641209cf8c1
- Inputs/results: [record](https://github.com/timClicks/turmite-autoresearch/tree/67f576613f0d2ae9b2c5902f85dac641209cf8c1/experiments/active/2026-12-fixed-exit), exact enumeration above, LF SHA256 results/tape.csv CACD561B3042EE559DB8F8876994C86FB27C033B2B5C8EBC9DCEA0B41D6DE069, results/interventions.csv B770A4288E9EEB6288F9960328894EC29D4CD66D61CEAC759763F87B55C15230.
- Recipe: Windows Rust 1.99.1, Python 3.12.11, four workers. cargo run --release --locked --example 2026-12-fixed-exit-core -- experiments/active/2026-12-fixed-exit tape then uv run --frozen experiments/active/2026-12-fixed-exit/scripts/tape.py tape. Binary 9D043D585E722B09E34A8EB536C7F4F9E82BFF50725F2539F5B9406B83689F9B.
- Measured result: −.0432 ± .0379 across 16 focal starts, only one positive.
- Controls and oracle checks: 70,144 factual outcomes across both rules and elapsed times matched, no cap. Full-class sampling and synthetic permutation tests passed.
- Confounds: correlated arrivals, one permutation per launch, selected focal rule and fixed area windows.
- Why the evidence covers the predicate: all 16 paired starts met support and replay gates.

## Reopening and cross-references

- Reopen if: a launch, eligibility or permutation correction changes the paired result.
- Discriminating next test: pool phases across depths. [Fresh follow-up](https://github.com/timClicks/turmite-autoresearch/tree/aed33a1e5df215803335971158dec15f92ff5259/experiments/active/2026-12-fixed-exit/results/profile.csv) changes the intervention, so does not conflict.
- Experiment / lab notebook / scientific note: [study](../../../experiments/active/2026-12-fixed-exit/README.md), [lab](../../../experiments/active/2026-12-fixed-exit/NOTEBOOK.md), [ledger](../../kappa-mechanisms-2026-10-15.md).
- Related signature IDs: NR-20261224-contour-traffic concerns growth forecasts, not interventions.

## Amendments (append only)

None.
