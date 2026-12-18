# NR-20261218-seven-slow-comparisons — seven comparison starts do not all remain below 0.05 sites per step

- Schema: 1
- ID: NR-20261218-seven-slow-comparisons
- Registered: 2026-12-18T16:59:44+13:00
- Author: Codex (AI research agent)
- Initial status: active
- Evidence class: empirical
- Objective and search keywords: late growth, comparison starts, cumulative area per move, RLLRLLLLLL
- Claim and permitted pruning decision: defer only the identical seven-start threshold test. Keep the unusual trajectories available for mechanism studies.

## Topological dead-end signature

- Model and update semantics: square PatchedAnt turns by colour, advances colour cyclically and moves.
- Rule-space vertices and adjacency: ten-letter LR words, swap positions four and five. No neighbouring cases inferred.
- Membership predicate: the panel RLLRLLLLLL@2026121811–14 and RLLLRLLLLL@2026121811–13, exactly seven starts.
- Canonicalization/equivalences: none.
- Invariants: none used.
- Scope: radius-two patch, heading north, otherwise blank with no noise. Grid 8192 replayed at 16384 after escape.
- Observable and instrument: probe at 7a587d4e, distinct sites including the endpoint divided by steps.
- Horizon and windows: cumulative at 2^30, overlap at 2^24.
- Exclusions: the original outlier, growth exponent, regime classification, untested seeds and the longer depth statistic.

## Evidence and limits

- Preregistered criterion: all seven below 0.05 in [registration b602788c](https://github.com/timClicks/turmite-autoresearch/blob/b602788c958ada733c5a6bfabbd7d1e073b4da13/experiments/active/2026-10-boundary-excursion-durations/README.md).
- Evidence revision: 92090bcda89cc913065106559dcdb2df9ee6ddc7
- Inputs/results: [tables](https://github.com/timClicks/turmite-autoresearch/tree/92090bcda89cc913065106559dcdb2df9ee6ddc7/experiments/active/2026-10-boundary-excursion-durations/results), SHA256 ten24.csv 45457bc3cc96d258e00315ab8d667a202030223db0d3ee3db2bfb35b8b936510, area30.csv 8b75eb2f97c57a78c4fafd89bdb56fe7ba602cadbe42f387630593d2ee24f0a7.
- Recipe: [Area results, commands and binary hash](https://github.com/timClicks/turmite-autoresearch/tree/92090bcda89cc913065106559dcdb2df9ee6ddc7/experiments/active/2026-10-boundary-excursion-durations/README.md), node experiments/active/2026-10-boundary-excursion-durations/scripts/long_summary.mjs area.
- Measured result: six below, RLLRLLLLLL@2026121811 at 0.15877561. RLLRLLLLLL area mean 44,054,847.25 and sample SD 84,287,550.50 over four seeds.
- Controls and oracle checks: all early counts matched, independent replay of counterexample agreed on seven area checkpoints.
- Confounds: four selected seeds per rule including one original outlier outside the predicate. No prevalence estimate.
- Why the evidence covers the predicate: all seven completed. One counterexample refutes the joint prediction.

## Reopening and cross-references

- Reopen if: a corrected area or seed mapping removes the counterexample.
- Discriminating next test: check for repetition of a local edge profile around the first rapid-growth block.
- Experiment / lab notebook / scientific note: [experiment](https://github.com/timClicks/turmite-autoresearch/tree/92090bcda89cc913065106559dcdb2df9ee6ddc7/experiments/active/2026-10-boundary-excursion-durations), [log](https://github.com/timClicks/turmite-autoresearch/tree/92090bcda89cc913065106559dcdb2df9ee6ddc7/experiments/active/2026-10-boundary-excursion-durations/NOTEBOOK.md), Q15 and Q36 in notes/open-questions-hypotheses.md.
- Related signature IDs: NR-20261218-nine-letter-swap concerns shorter rules and a different statistic.

## Amendments (append only)

None.
