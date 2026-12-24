# NR-20261224-fixed-exit-direction

- Schema: 1
- ID: NR-20261224-fixed-exit-direction
- Registered: 2026-12-24T20:12:56+13:00 (prediction, indexed after measurement)
- Author: Codex (AI research agent)
- Initial status: active
- Evidence class: empirical
- Objective and search keywords: first exit, local transport, depth, directional persistence
- Claim and permitted pruning decision: defer identical primary P1 and broad slowing test only. Both missed their panel thresholds.

## Topological dead-end signature

- Model and update semantics: cyclic L/R colours on the square lattice. Turn, increment modulo length, step forward.
- Rule-space vertices and adjacency: finite nonempty binary turn words, single substitution at fixed length.
- Membership predicate: the entire six-word [manifest](https://github.com/timClicks/turmite-autoresearch/blob/c3035e9a9123b7de0ad52b00bb14e3283b064d73/experiments/active/2026-12-fixed-exit/rules.txt) crossed with 202612244101..116, paired within start. Include supported starts by frozen gate.
- Canonicalization/equivalences: none.
- Invariants: none used.
- Scope: PatchedAnt radius 2, otherwise blank, 4096 square, no noise.
- Observable and instrument: examples/2026-12-fixed-exit.rs at a411f85, scripts/analyze.py at d76652f. Nonoverlapping first exits from 48 to 32 or 64 with displacement clock at Manhattan radius 16.
- Horizon and windows: cap 2^28, area [16384,32768) and [65536,131072).
- Exclusions: other centres, seeds, rules, weighting or geometry predictions. No asymptotic exclusion.

## Evidence and limits

- Preregistered criterion: [registration](https://github.com/timClicks/turmite-autoresearch/blob/9200126fb30634e28ca699ef48e281959eaee611/experiments/active/2026-12-fixed-exit/README.md). At least five rules with both raw and standardised time ratios in [0.8,1.25] and inward probability shift within ±0.10. Broad slowing requires both standardised ratios above 1.25 in five rules.
- Evidence revision: c3035e9a9123b7de0ad52b00bb14e3283b064d73
- Inputs/results: [record](https://github.com/timClicks/turmite-autoresearch/tree/c3035e9a9123b7de0ad52b00bb14e3283b064d73/experiments/active/2026-12-fixed-exit). SHA256 LF rules.txt AA92DE9265663BAD55384BA678FE7E1490B2A1408BEE08EA582B8E20453517C4, results/confirm.csv C5AB1A8E7799451CAC2921F445D7D10894001D2A1FBDFFF438DD255E4B3D43F4, results/rules.csv B19A5267B491B8A7BB775184F4982BC16C85EAA0135053C7E0A7D7B6B22F825A.
- Recipe: Windows Rust 1.99.1, uv locked Python 3.12, RAYON_NUM_THREADS=4. cargo run --release --locked --example 2026-12-fixed-exit -- experiments/active/2026-12-fixed-exit confirm then uv run --frozen experiments/active/2026-12-fixed-exit/scripts/analyze.py confirm. Binary SHA256 902CF1DFA5E1E22DA7387196B2DFE021477341490C4E77E85C62131560B8019A.
- Measured result: 90 paired starts across six rules, one P1 win, zero broad slowing wins. Deep probability increases 0.084–0.203 with start SD 0.017–0.088.
- Controls and oracle checks: direct-depth path oracle on ant, rotor and random walk, synthetic mix and slowing, planar walk mean bias +0.50%.
- Confounds: selected rules, shared seed labels, finite starts and contours. A near miss of 0.101 counts against the panel.
- Why the evidence covers the predicate: all 96 completed, all six passed support with 12–16 pairs.

## Reopening and cross-references

- Reopen if: a depth, event, weighting or eligibility correction changes the count.
- Discriminating next test: transfer the change in direction with geometry held fixed per launch on fresh starts.
- Experiment / lab notebook / scientific note: [experiment](../../../experiments/active/2026-12-fixed-exit/README.md), [lab](../../../experiments/active/2026-12-fixed-exit/NOTEBOOK.md), [ledger](../../kappa-mechanisms-2026-10-15.md).
- Related signature IDs: NR-20261224-return-transfer-moving concerns duration thresholds on other starts.

## Amendments (append only)

None.
