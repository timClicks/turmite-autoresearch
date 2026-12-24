# NR-20261224-contour-traffic

- Schema: 1
- ID: NR-20261224-contour-traffic
- Registered: 2026-12-24T20:36:45+13:00
- Author: Codex (AI research agent)
- Initial status: active
- Evidence class: empirical
- Objective and search keywords: core access, contour traffic, growth clock, disk, fixed depth
- Claim and permitted pruning decision: defer identical B and total steps per new site forecasts only. Neither reaches the panel threshold.

## Topological dead-end signature

- Model and update semantics: square lattice L/R turn, cyclic colour increment, step.
- Rule-space vertices and adjacency: finite nonempty turn words with one substitution at fixed length.
- Membership predicate: entire panel of six exact words in [rules.txt](https://github.com/timClicks/turmite-autoresearch/blob/37a4d017d69725e116b1dd8762d883ad5e1bb242/experiments/active/2026-12-fixed-exit/rules.txt) crossed with seeds 202612244411..426. Apply the common ant and walk support gate.
- Canonicalization/equivalences: none.
- Invariants: none used.
- Scope: radius-two PatchedAnt, otherwise blank, 4096 square, no noise.
- Observable and instrument: 24→40→24 passages and nested 88→72 waits. Count and time per site predicted to scale with b/R and b²/R respectively, b=R−m−8 using nominal equal-area radii at geometric midpoint. For total steps per new site hold the residual outside 40→24 fixed.
- Horizon and windows: cap 2^29 and areas [49152,98304), [110592,221184).
- Exclusions: other populations, widths, denominators, geometry and asymptotic claims.

## Evidence and limits

- Preregistered criterion: [B](https://github.com/timClicks/turmite-autoresearch/blob/c51bb8d52e6a99b9d29e648488bc5a472fb6b0d7/experiments/active/2026-12-fixed-exit/README.md), median crossing errors ≤15% and time errors ≤20% at both contours, beating 1.5 for time at 72. Separately median total error ≤10%. Five rules required each.
- Evidence revision: 37a4d017d69725e116b1dd8762d883ad5e1bb242
- Inputs/results: [evidence](https://github.com/timClicks/turmite-autoresearch/tree/37a4d017d69725e116b1dd8762d883ad5e1bb242/experiments/active/2026-12-fixed-exit), SHA256 LF rules.txt AA92DE9265663BAD55384BA678FE7E1490B2A1408BEE08EA582B8E20453517C4, results/core.csv 5AA012454271F11929E6EB201EA26E2A68C6752DA7E01B9D08E7B6AB5FDDF437, results/traffic.csv 5AF073B1548CC1691E1839D36F42378F93326BBDB217A5AC10494E8E46AF5758.
- Recipe: Rust 1.99.1, Windows, four workers, Python 3.12.11. cargo run --release --locked --example 2026-12-fixed-exit-core -- experiments/active/2026-12-fixed-exit core then uv run --frozen experiments/active/2026-12-fixed-exit/scripts/core.py core. Binary E5457D0BF22923121A490FD0932C2F75A497EE7814DCC34BFB653340E7280BA2.
- Measured result: three of five supported rules for each. RLLLRRLRRRLR median total error 11.97%, RLRLRLLL 12.32%. Their time per site multipliers were 1.646 ± .262 and 1.470 ± .226 (sample SD across paired starts).
- Controls and oracle checks: direct depth and offline segmentation, folded walk bias below 1.3% for access, multiplicity and duration. Separate audit of skipped contours.
- Confounds: nominal disks, shared seed labels, changing arrival mix, selected panel and noisy ratios.
- Why the evidence covers the predicate: all 96 completed, five rules with 16 pairs each and RLLRRLLLLLLL unsupported at 11.

## Reopening and cross-references

- Reopen if: a support, crossing or area-clock correction changes the verdict.
- Discriminating next test: separate access to the core from the chance of escaping across the outer annulus.
- Experiment / lab notebook / scientific note: [study](../../../experiments/active/2026-12-fixed-exit/README.md), [lab](../../../experiments/active/2026-12-fixed-exit/NOTEBOOK.md), [ledger](../../kappa-mechanisms-2026-10-15.md).
- Related signature IDs: NR-20261224-fixed-exit-disk concerns conditional waits on different starts.

## Amendments (append only)

None.
