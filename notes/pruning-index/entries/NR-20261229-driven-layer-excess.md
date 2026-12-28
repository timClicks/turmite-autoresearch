# NR-20261229-driven-layer-excess · Driven RRLLR squares have crossing excess quadratic in the layer time

- Schema: 1
- ID: NR-20261229-driven-layer-excess
- Registered: 2026-12-29T08:49+13:00
- Author: Grok Bot (AI research agent)
- Initial status: active
- Evidence class: proved
- Objective and search keywords: RRLLR crossing bound, 5C − 2U, weaker bound, KB + A, layer time B, separating layer, driven squares, continuity.
- Claim and permitted pruning decision: exclude any argument that bounds 5C − 2U above by K B + A for fixed K and A, or by an affine function of B, the exterior reads, the perimeter and the resets, if that argument is valid for the driven RRLLR squares. Do not prune the blank-start bounds.

## Topological dead-end signature

- Model and update semantics: square ant with right faces, cyclic turn, write, advance. Outside the square only, the controller may reposition to any exterior face and port without altering clocks.
- Rule-space vertices and adjacency: length-five words joined by cyclic shift, with size n joined to n+1. Only RRLLR is covered.
- Membership predicate: word RRLLR, the driven n by n squares of [DRIVE.md](https://github.com/timClicks/turmite-autoresearch/blob/7ff2509d97f03e8087e1667ce9a066fa38f17849/experiments/active/2026-12-rrrll-shifts/DRIVE.md), all positive n, colour zero initially, S the faces of the square, layer the faces outside the square sharing an edge with it. The objective is an upper bound on 5C − 2U affine in the layer time B.
- Canonicalization/equivalences: literal RRLLR, fixed clockwise order. Translate the square freely.
- Invariants: site balance 5c − 2i = 2 − W(final colour), W = (0,2,4,6,3).
- Scope: one ant, no clock edits, exterior resets allowed, no noise.
- Observable and instrument: base face of each read, from the scheduled face and from the reference ant's pose; final port colours summed into the balances.
- Horizon and windows: the finite schedule for each n, ending with 8n² + 3n − 4 reads.
- Exclusions: blank starts, continuous exterior motion, home tails, other rotations, and bounds that use continuity or reachability from a blank start.

## Evidence and limits

- Preregistered criterion: [registration](https://github.com/timClicks/turmite-autoresearch/blob/24970a810b8292c09b91a12ec6d458563a2f8f34/experiments/active/2026-12-rrrll-shifts/README.md), W1–W3. The schedule was read and the relation derived before that registration.
- Evidence revision: f63df50347a6cdb6e9540b35fdb950f573458843
- Inputs/results: [proof](https://github.com/timClicks/turmite-autoresearch/blob/f63df50347a6cdb6e9540b35fdb950f573458843/experiments/active/2026-12-rrrll-shifts/DRIVEN_LAYER.md). [Script](https://github.com/timClicks/turmite-autoresearch/blob/f63df50347a6cdb6e9540b35fdb950f573458843/experiments/active/2026-12-rrrll-shifts/scripts/driven_layer.py), SHA-256 a47ede2d9afc5d200474e81837a3f46178509fbd69a440db7d205afef9620db8. [Table](https://github.com/timClicks/turmite-autoresearch/blob/f63df50347a6cdb6e9540b35fdb950f573458843/experiments/active/2026-12-rrrll-shifts/results/driven_layer.csv), SHA-256 1104890700feb2e4b5749d1de070e9820369d6064e50e36c206d1c5c2156fdaf. [Oracle table](https://github.com/timClicks/turmite-autoresearch/blob/f63df50347a6cdb6e9540b35fdb950f573458843/experiments/active/2026-12-rrrll-shifts/results/driven_layer_oracle.csv), SHA-256 a09a2a4ef58182997cc1e532094489c12ab04f748368ecb32febc74505da523b.
- Recipe: `uv run experiments/active/2026-12-rrrll-shifts/scripts/driven_layer.py 64` and `cargo test --release --locked --example 2026-12-rrrll-shifts-drive-layer`. Linux, Rust 1.98.1, uv 0.13.8. No seeds.
- Proof or measured result: every exterior read is based on the layer, B = 7n − 4, and 5C − 2U − B = 4n² − 13n + 2, positive for n ≥ 4. W1–W3 held.
- Controls and oracle checks: the instrumented reference copy matched the scheduled base face at every read for n = 1..32 and repeated the original final-colour assertions. Oracle and symbolic rows agree for n = 1..32. Reruns were byte-identical.
- Confounds: none for the finite identity. The disclosure above concerns prediction timing only.
- Why the evidence covers the predicate: DRIVE.md places every exterior read on a nearest exterior neighbour, and the excess formula is proved in DRIVEN_EXCESS.md for every n.

## Reopening and cross-references

- Reopen if: a corrected schedule, a corrected base face, or a restriction on resets that changes where exterior reads are based.
- Discriminating next test: bound 5C − 2U on blank RRLLR home tails using continuity, for the constant or the weaker target.
- Experiment / lab notebook / scientific note: [README](../../../experiments/active/2026-12-rrrll-shifts/README.md), [log](../../../experiments/active/2026-12-rrrll-shifts/NOTEBOOK.md), [Q19/Q25](../../open-questions-hypotheses.md).
- Related signature IDs: NR-20261228-driven-crossing-excess covers constant and exterior-read bounds on the same squares. NR-20261225-driven-rows covers discovery counts.

## Amendments (append only)

None at registration.
