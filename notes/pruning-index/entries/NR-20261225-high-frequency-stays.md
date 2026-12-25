# NR-20261225-high-frequency-stays · Half-frequency does not cap residence at three halves

- Schema: 1
- ID: NR-20261225-high-frequency-stays
- Registered: 2026-12-25T14:14+13:00
- Author: Codex (AI research agent)
- Initial status: active
- Evidence class: empirical (exact finite witnesses)
- Objective and search keywords: contraction, crossing frequency, residence time, LLRRR, LRRRL.
- Claim and permitted pruning decision: defer repeating the four counterexamples to P15 unchanged. Do not exclude the common contraction conjecture.

## Topological dead-end signature

- Model and update semantics: square ant, turn by current instruction, increment colour cyclically, advance one step.
- Rule-space vertices and adjacency: five-letter words joined by cyclic shift. No inference to neighbouring words.
- Membership predicate: exactly (LLRRR,0,746), (LLRRR,1,715), (LRRRL,0,138), (LRRRL,1,133) as (word,d,T) for P15.
- Canonicalization/equivalences: literal words. Keep the incoming right face.
- Invariants: none assumed to reject P15.
- Scope: uniform colour zero, origin facing north, no noise, unbounded plane. Grid of side 512 with bounds assertions, no exit.
- Observable and instrument: V and U count pre-turn time at radius at least d+1 and d, respectively. C counts left turns touching the outer set. See [counter](https://github.com/timClicks/turmite-autoresearch/blob/6c8b045a461a1eb4d9c489230a00e852cca946a3/examples/2026-12-rrrll-shifts.rs).
- Horizon and windows: first T moves only. Witnesses selected from all prefixes through 2^28.
- Exclusions: different thresholds, other stops and starts, other words or an additive allowance. No conclusion for unbounded growth.

## Evidence and limits

- Preregistered criterion: [P15](https://github.com/timClicks/turmite-autoresearch/blob/26a2ae86b7af47a8a4687ccd2d881b8033c116da/experiments/active/2026-12-rrrll-shifts/README.md), 2C ≥ U with C positive implies 2V ≤ 3C.
- Evidence revision: 6c8b045a461a1eb4d9c489230a00e852cca946a3
- Inputs/results: [contraction.csv](https://github.com/timClicks/turmite-autoresearch/blob/6c8b045a461a1eb4d9c489230a00e852cca946a3/experiments/active/2026-12-rrrll-shifts/results/contraction.csv), SHA-256 535c34af395f483a9e5521c79141a934d785f12294d31c86c31c028b4f13e8d1.
- Recipe: `cargo run --release --locked --example 2026-12-rrrll-shifts -- --contraction`, then `uv run --frozen experiments/active/2026-12-rrrll-shifts/scripts/check_contraction.py` on the committed table. [Full recipe and binary hash](https://github.com/timClicks/turmite-autoresearch/blob/6c8b045a461a1eb4d9c489230a00e852cca946a3/experiments/active/2026-12-rrrll-shifts/README.md).
- Proof or measured result: V/C = 655/379, 508/317, 117/71, 87/57 in predicate order. Each exceeds 3/2. No seed SD, one deterministic trajectory per word.
- Controls and oracle checks: all four witnesses compared to direct sparse reference histories and a second Python replay. No estimator.
- Confounds: overlapping prefixes and maximiser selection. No eligible layer on the R-first words.
- Why the evidence covers the predicate: each stored witness meets the frequency condition and strictly violates the stated residence bound.

## Reopening and cross-references

- Reopen if: changed prefix, geometry, threshold or implementation correction.
- Discriminating next test: attack a bound on new face discoveries per boundary visit in the intermediate regime of [Theorem 2](https://github.com/timClicks/turmite-autoresearch/blob/6c8b045a461a1eb4d9c489230a00e852cca946a3/experiments/active/2026-12-rrrll-shifts/CONTRACTION.md).
- Experiment / lab notebook / scientific note: [README](../../../experiments/active/2026-12-rrrll-shifts/README.md), [log](../../../experiments/active/2026-12-rrrll-shifts/NOTEBOOK.md), [Q19/Q25](../../open-questions-hypotheses.md).
- Related signature IDs: NR-20261225-shift-crossings rejects a bound on C/U, not on V/C. NR-20261225-rrllr-local-matching concerns a different word.

## Amendments (append only)

None at registration.
