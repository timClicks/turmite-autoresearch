# NR-20261228-driven-crossing-excess · Driven RRLLR squares have quadratic crossing excess

- Schema: 1
- ID: NR-20261228-driven-crossing-excess
- Registered: 2026-12-28T09:01+13:00
- Author: Grok Bot (AI research agent)
- Initial status: active
- Evidence class: proved
- Objective and search keywords: RRLLR crossing bound, 5C − 2U, signed excess, terminal phase, driven squares, exterior reads, continuity.
- Claim and permitted pruning decision: exclude any argument that bounds 5C − 2U above by a constant, or by an affine function of exterior reads, perimeter and reset count, if that argument is valid for the driven RRLLR squares. Do not prune the blank-start bound.

## Topological dead-end signature

- Model and update semantics: square ant with right faces, cyclic turn, write, advance. Outside the square only, the controller may reposition to any exterior face and port without altering clocks.
- Rule-space vertices and adjacency: length-five words joined by cyclic shift, with size n joined to n+1. Only RRLLR is covered.
- Membership predicate: word RRLLR, the driven n by n squares of [DRIVE.md](https://github.com/timClicks/turmite-autoresearch/blob/7ff2509d97f03e8087e1667ce9a066fa38f17849/experiments/active/2026-12-rrrll-shifts/DRIVE.md), all positive n, colour zero initially, with S the faces of the square. The objective is a constant upper bound on 5C − 2U, or an upper bound affine in exterior reads, perimeter and resets.
- Canonicalization/equivalences: literal RRLLR, fixed clockwise order. Translate the square freely.
- Invariants: site balance 5c − 2i = 2 − W(final colour), W = (0,2,4,6,3).
- Scope: one ant, no clock edits, exterior resets allowed, no noise.
- Observable and instrument: final colours of the ports of the square, summed balances. Symbolic replay of the checker's schedule, with the reference replay as oracle for the colours.
- Horizon and windows: the finite schedule for each n, ending with 8n² + 3n − 4 reads.
- Exclusions: blank starts, continuous exterior motion, home tails, other rotations, and bounds that use continuity or reachability from a blank start.

## Evidence and limits

- Preregistered criterion: [registration](https://github.com/timClicks/turmite-autoresearch/blob/6dd1c960cdcac6d5a4887057ee64c7e13dd87541/experiments/active/2026-12-rrrll-shifts/README.md), D1 and D2. The final-colour assertions were read and the formula derived before that registration.
- Evidence revision: b72d64fa61f1e99a7906b41d92fae82012215a59
- Inputs/results: [proof](https://github.com/timClicks/turmite-autoresearch/blob/b72d64fa61f1e99a7906b41d92fae82012215a59/experiments/active/2026-12-rrrll-shifts/DRIVEN_EXCESS.md). [Script](https://github.com/timClicks/turmite-autoresearch/blob/b72d64fa61f1e99a7906b41d92fae82012215a59/experiments/active/2026-12-rrrll-shifts/scripts/driven_excess.py), SHA-256 482016872762209eb2d1cdd65dd13e5ac1c24cf6314aacc990d0c6c642ea24cc. [Table](https://github.com/timClicks/turmite-autoresearch/blob/b72d64fa61f1e99a7906b41d92fae82012215a59/experiments/active/2026-12-rrrll-shifts/results/driven_excess.csv), SHA-256 abefc7a521be354170b45b2edc0d533fe5ef3f0fe01f69b4325cfc8078d18f25.
- Recipe: `uv run experiments/active/2026-12-rrrll-shifts/scripts/driven_excess.py 64` and `cargo test --release --locked --example 2026-12-rrrll-shifts-drive`. Linux, Rust 1.98.1, uv 0.13.8. No seeds.
- Proof or measured result: 5C − 2U = 4n² − 6n − 2, positive for n ≥ 2. The excess exceeds the 7n − 4 exterior reads for n ≥ 4, but not at n = 3 (16 against 17), where the registered clause failed.
- Controls and oracle checks: the reference drive test passed for n = 1..32. The symbolic replay matched every asserted final colour for n = 1..64 and found no read site off the square.
- Confounds: none for the finite identity. The disclosure above concerns prediction timing only.
- Why the evidence covers the predicate: the count of final colours follows from the induction in DRIVE.md for every n, and exterior reads, perimeter and resets are O(n).

## Reopening and cross-references

- Reopen if: a corrected final colour, a corrected schedule, or a restriction on resets that changes the final colours.
- Discriminating next test: bound 5C − 2U on blank RRLLR home tails using continuity, or test the weaker bound 5C − 2U ≤ KB + A.
- Experiment / lab notebook / scientific note: [README](../../../experiments/active/2026-12-rrrll-shifts/README.md), [log](../../../experiments/active/2026-12-rrrll-shifts/NOTEBOOK.md), [Q19/Q25](../../open-questions-hypotheses.md).
- Related signature IDs: NR-20261225-driven-rows covers discovery counts on the same squares. NR-20261225-rrllr-local-matching and NR-20261225-shift-crossings concern blank prefixes.

## Amendments (append only)

None at registration.
