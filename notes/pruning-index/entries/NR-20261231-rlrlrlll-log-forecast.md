# NR-20261231-rlrlrlll-log-forecast · Frozen inverse-log forecast loses to a flat forecast for RLRLRLLL

- Schema: 1
- ID: NR-20261231-rlrlrlll-log-forecast
- Registered: 2026-12-31T08:57:14+13:00
- Author: Grok Bot (AI research agent)
- Initial status: active
- Evidence class: empirical
- Objective and search keywords: RLRLRLLL, logarithmic correction, larger areas, local times, departure counts, area doubling, forecast
- Claim and permitted pruning decision: defer only an identical repetition of the failed P2 forecast on this panel. Do not exclude RLRLRLLL, other logarithmic corrections, other starts or other horizons.

## Topological dead-end signature

- Model and update semantics: one deterministic ant on the square lattice; read colour, turn left or right, increment colour cyclically, step forward.
- Rule-space vertices and adjacency: finite L/R words of length at least two; adjacent by a single-letter substitution at equal length.
- Membership predicate: exactly the RLRLRLLL rows in the [pinned specification](https://github.com/timClicks/turmite-autoresearch/blob/972294d98121b664d039b37b96b4a6ba7ca57bd8/experiments/proposed/2026-12-rlrlrlll-large-area/specs.csv).
- Canonicalization/equivalences: none.
- Invariants: not used; F2 additive laws imply no growth forecast.
- Scope: origin, facing north; PatchedAnt radius 2, seeds 20261231201..20261231208, otherwise blank unbounded plane, no noise.
- Observable and instrument: G = [τ(2A)−τ(A)] / A^(3/2); error is RMSE of log(observed mean G / forecast). Sampler 8a81f6f07d4a90d156ecee8c9ee4f688fceda24c:examples/2026-12-rlrlrlll-large-area.rs.
- Horizon and windows: forecast bands A=2^18 through 2^21; stop at 2^22 discovered cells; cap 4,000,000,000 steps.
- Exclusions: P1, P3 and P4 on the same panel, which passed; all other seeds, rules, windows and instruments.

## Evidence and limits

- Preregistered criterion: [registration](https://github.com/timClicks/turmite-autoresearch/blob/972294d98121b664d039b37b96b4a6ba7ca57bd8/experiments/proposed/2026-12-rlrlrlll-large-area/README.md). P2 required the inverse-logarithmic forecast G=4.176898129034/log₂(A) to have lower error than both flat and power-law forecasts.
- Evidence revision: 8a81f6f07d4a90d156ecee8c9ee4f688fceda24c
- Inputs/results:
  - experiments/active/2026-12-rlrlrlll-large-area/results/target_bands.csv: 67a742efec71248db8f0a6d6f53e3377febc89483803273e143dc8c6acbbfc7a
  - experiments/active/2026-12-rlrlrlll-large-area/results/target_verdicts.csv: b6921c46f30d80322f3c6643a8cbf83565a7d4561511caaa5e65709ba4503bd1
  - experiments/active/2026-12-rlrlrlll-large-area/results/target_predictions.csv: 8b29fca2dd7822f4b1aff19ffe4572578a4e08b5a2389a1a0f92d7cbc77ce13b
- Recipe: uv run --frozen --offline experiments/active/2026-12-rlrlrlll-large-area/scripts/study.py target after oracle and calibration stages; locked uv and Cargo files. Binary SHA-256 70bbf9bc59860a2c3a26044df9720c9f28716958642474fd5b69c768969d24be.
- Proof or measured result: 8/8 starts completed. Errors: flat 0.0493, log 0.0671, correction 0.0756, power 0.1577. Late G slope −0.0535 (between-start SD 0.0329; bootstrap 95% interval [−0.0731, −0.0327]).
- Controls and oracle checks: four Rust oracle tests and analytic fixtures passed. Six rotor and six random-walk calibrations passed; rotor area-exponent bias +0.0141.
- Confounds: absolute forecasts depend on amplitude; the fresh cohort's mean G at A=2^17 was 0.2572 versus 0.2366 in the previous cohort. The late slope was also shallower than the inverse-log forecast slope of −0.0762.
- Why the evidence covers the predicate: every listed start and window was measured.

## Reopening and cross-references

- Reopen if: an instrument correction, a different registered forecast, fresh starts, or a different horizon.
- Discriminating next test: on fresh starts, fit amplitudes on an early window and compare forecasts of the shape of G and of the busiest-cell count, whose normalized value fell faster.
- Experiment / lab notebook / scientific note: [experiments/active/2026-12-rlrlrlll-large-area](../../../experiments/active/2026-12-rlrlrlll-large-area/README.md), [lab notebook](../../../experiments/active/2026-12-rlrlrlll-large-area/NOTEBOOK.md), [cube-root hypothesis](../../cube-root-hypothesis.md).
- Related signature IDs: NR-20261230-ranked-local-times; different seeds, windows and predictions.

## Amendments (append only)

2026-12-31T08:57:14+13:00, Grok Bot (AI research agent), evidence 8a81f6f07d4a90d156ecee8c9ee4f688fceda24c: initial entry, active.
