# NR-20261228-early-miss · Earliest missed turns barely separate long waits

- Schema: 1
- ID: NR-20261228-early-miss
- Registered: 2026-12-28T06:29+13:00
- Author: Codex (AI research agent)
- Initial status: active
- Evidence class: empirical
- Objective and search keywords: RLLLRRLRRRLR, third arrival, early miss, turn forecast, LR suffix.
- Claim and permitted pruning decision: defer only the identical marginal P1 and P2 predictions. P3 passed.

## Topological dead-end signature

- Model and update semantics: square-grid quarter turn, increment modulo twelve, advance.
- Rule-space vertices and adjacency: length twelve words joined by one substitution.
- Membership predicate: literal RLLLRRLRRRLR, all 16 PatchedAnt radius-two seeds 202612280201..216 on the specified protocol, scored as one panel.
- Canonicalization/equivalences: none.
- Invariants: axis alternation fixes the possible approaches. Direct replay of positions checks each triple.
- Scope: north at origin, otherwise blank outside patch, no noise, side 4096, capped at 2^29.
- Observable and instrument: among cells still awaiting third arrival three moves after second departure, compare LLR or RRL with all four other open triples and separately with LRR or RLL. [Sampler](https://github.com/timClicks/turmite-autoresearch/blob/1b10bb20a0a1ad40f603835aeafb0c881ef57945/examples/2026-12-fixed-exit-opportunities.rs).
- Horizon and windows: area [110592,221184) at second departure, 2^23 moves from departure. End 2^23 after reaching area 221184.
- Exclusions: small window, other starts, rules, rotated or mirrored words, other clocks and causal claims.

## Evidence and limits

- Preregistered criterion: [plan](https://github.com/timClicks/turmite-autoresearch/blob/bc065d8fc999001e65031814191abd15a0201951/experiments/active/2026-12-fixed-exit/README.md) at least 10 and 5 percentage points respectively.
- Evidence revision: 1b10bb20a0a1ad40f603835aeafb0c881ef57945
- Inputs/results: [turn_test.csv](https://github.com/timClicks/turmite-autoresearch/blob/1b10bb20a0a1ad40f603835aeafb0c881ef57945/experiments/active/2026-12-fixed-exit/results/turn_test.csv), LF SHA256 F9C6A7669A4C38F075E8640A5BEB076EC366732B2643E108894BD1866864C3B6.
- Recipe: [commands](../../../experiments/active/2026-12-fixed-exit/README.md#reproduce-the-turn-forecasts), four workers, training then test, scorer scripts/turns.py.
- Proof or measured result: H minus other .644 ± .688 points. H minus distance-matched −.222 ± .532 points. Sample SD over starts.
- Controls and oracle checks: sparse property tests, synthetic Brier examples, earlier enrolments and waits reproduced. RLRLLLLLLRLR excluded from this decision.
- Confounds: correlated cells, fixed lag, familiar rules, area and board age coupled. Strong variation within H.
- Why the evidence covers the predicate: all starts finished and cleared every primary support gate.

## Reopening and cross-references

- Reopen if: timing, forecast or sampling bug. New starts or horizons need their own test.
- Discriminating next test: Check the rare LR ending on separate inputs.
- Experiment / lab notebook / scientific note: [study](../../../experiments/active/2026-12-fixed-exit/README.md), [log](../../../experiments/active/2026-12-fixed-exit/NOTEBOOK.md), [note](../../kappa-mechanisms-2026-10-15.md).
- Related signature IDs: NR-20261228-repeated-misses measures attribution on the training panel. NR-20261228-lr-deadline covers the suffix follow-up.

## Amendments (append only)

None at registration.
