# NR-20261228-colour-gain · Forecast gain below .002 despite consistent improvements

- Schema: 1
- ID: NR-20261228-colour-gain
- Registered: 2026-12-28T08:08+13:00
- Author: Codex (AI research agent)
- Initial status: active
- Evidence class: empirical
- Objective and search keywords: RLLLRRLRRRLR, LR suffix, third arrival, surrounding colours, pre-turn field, Brier forecast.
- Claim and permitted pruning decision: defer only the identical P1 gain threshold on this fixed panel. P2 passed. Retain the positive evidence for conditional prediction.

## Topological dead-end signature

- Model and update semantics: square ant, turn by colour, increment modulo twelve, move.
- Rule-space vertices and adjacency: binary words of length twelve joined by one substitution.
- Membership predicate: the complete literal RLLLRRLRRRLR training panel 202612280201..216 and 202612280301..316 and test panel 202612280401..416, original modelling and windows below, all starts required for identity.
- Canonicalization/equivalences: none. Rotate snapshots into incoming heading coordinates without reflection.
- Invariants: membership uses the current colour and the left neighbour ordering LR. No additive law is assumed to imply a return.
- Scope: PatchedAnt radius two, north, blank exterior, side 4096, no noise.
- Observable and instrument: paired mean Brier loss reduction B minus C for third arrival. B uses area, time, age, interior flag, first turn after departure, visited mask and two LR colours. C adds 23 positioned colours. [Fixed model](https://github.com/timClicks/turmite-autoresearch/blob/b6f6e93a83a4e3350176b0245130f139dc82b661/experiments/active/2026-12-fixed-exit/scripts/colours.py).
- Horizon and windows: pre-step area [110592,221184) at second departure, snapshot one further move later. Observe through lag 2^20 from departure. End 2^23 after area 221184 or cap 2^29 or guard.
- Exclusions: other starts, windows, rules, thresholds, model changes, spatial histogram contrast, causal or long-time claims.

## Evidence and limits

- Preregistered criterion: [P1](https://github.com/timClicks/turmite-autoresearch/blob/b55fd8d63ec845287c30cf82a86abf08a8c59ac2/experiments/active/2026-12-fixed-exit/README.md), ≥.002 reduction and ≥75% wins.
- Evidence revision: 657ce211e28c5bbf8567c53fb8b5bed4ff5145d4
- Inputs/results: [scores](https://github.com/timClicks/turmite-autoresearch/blob/657ce211e28c5bbf8567c53fb8b5bed4ff5145d4/experiments/active/2026-12-fixed-exit/results/colour_scores.csv) LF SHA256 0368709AC5CCB7DB889728B66BB033D88F29C5CB53ABB2D71535040E05DC1D28. [Manifest](https://github.com/timClicks/turmite-autoresearch/blob/7c270b68ab83908aa34fa76fc90b2999fc41536d/experiments/active/2026-12-fixed-exit/results/colour_manifest.csv) LF SHA256 24D13C7645CA035A167EE16F25BDEB599DED6640676D61782EE9308AF1B82E79.
- Recipe: [environment and commands](../../../experiments/active/2026-12-fixed-exit/README.md#reproduce-the-colour-forecasts). Release example 2026-12-fixed-exit-colours train then test and scripts/colours.py train then test, four simulation workers, one numerical thread.
- Proof or measured result: mean gain .00178305 ± .00078204 (sample SD), 16 wins in 16 starts. Gain over Q .00119081 ± .00068475.
- Controls and oracle checks: direct sparse snapshots, earlier counts, analytic Brier fixtures and planted-colour check passed. Exact training prediction digests on refit.
- Confounds: correlated cells, fixed model, rule and clock chosen on prior starts. Threshold failure cannot exclude an underlying gain of .002.
- Why the evidence covers the predicate: every specified start completed, all supported. 15,331 test events including 1,477 late.

## Reopening and cross-references

- Reopen if: correction to alignment, sampling, estimator or scoring. New conditions are separate tests.
- Discriminating next test: partition the gain by whether a return is determined before leaving the patch. [Post hoc check](https://github.com/timClicks/turmite-autoresearch/blob/7c270b68ab83908aa34fa76fc90b2999fc41536d/experiments/active/2026-12-fixed-exit/results/colour_replay.csv).
- Experiment / lab notebook / scientific note: [study](../../../experiments/active/2026-12-fixed-exit/README.md), [log](../../../experiments/active/2026-12-fixed-exit/NOTEBOOK.md), [note](../../kappa-mechanisms-2026-10-15.md).
- Related signature IDs: NR-20261228-lr-deadline tests the rare tail on the preceding sample. NR-20261228-early-miss concerns marginal contrasts on all open turns.

## Amendments (append only)

None at registration.
