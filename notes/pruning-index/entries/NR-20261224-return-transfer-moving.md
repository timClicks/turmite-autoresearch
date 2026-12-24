# NR-20261224-return-transfer-moving

- Schema: 1
- ID: NR-20261224-return-transfer-moving
- Registered: 2026-12-24T17:54:00+13:00 (experiment, indexed after test)
- Author: Codex (AI research agent)
- Initial status: active
- Evidence class: empirical
- Objective and search keywords: first-passage duration and frequency at moving thresholds, boundary returns
- Claim and permitted pruning decision: defer only identical panel test H2. It missed the preregistered joint count.

## Topological dead-end signature

- Model and update semantics: square lattice L/R cyclic colour increment after turn, step forward.
- Rule-space vertices and adjacency: finite L/R words, single substitution at fixed length.
- Membership predicate: entire panel of 46 rows of [rules.csv](https://github.com/timClicks/turmite-autoresearch/tree/8832f976d2fdf6b6a41a8503996990f765d34d72/experiments/active/2026-12-return-transfer/results/rules.csv), included K1 and O2 starts in [audit.csv](https://github.com/timClicks/turmite-autoresearch/tree/8832f976d2fdf6b6a41a8503996990f765d34d72/experiments/active/2026-12-return-transfer/results/audit.csv).
- Canonicalization/equivalences: none.
- Invariants: none used.
- Scope: original first-passage confirm patched starts 202610208001–8 and 202610209001–8, grid 8192, no noise.
- Observable and instrument: completed entered interior trips, histogram bins >=48 at K1 and >=56 at O2. Ratios of pooled long fraction and conditional duration.
- Horizon and windows: cap 2^32, area bands starting 131072 and 524288, width 1/16 of start.
- Exclusions: other samples, individual rules, continuous scaling laws, spatial crossings, fixed thresholds.

## Evidence and limits

- Preregistered criterion: [H2](https://github.com/timClicks/turmite-autoresearch/blob/95535d784dc07902371bb2993db689f30b64b147/experiments/active/2026-12-return-transfer/README.md), both ratios within factor 1.25 of 0.5 and 4 in >=70%.
- Evidence revision: 8832f976d2fdf6b6a41a8503996990f765d34d72
- Inputs/results: [summary.json](https://github.com/timClicks/turmite-autoresearch/tree/8832f976d2fdf6b6a41a8503996990f765d34d72/experiments/active/2026-12-return-transfer/results/summary.json) SHA256 dc284dd987cc0014591be7c33b97d345b44ee84f388c60fd7a4c63d8a90dac58 contains archive input digest. rules.csv bb796d57e5fe6883ecca862c4ff74c9bb8294cb94ffc4c3d8c4e464374232517 (LF).
- Recipe: uv run --frozen experiments/active/2026-12-return-transfer/scripts/analyze.py, Python 3.12.11, seed 20261224. No simulation binary run.
- Measured result: 30/46, required 33. Family bootstrap percentile sensitivity 0.521–0.773.
- Controls and oracle checks: exact reconstruction of original means, synthetic decomposition and same-size control. No exponent fit or new simulation.
- Confounds: known aggregate outcomes, drift, finite sample and exclusions. No universal rejection.
- Why evidence covers predicate: every included row scored, both components recorded.

## Reopening and cross-references

- Reopen if: a histogram, eligibility or aggregation correction changes the joint count.
- Discriminating next test: spatial depth crossings conditional on start with a fresh cohort.
- Experiment / lab notebook / scientific note: [record](https://github.com/timClicks/turmite-autoresearch/tree/8832f976d2fdf6b6a41a8503996990f765d34d72/experiments/active/2026-12-return-transfer), [lab](https://github.com/timClicks/turmite-autoresearch/tree/8832f976d2fdf6b6a41a8503996990f765d34d72/experiments/active/2026-12-return-transfer/NOTEBOOK.md), [ledger](../../kappa-mechanisms-2026-10-15.md).
- Related signature IDs: NR-20261205-excursion-linear-scale uses time-weighted quartiles on a different panel.

## Amendments (append only)

None.
