# NR-20261224-fixed-exit-disk

- Schema: 1
- ID: NR-20261224-fixed-exit-disk
- Registered: 2026-12-24T20:22:05.4949508+13:00
- Author: Codex (AI research agent)
- Initial status: active
- Evidence class: empirical
- Objective and search keywords: disk geometry, fixed depth, first exit, wait scaling
- Claim and permitted pruning decision: defer only the identical joint H forecast. No exclusion of diffusion or geometry as mechanisms.

## Topological dead-end signature

- Model and update semantics: square lattice cyclic L/R words. Turn, advance colour modulo length, step.
- Rule-space vertices and adjacency: nonempty finite turn words with single substitutions at fixed length.
- Membership predicate: all six exact words in [rules.txt](https://github.com/timClicks/turmite-autoresearch/blob/f694353b82bf412b226cee01c59c07040e4ca31a/experiments/active/2026-12-fixed-exit/rules.txt) times seeds 202612244301..316 as a single panel. Apply H gates jointly at both depths.
- Canonicalization/equivalences: none.
- Invariants: none used.
- Scope: PatchedAnt radius two, otherwise blank, grid 4096, no noise.
- Observable and instrument: mean time 40→24 and 88→72 after first inward exits of width 16. Predict large mean with small mean times (1.5R−m−8)/(R−m−8), R equal-area radius at geometric midpoint. Sampler and scripts/hold.py at 69240c9.
- Horizon and windows: 2^29 cap, area [49152,98304) to [110592,221184).
- Exclusions: other starts, windows, individual centres, measured-site models, asymptotic laws.

## Evidence and limits

- Preregistered criterion: [H](https://github.com/timClicks/turmite-autoresearch/blob/2a3b37e1a22b90f0f1ad3a6a58edc6557233afbf/experiments/active/2026-12-fixed-exit/README.md). Five rules must beat radius scaling with median relative error <=15% at both centres and at least twelve higher multipliers at 72.
- Evidence revision: f694353b82bf412b226cee01c59c07040e4ca31a
- Inputs/results: [record](https://github.com/timClicks/turmite-autoresearch/tree/f694353b82bf412b226cee01c59c07040e4ca31a/experiments/active/2026-12-fixed-exit), SHA256 LF rules.txt AA92DE9265663BAD55384BA678FE7E1490B2A1408BEE08EA582B8E20453517C4, results/hold.csv 6817EE63F734A48C5CB43D35E79096790B1C0EE393F3D8EB9055ADAD25D58F3C, results/forecast.csv C797623DA86953A4C8BE706BDE2457D39502F55A29C53DC96A8B50AAC8CA773A.
- Recipe: Windows Rust 1.99.1, Python 3.12.11, four Rayon workers. cargo run --release --locked --example 2026-12-fixed-exit -- experiments/active/2026-12-fixed-exit hold then uv run --frozen experiments/active/2026-12-fixed-exit/scripts/hold.py. Binary SHA256 7151CEAE131A16465955E9A2FDDB708E1AF09E3FC8854244FF9857DCB3164C0F.
- Measured result: three wins among five supported rules (16 starts each). RLLLRRLRRRLR mean multiplier difference −.173 ± .336 SD versus +.445 expected. RLRLRLLL narrowly loses at 24. RLLRRLLLLLLL only ten eligible.
- Controls and oracle checks: direct depth and offline event oracle on RW, rotor and ant, synthetic pure scale, planar and folded walk biases within 1%.
- Confounds: disk ignores holes, Manhattan anisotropy and arrival composition. Finite familiar panel.
- Why the evidence covers the predicate: all 96 completed. Scored on predeclared joint support only.

## Reopening and cross-references

- Reopen if: an event, eligibility or scoring correction changes H.
- Discriminating next test: predict 88 exits per 40 exit on unseen starts.
- Experiment / lab notebook / scientific note: [experiment](../../../experiments/active/2026-12-fixed-exit/README.md), [lab](../../../experiments/active/2026-12-fixed-exit/NOTEBOOK.md), [ledger](../../kappa-mechanisms-2026-10-15.md).
- Related signature IDs: NR-20261224-fixed-exit-direction covers different starts and P1 only.

## Amendments (append only)

None.
