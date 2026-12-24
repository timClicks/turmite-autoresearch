# NR-20261225-shift-crossings · Three RRRLL shifts exceed the crossing budget

- Schema: 1
- ID: NR-20261225-shift-crossings
- Registered: 2026-12-25T12:51+13:00
- Author: Codex (AI research agent)
- Initial status: active
- Evidence class: empirical (finite exact counterexamples)
- Objective and search keywords: transfer Miller's 5C ≤ 2U at every first face record, cyclic shift, logarithmic growth.
- Claim and permitted pruning decision: defer rechecking the three specified counterexamples to the unmodified inequality. No growth or family exclusion.

## Topological dead-end signature

- Model and update semantics: square-grid ant, turn by colour, increment modulo five, advance one step.
- Rule-space vertices and adjacency: five-letter L/R words, one cyclic left shift per edge. No inference to neighbours.
- Membership predicate: exactly (RLLRR,3,94), (LLRRR,2,2), (LRRRL,2,2) as (word,m,T) with the conditions below.
- Canonicalization/equivalences: none. Keep right faces and literal words.
- Invariants: no mined invariant. The [weight identity](https://github.com/timClicks/turmite-autoresearch/blob/cc02f2421b01f762d4048b004d9f03ce4c1d51f2/experiments/active/2026-12-rrrll-shifts/PROOF.md) counts crossings exactly.
- Scope: origin, north, all colours zero in the rotated word, deterministic infinite plane. Dense grid 512 square with bounds assertion, no exit.
- Observable and instrument: S excludes only home among accessible faces. Count C left turns incident to S and U time in S plus neighbours. Here U = T and every left counts. [Rust example](https://github.com/timClicks/turmite-autoresearch/blob/cc02f2421b01f762d4048b004d9f03ce4c1d51f2/examples/2026-12-rrrll-shifts.rs).
- Horizon and windows: through the first face hit of m, pre-turn times 0 through T−1, d=1.
- Exclusions: other times, RRLLR, other starts, bounded slack, combined occupation ratios and asymptotic order.

## Evidence and limits

- Preregistered criterion: P5 in [README](https://github.com/timClicks/turmite-autoresearch/blob/0cc70e3174b607dc2735d04164857347380baa2f/experiments/active/2026-12-rrrll-shifts/README.md), strict 5C > 2U. The two L-first cases were known checks.
- Evidence revision: cc02f2421b01f762d4048b004d9f03ce4c1d51f2
- Inputs/results: [edges.csv](https://github.com/timClicks/turmite-autoresearch/blob/cc02f2421b01f762d4048b004d9f03ce4c1d51f2/experiments/active/2026-12-rrrll-shifts/results/edges.csv), SHA-256 add25a7603d1b338965e2904e5d86bb29d3aa789559b7f85dff2b1244c41ac9f.
- Recipe: `cargo run --release --locked --example 2026-12-rrrll-shifts -- --edges`, then inspect the stated k=1 rows. Full panel and binary hash in [recipe](https://github.com/timClicks/turmite-autoresearch/blob/cc02f2421b01f762d4048b004d9f03ce4c1d51f2/experiments/active/2026-12-rrrll-shifts/README.md).
- Proof or measured result: (C,U) = (39,94), (2,2), (2,2) respectively. One deterministic start each, no seed variance.
- Controls and oracle checks: RRRLL passed. Direct sparse trace checks all three witnesses with the example test. No estimator.
- Confounds: finite stops only. A fixed early violation is compatible with bounded slack or eventual contraction.
- Why the evidence covers the predicate: each tuple has its own row. One violation contradicts an all-record assertion for that start.

## Reopening and cross-references

- Reopen if: a count or convention is wrong, the start changes or the claim gains slack.
- Discriminating next test: bound 50V−49U directly, allowing shorter stays to offset more crossings.
- Experiment / lab notebook / scientific note: [README](../../../experiments/active/2026-12-rrrll-shifts/README.md), [log](../../../experiments/active/2026-12-rrrll-shifts/NOTEBOOK.md), [Q19/Q25](../../open-questions-hypotheses.md).
- Related signature IDs: NR-20261218-record-time concerns an asymptotic rate and does not cover these witnesses.

## Amendments (append only)

None at registration.
