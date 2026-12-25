# NR-20261225-driven-rows · A perimeter budget cannot control independently driven square patches

- Schema: 1
- ID: NR-20261225-driven-rows
- Registered: 2026-12-25T14:45+13:00
- Author: Codex (AI research agent)
- Initial status: active
- Evidence class: proved
- Objective and search keywords: first discovery, local potential, clockwise order, exterior inputs, RRLLR, LLRRR.
- Claim and permitted pruning decision: exclude a universal affine bound by exterior reads plus perimeter for the driven squares below. Retain the actual radial question.

## Topological dead-end signature

- Model and update semantics: square ant with right faces, cyclic turn, write, advance. When outside the square only, the controller may reposition to any exterior face and port without altering clocks.
- Rule-space vertices and adjacency: length-five words joined by cyclic shift, with size n joined to n+1. No transfer across words.
- Membership predicate: word in {RRLLR, LLRRR}, all positive square sizes, colour zero initially, all exterior schedules allowed as defined in [DRIVE.md](https://github.com/timClicks/turmite-autoresearch/blob/7ff2509d97f03e8087e1667ce9a066fa38f17849/experiments/active/2026-12-rrrll-shifts/DRIVE.md). The objective is common finite coefficients for an upper bound on distinct inside faces by exterior reads, perimeter and a constant, allowing also bounded cost per reset.
- Canonicalization/equivalences: literal words, fixed clockwise order. Translate the square freely.
- Invariants: no inferred equivalence from phase parity. The drive preserves the active-indicator plus marked-degree parity inside.
- Scope: one ant, no clock edits, square of right faces with all exterior nearest neighbours available as inputs, no noise.
- Observable and instrument: count all exterior pre-turn reads and reached interior faces. Direct construction, checked using reference::Ant.
- Horizon and windows: finite schedules for each n, ending outside after 8n²+3n−4 or 8n²−n reads respectively.
- Exclusions: radial tails, continuous exterior motion, restrictions on resets or permitted sides, charges by reset displacement, other rotations and reachability from an actual blank start.

## Evidence and limits

- Preregistered criterion: [RRLLR](https://github.com/timClicks/turmite-autoresearch/blob/20b302f502c676dfd81144d7de897a060ae7ba74/experiments/active/2026-12-rrrll-shifts/README.md) and [LLRRR](https://github.com/timClicks/turmite-autoresearch/blob/5a84648214444c911eeeda9f066781183ecaeb78/experiments/active/2026-12-rrrll-shifts/README.md), exact schedules and counts with no event mismatches.
- Evidence revision: 7ff2509d97f03e8087e1667ce9a066fa38f17849
- Inputs/results: [proof](https://github.com/timClicks/turmite-autoresearch/blob/7ff2509d97f03e8087e1667ce9a066fa38f17849/experiments/active/2026-12-rrrll-shifts/DRIVE.md), SHA-256 1d54e5352473d680fcfbf074fa66867deb41891ae12d145cbb83170890b909a8. [Reference test](https://github.com/timClicks/turmite-autoresearch/blob/7ff2509d97f03e8087e1667ce9a066fa38f17849/examples/2026-12-rrrll-shifts-drive.rs), SHA-256 e04596128d9ce699a0eeaa53d3d45a2ee9762fe0f2f1148ea3fbd80a9870c22c. Git LF text.
- Recipe: `cargo test --release --locked --example 2026-12-rrrll-shifts-drive`, Rust 1.99.1, Windows. No seeds or timing.
- Proof or measured result: two passes per completed row yield n² discoveries at 7n−4 or 3n exterior reads. Induction in the proof covers unbounded n.
- Controls and oracle checks: sparse reference matched each scheduled read, pose, occupation and total for n=1..32 on both words after correcting the second test's initial heading. No estimator or between-seed SD.
- Confounds: an exterior reset spans an entire row. A fixed charge per reset cannot pay that distance.
- Why the evidence covers the predicate: perimeter, total exterior reads and reset count are all O(n). Their affine combination cannot dominate n².

## Reopening and cross-references

- Reopen if: incorrect turn order, corrected construction, or changed geometry or input restrictions.
- Discriminating next test: require a continuous exterior history supplying the two passes across the same row and charge its contacts with a radial layer.
- Experiment / lab notebook / scientific note: [README](../../../experiments/active/2026-12-rrrll-shifts/README.md), [log](../../../experiments/active/2026-12-rrrll-shifts/NOTEBOOK.md), [Q19/Q25](../../open-questions-hypotheses.md).
- Related signature IDs: NR-20261225-shift-crossings and NR-20261225-high-frequency-stays concern blank prefixes, NR-20261225-rrllr-local-matching addresses fixed matching radii.

## Amendments (append only)

None at registration.
