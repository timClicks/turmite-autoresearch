# NR-20261218-interior-area-spread — contemporaneous area adjustment fails to halve the six-rule range

- Schema: 1
- ID: NR-20261218-interior-area-spread
- Registered: 2026-12-18T16:41:45+13:00
- Author: Codex (AI research agent)
- Initial status: active
- Evidence class: empirical
- Objective and search keywords: uniform interior area, depth occupation, geometry, across-rule range
- Claim and permitted pruning decision: defer only an identical retest of the quarter-width range prediction on the complete panel.

## Topological dead-end signature

- Model and update semantics: square PatchedAnt, turn by colour, increment modulo rule length, step forward.
- Rule-space vertices and adjacency: length 7 or 8 binary turn words, one substitution at fixed length. No neighbour inference.
- Membership predicate: exactly the 48 lines of [rev4_specs.txt](https://github.com/timClicks/turmite-autoresearch/tree/27c6f49f100f232cbcc13a565ba6255b8fd64fd0/experiments/active/2026-10-boundary-excursion-durations/results/rev4_specs.txt) as one panel.
- Canonicalization/equivalences: none.
- Invariants: none used.
- Scope: radius 2 patch on blank, seeds 2026120501–08 per rule, heading 0, grid 4096, no noise or escape.
- Observable and instrument: examples/boundary_excursion_depth.rs --geometry at a6b17b4b. O is interior time fraction at cardinal boundary depth ≥ A/(4P). G averages the qualifying fraction of interior sites over the same instants. Compare ranges of rule means before and after subtracting G.
- Horizon and windows: 2^24 moves, step starts [2^23,2^24).
- Exclusions: other widths, geometry models, horizons, panels, forecasts, diffusion and causal claims.

## Evidence and limits

- Preregistered criterion: [2c266c68 README](https://github.com/timClicks/turmite-autoresearch/blob/2c266c6889a56afa14e58718916e34214b299e22/experiments/active/2026-10-boundary-excursion-durations/README.md), adjusted range below half raw.
- Evidence revision: 27c6f49f100f232cbcc13a565ba6255b8fd64fd0
- Inputs/results: [results](https://github.com/timClicks/turmite-autoresearch/tree/27c6f49f100f232cbcc13a565ba6255b8fd64fd0/experiments/active/2026-10-boundary-excursion-durations/results), SHA256 rev4_ants.csv 481ea6536a9b3f4301c218280d8ee9c652e161a40849db3f2c0e25f2c5619d9f, depth24.csv 1e09fecab907ee9e46952a746a52f2798261221f1947a9098234b090e3e26e4e, geometry24.csv 01e457d1e12cf9291481cd4ed384de5a07a8ebbca1bf95962f1e6b8b7c28993d.
- Recipe: [Geometry results, commands and binary hash](https://github.com/timClicks/turmite-autoresearch/tree/27c6f49f100f232cbcc13a565ba6255b8fd64fd0/experiments/active/2026-10-boundary-excursion-durations/README.md), node experiments/active/2026-10-boundary-excursion-durations/scripts/geometry24.mjs.
- Measured result: 0.15861 raw, 0.20210 adjusted, ratio 1.27421. Eight-start adjusted means range from 0.00014 (SD 0.01054) to 0.20224 (SD 0.00544).
- Controls and oracle checks: rotor and random walk shell recounts, repaired hole, analytic square and time weighting passed. All archived counts and one-thread replay matched.
- Confounds: selected short rules, one octave, reused trajectories. The identity of the limiting rule may change when subtracting geometry.
- Why the evidence covers the predicate: all 48 cases included and checked against the manifest.

## Reopening and cross-references

- Reopen if: distance, time weighting or replay corrections change the verdict.
- Discriminating next test: compare matched turn orders with identical composition.
- Experiment / lab notebook / scientific note: [experiment](https://github.com/timClicks/turmite-autoresearch/tree/27c6f49f100f232cbcc13a565ba6255b8fd64fd0/experiments/active/2026-10-boundary-excursion-durations), [log](https://github.com/timClicks/turmite-autoresearch/tree/27c6f49f100f232cbcc13a565ba6255b8fd64fd0/experiments/active/2026-10-boundary-excursion-durations/NOTEBOOK.md), Q36 in notes/open-questions-hypotheses.md.
- Related signature IDs: NR-20261205-excursion-linear-scale used the same starts for duration scaling only.

## Amendments (append only)

None.
