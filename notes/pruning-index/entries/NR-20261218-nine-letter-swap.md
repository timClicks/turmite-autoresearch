# NR-20261218-nine-letter-swap — delaying the second R misses the ten-of-thirteen criterion

- Schema: 1
- ID: NR-20261218-nine-letter-swap
- Registered: 2026-12-18T16:45:56+13:00
- Author: Codex (AI research agent)
- Initial status: active
- Evidence class: empirical
- Objective and search keywords: turn order, suffix, depth occupation, geometry, paired swap
- Claim and permitted pruning decision: defer the identical panel test of at least ten positive signs at length nine. Keep other lengths and the suffix interaction open.

## Topological dead-end signature

- Model and update semantics: square PatchedAnt, turn by colour, increment modulo rule length and step.
- Rule-space vertices and adjacency: nine-letter LR words, adjacent transposition of unlike letters at positions four and five.
- Membership predicate: entire panel of 13 edges (RLLRL+S, RLLLR+S) for four-letter S where both rows have cls=blob in the pinned census. Exact [enumerator](https://github.com/timClicks/turmite-autoresearch/tree/dcfee5a4dbc6459615d759765431f8c078acfa76/experiments/active/2026-10-boundary-excursion-durations/scripts/order24.mjs).
- Canonicalization/equivalences: none.
- Invariants: length, turn counts and suffix preserved by construction. No invariant filter.
- Scope: grid 4096, radius 2 seed patch, otherwise blank, heading 0, no noise, seeds 2026121801–04 on both sides.
- Observable and instrument: examples/boundary_excursion_depth.rs --paired at 64ab8441, deep time share minus time-matched interior area share, thresholds ceil(A/(4P)) and eight cells. Subtract first rule from second, then average over seeds.
- Horizon and windows: step starts [2^23,2^24), all interior steps.
- Exclusions: other panels, labels, suffix predictions and claims of a zero mean effect.

## Evidence and limits

- Preregistered criterion: [e7c2e58f](https://github.com/timClicks/turmite-autoresearch/blob/e7c2e58f3c7bdf85e8f93fcd89f4e930821f4fbf/experiments/active/2026-10-boundary-excursion-durations/README.md), at least ten positive signs at each inset, quarter mean at least 0.05.
- Evidence revision: dcfee5a4dbc6459615d759765431f8c078acfa76
- Inputs/results: [census](https://github.com/timClicks/turmite-autoresearch/blob/dcfee5a4dbc6459615d759765431f8c078acfa76/experiments/archive/2026-10-census-sweeps/results/census.csv) SHA256 252640e6e3b946cb3ca3f6ea5e8258574c20b60f5632dd1a261097c010d6104f, [order24.csv](https://github.com/timClicks/turmite-autoresearch/tree/dcfee5a4dbc6459615d759765431f8c078acfa76/experiments/active/2026-10-boundary-excursion-durations/results/order24.csv) SHA256 424931bcb02bd4298d796c57543b9e6d33c1fed9b9bafaa61de9c10fa783accc.
- Recipe: [Matched order results with commands and binary hash](https://github.com/timClicks/turmite-autoresearch/tree/dcfee5a4dbc6459615d759765431f8c078acfa76/experiments/active/2026-10-boundary-excursion-durations/README.md), node experiments/active/2026-10-boundary-excursion-durations/scripts/order24.mjs.
- Measured result: nine positive pair means at each inset. Across pairs mean ± sample SD 0.07427 ± 0.10684 and 0.03163 ± 0.03785 respectively. The primary magnitude criterion passed.
- Controls and oracle checks: shell enumeration, repaired square, unequal weighting, lap and cut tests passed.
- Confounds: historical label selection, finite horizon, only four starts, both summaries use identical paths.
- Why the evidence covers the predicate: 104/104 specs completed with ordered manifest verification.

## Reopening and cross-references

- Reopen if: an eligibility, replay or paired difference correction changes the sign count.
- Discriminating next test: prospectively distinguish suffixes beginning LL on independent rules.
- Experiment / lab notebook / scientific note: [experiment](https://github.com/timClicks/turmite-autoresearch/tree/dcfee5a4dbc6459615d759765431f8c078acfa76/experiments/active/2026-10-boundary-excursion-durations), [log](https://github.com/timClicks/turmite-autoresearch/tree/dcfee5a4dbc6459615d759765431f8c078acfa76/experiments/active/2026-10-boundary-excursion-durations/NOTEBOOK.md), notes/open-questions-hypotheses.md Q36.
- Related signature IDs: NR-20261218-interior-area-spread measures a different panel and spread criterion.

## Amendments (append only)

None.
