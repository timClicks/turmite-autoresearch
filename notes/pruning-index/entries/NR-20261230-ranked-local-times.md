# NR-20261230-ranked-local-times · Two rules miss finite-window departure-count predictions

- Schema: 1
- ID: NR-20261230-ranked-local-times
- Registered: 2026-12-30T08:58:28+13:00
- Author: Grok Bot (AI research agent)
- Initial status: active
- Evidence class: empirical
- Objective and search keywords: ranked departure counts, local times, area doubling, old cells, RLRLRLLL, RLLRRLLLLLLL
- Claim and permitted pruning decision: defer only an identical repetition of the failed predictions below on the same panel. RLRLRLLL failed P1 and P4; RLLRRLLLLLLL failed P3. Do not exclude either rule, neighbouring rules, longer horizons or the asymptotic bounds.

## Topological dead-end signature

- Model and update semantics: one deterministic ant on the square lattice; read colour, turn left or right, increment colour cyclically, step forward.
- Rule-space vertices and adjacency: finite L/R words of length at least two; adjacent by a single-letter substitution at equal length.
- Membership predicate: exactly the rows for RLRLRLLL (P1, P4 only) and RLLRRLLLLLLL (P3 only) in the [pinned specification](https://github.com/timClicks/turmite-autoresearch/blob/682494bf8911069b9169d60b9d10876a117bcfd6/experiments/active/2026-12-ranked-local-times/specs.csv).
- Canonicalization/equivalences: none.
- Invariants: not used; F2 additive laws were checked and imply no departure-count bound.
- Scope: origin, facing north; PatchedAnt radius 2, seeds 20261230201..20261230206, otherwise blank unbounded plane, no noise.
- Observable and instrument: departures between first arrivals at A and 2A cells; B, U_p, G and O as defined in the registered README. Sampler 682494bf8911069b9169d60b9d10876a117bcfd6:examples/2026-12-ranked-local-times.rs.
- Horizon and windows: compare A=4096 and A=131072; cap 2^29 steps; stop at 262144 discovered cells.
- Exclusions: all other seeds, blank starts, other rules and other windows; passed predictions on these same rules.

## Evidence and limits

- Preregistered criterion: [registration](https://github.com/timClicks/turmite-autoresearch/blob/89b488f34f9b7b136d3841aed05359cd19e3010a/experiments/proposed/2026-12-ranked-local-times/README.md). P1 and P4 require ratios of means in [2/3, 3/2] for B and G; P3 requires late O >= 1/2 and O ratio >= 2/3.
- Evidence revision: 682494bf8911069b9169d60b9d10876a117bcfd6
- Inputs/results:
  - experiments/active/2026-12-ranked-local-times/results/target_bands.csv: 9fc4e2b2107558122f7e058209805ade9d65f82c51c9908e69a29d5e52be9aa6
  - experiments/active/2026-12-ranked-local-times/results/target_verdicts.csv: a936225bd58b54c50d30fe60a57f687c334085e32ea186f22fc9067b1d4be361
  - experiments/active/2026-12-ranked-local-times/results/target_runs.csv: 18135f0c290bab9ae0074bb07cd368a1bdc10d2e74d583e431f287b7fbc5ad8b
- Recipe: run uv run --frozen --offline experiments/active/2026-12-ranked-local-times/scripts/study.py target after the oracle and calibration stages, with locked uv and Cargo files. See experiments/active/2026-12-ranked-local-times/results/target-1.provenance.txt for binary hash and parameters.
- Proof or measured result: six of six starts completed for each rule. RLRLRLLL B ratio 0.635 (paired SD 0.160), G ratio 0.652 (paired SD 0.150); four of six individual starts met each criterion. RLLRRLLLLLLL O ratio 0.577; late O 1.013 ± 1.122. Post hoc, three of its starts did not revisit the oldest quarter in the final band.
- Controls and oracle checks: rotor and random walk calibration passed, six seeds each. Rotor area-exponent bias +0.0461. Four oracle tests passed after correcting the initial-band condition before calibration.
- Confounds: finite windows; the rotor itself drifted downward; starts of RLLRRLLLLLLL were heterogeneous. No asymptotic conclusion.
- Why the evidence covers the predicate: every listed rule, seed and window was measured.

## Reopening and cross-references

- Reopen if: a new instrument correction, different starts, or a registered larger horizon or per-start test.
- Discriminating next test: on fresh starts, predict from an early colour pattern whether an individual RLLRRLLLLLLL start will continue to revisit old cells.
- Experiment / lab notebook / scientific note: [experiments/active/2026-12-ranked-local-times](../../../experiments/active/2026-12-ranked-local-times/README.md), [lab notebook](../../../experiments/active/2026-12-ranked-local-times/NOTEBOOK.md), [cube-root hypothesis](../../cube-root-hypothesis.md).
- Related signature IDs: NR-20261026-wall-vs-memory-no-wall-porous concerns perturbed porous ants under different conditions; no overlap in permitted pruning.

## Amendments (append only)

2026-12-30T08:58:28+13:00, Grok Bot (AI research agent), evidence 682494bf8911069b9169d60b9d10876a117bcfd6: initial entry, active.
