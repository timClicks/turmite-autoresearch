# NR-20261228-lr-deadline · Two LR waits cross the deadline and suffix gain falls short of half

- Schema: 1
- ID: NR-20261228-lr-deadline
- Registered: 2026-12-28T06:34+13:00
- Author: Codex (AI research agent)
- Initial status: active
- Evidence class: empirical
- Objective and search keywords: RLLLRRLRRRLR, third arrival, early miss, turn forecast, LR suffix.
- Claim and permitted pruning decision: defer only identical S1 and S2 on this holdout.

## Topological dead-end signature

- Model and update semantics: square-grid quarter turn, increment modulo twelve, advance.
- Rule-space vertices and adjacency: length twelve words joined by one substitution.
- Membership predicate: literal RLLLRRLRRRLR, all 16 PatchedAnt radius-two seeds 202612280301..316 on the specified protocol, scored as one panel.
- Canonicalization/equivalences: none.
- Invariants: axis alternation fixes the possible approaches. Direct replay of positions checks each triple.
- Scope: north at origin, otherwise blank outside patch, no noise, side 4096, capped at 2^29.
- Observable and instrument: among cells still awaiting third arrival three moves after second departure, count overdue LLR and RLR and compare suffix and triple Brier gains over the baseline, training solely on 202612280101..116. [Sampler](https://github.com/timClicks/turmite-autoresearch/blob/c4ef29e9dcc6c26464ee75b6e93dce0e60fe9fb8/examples/2026-12-fixed-exit-opportunities.rs).
- Horizon and windows: area [110592,221184) at second departure, 2^23 moves from departure. End 2^23 after reaching area 221184.
- Exclusions: small window, other starts, rules, rotated or mirrored words, other clocks and causal claims.

## Evidence and limits

- Preregistered criterion: [plan](https://github.com/timClicks/turmite-autoresearch/blob/0bc699c0ba60dbbcfc30f00a6e194a058871b260/experiments/active/2026-12-fixed-exit/README.md) zero overdue LR and at least 50% of full gain.
- Evidence revision: c4ef29e9dcc6c26464ee75b6e93dce0e60fe9fb8
- Inputs/results: [suffix_test.csv](https://github.com/timClicks/turmite-autoresearch/blob/c4ef29e9dcc6c26464ee75b6e93dce0e60fe9fb8/experiments/active/2026-12-fixed-exit/results/suffix_test.csv), LF SHA256 41F4BC2381CBF0E04EA8746818B5DB4B4DEC9717CBA1AB26E52918233177F5C9.
- Recipe: [commands](../../../experiments/active/2026-12-fixed-exit/README.md#reproduce-the-turn-forecasts), four workers, training then suffix, scorer scripts/suffix.py.
- Proof or measured result: One of 11760 LLR and one of 4556 RLR overdue. Gain .003715 ± .000909 vs .007458 ± .001815, ratio .498165. Sample SD over starts.
- Controls and oracle checks: sparse property tests, synthetic Brier examples, earlier enrolments and waits reproduced. RLRLLLLLLRLR excluded from this decision.
- Confounds: correlated cells, fixed lag, familiar rules, area and board age coupled. Suffix chosen on earlier starts.
- Why the evidence covers the predicate: all starts finished and cleared every primary support gate.

## Reopening and cross-references

- Reopen if: timing, forecast or sampling bug. New starts or horizons need their own test.
- Discriminating next test: Locate and extend the two exceptional waits directly.
- Experiment / lab notebook / scientific note: [study](../../../experiments/active/2026-12-fixed-exit/README.md), [log](../../../experiments/active/2026-12-fixed-exit/NOTEBOOK.md), [note](../../kappa-mechanisms-2026-10-15.md).
- Related signature IDs: NR-20261228-repeated-misses measures attribution on the training panel. NR-20261228-early-miss covers the preceding holdout.

## Amendments (append only)

None at registration.
