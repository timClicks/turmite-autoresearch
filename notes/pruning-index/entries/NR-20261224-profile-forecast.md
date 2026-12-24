# NR-20261224-profile-forecast

- Schema: 1
- ID: NR-20261224-profile-forecast
- Registered: 2026-12-24T22:49:57+13:00
- Author: Codex (AI research agent)
- Initial status: active
- Evidence class: empirical
- Objective and search keywords: profile, phase, escape, depth, unedited first exit, Brier score
- Claim and permitted pruning decision: defer only the identical uncalibrated profile forecast P and Q. The joint start count, within-window gain and paired decline error criteria failed.

## Topological dead-end signature

- Model and update semantics: square lattice L/R turn, cyclic phase increment and step forward. Forecasts independently resample the initial phase at each site, preserving subsequent updates.
- Rule-space vertices and adjacency: nonempty binary turn words, one substitution at fixed length.
- Membership predicate: RLLLRRLRRRLR crossed with every seed 202612245101..116 as a single panel. Retain RLRLLLLLLRLR as comparator.
- Canonicalization/equivalences: none.
- Invariants: none used.
- Scope: radius-two PatchedAnt, blank exterior, 4096 square, no steering.
- Observable and instrument: observed 24→40→24 passages, first 40 on the way out from 72 after 88 in each attempt. Actual 24 before 88 scored against four independent replays from the same position, heading and geometry per arm. Exact depth histogram versus whole annulus 25..87. Split-sample correction and within-window centring.
- Horizon and windows: 2^29 steps and 2^20 per replay, [49152,98304) and [110592,221184) by visited area.
- Exclusions: calibrated predictions, other populations, alternative conditioning, other estimators and asymptotic claims.

## Evidence and limits

- Preregistered criterion: [registration](https://github.com/timClicks/turmite-autoresearch/blob/3c0609ac041dcfaa9b4e8023f4006b08f70106c3/experiments/active/2026-12-fixed-exit/README.md). Mean Brier gain ≥.005 with ≥12 positive starts, centred gain ≥.002, mean absolute decline error ≤.055 and below pooling.
- Evidence revision: b1839345b5421d6d60f0a10eaa39cfedbdf7607c
- Inputs/results: [record](https://github.com/timClicks/turmite-autoresearch/tree/b1839345b5421d6d60f0a10eaa39cfedbdf7607c/experiments/active/2026-12-fixed-exit), explicit enumeration above, LF SHA256 results/predict.csv 386DEEF7BD27962660CF11AC6B04CE257A71F87EA82CFEF7082593EE1BCAFA8B and results/prediction.csv 2F6FC9565C0EC2D030E98C9F9D48E2DE064638BB558B7353712176B151C444DF.
- Recipe: Rust 1.99.1, Windows, four workers, locked uv. cargo run --release --locked --example 2026-12-fixed-exit-core -- experiments/active/2026-12-fixed-exit predict then uv run --frozen experiments/active/2026-12-fixed-exit/scripts/predict.py predict. SHA256 8B65AF5C867056C0CACED7039788903CEDB85DAD4B3A0E990AF2904736D1D273.
- Measured result: gain .01330 ± .02707 sample SD, 11/16 positive. Centred .00053 ± .01114. Decline error .06856 ± .07148, below pooling .10213.
- Controls and oracle checks: 9,002 earlier replay sites agreed. No cap or factual mismatch on 68,669 fresh launches. Exact independent noise enumeration and comparator gate passed.
- Confounds: broad area windows, selected rule, limited simulation draws, heterogeneous starts, history shared within each patch.
- Why the evidence covers the predicate: all 16 paired starts supported. Positive average gain precludes a blanket claim of no information.

## Reopening and cross-references

- Reopen if: changes in replay eligibility, alignment or scoring reverse a verdict.
- Discriminating next test: separate the distribution of the current turn from phase conditional on turn, then shrink the forecast toward historical means.
- Experiment / lab notebook / scientific note: [study](../../../experiments/active/2026-12-fixed-exit/README.md), [lab](../../../experiments/active/2026-12-fixed-exit/NOTEBOOK.md), [ledger](../../kappa-mechanisms-2026-10-15.md).
- Related signature IDs: NR-20261224-depth-shuffle concerns edited exits, not predictive loss.

## Amendments (append only)

None.
