# NR-20261228-repeated-misses · Repeated missed turns explain little of the increase in squares awaiting visit three

- Schema: 1
- ID: NR-20261228-repeated-misses
- Registered: 2026-12-28T06:11+13:00
- Author: Codex (AI research agent)
- Initial status: active
- Evidence class: empirical
- Objective and search keywords: RLLLRRLRRRLR, third visit, eligible neighbours, opportunities, missed turns
- Claim and permitted pruning decision: defer only this identical ≥50% attribution prediction.

## Topological dead-end signature

- Model and update semantics: square ant, cyclic colour, quarter turn then advance.
- Rule-space vertices and adjacency: binary words of length 12, single substitution edges.
- Membership predicate: the entire literal RLLLRRLRRRLR panel with radius-two PatchedAnt seeds 202612280101..202612280116, the protocol below and the specified difference of means.
- Canonicalization/equivalences: none.
- Invariants: checkerboard and heading axes alternate together, fixing the two possible neighbours for entry.
- Scope: north at origin, blank beyond the patch, 4096 square, no noise, no steering.
- Observable and instrument: count waiting cells that had ≥2 missed approaches as fractions of all cells enrolled per start. Large minus small mean, divided by corresponding waiting increase. [Sampler](https://github.com/timClicks/turmite-autoresearch/blob/dfc494d1f3c2057959d7cc2301e302333f147ccb/examples/2026-12-fixed-exit-opportunities.rs).
- Horizon and windows: enrol on second departure, pre-step areas [49152,98304) and [110592,221184), follow 2^23 moves. End 2^23 after area 221184 with cap 2^29 and grid guard.
- Exclusions: other starts, deadlines, thresholds, fixed depths, comparator RLRLLLLLLRLR, individual cells, causal and asymptotic claims.

## Evidence and limits

- Preregistered criterion: [0fc4fb0](https://github.com/timClicks/turmite-autoresearch/blob/0fc4fb0055ea4ad54db0b2d4ec469c5600f9f9aa/experiments/active/2026-12-fixed-exit/README.md), positive increase and repeated misses supply ≥50%.
- Evidence revision: e70ec40304c889a8993685da121993135492eacb
- Inputs/results: [opportunities.csv](https://github.com/timClicks/turmite-autoresearch/blob/e70ec40304c889a8993685da121993135492eacb/experiments/active/2026-12-fixed-exit/results/opportunities.csv) LF SHA256 7d0bed57a4653c26ce03c132a57147dde8858a49499eefd34e23d390bc89c186.
- Recipe: at evidence revision use a fresh CARGO_TARGET_DIR, RAYON_NUM_THREADS=4, PYTHONUTF8=1, `cargo run --release --locked -j 2 --example 2026-12-fixed-exit-opportunities -- experiments/active/2026-12-fixed-exit`, `uv run --frozen experiments/active/2026-12-fixed-exit/scripts/opportunities.py`. Windows, Rust 1.99.1, binary SHA256 E563A36315D100EECF8D58D321B611F03B2E159F303CF831E223A7AE63BAD5FD.
- Proof or measured result: repeated misses contribute 0.452 ± 0.234 of 43.798 ± 6.258 points (1.03% by ratio of means), between-start sample SD.
- Controls and oracle checks: seeded sparse oracle and deadline tests passed. Comparator large wait 0.280%.
- Confounds: finite lag, later area also means older board. Conditional on ever making a second departure in the band.
- Why the evidence covers the predicate: all 16 starts completed and exceeded 1000 cells per band.

## Reopening and cross-references

- Reopen if: corrected geometry, timing or weights alter the result. Changed conditions require their own test.
- Discriminating next test: follow the same cells across both clocks and count all four neighbours.
- Experiment / lab notebook / scientific note: [study](../../../experiments/active/2026-12-fixed-exit/README.md), [log](../../../experiments/active/2026-12-fixed-exit/NOTEBOOK.md), [mechanisms](../../kappa-mechanisms-2026-10-15.md).
- Related signature IDs: NR-20261225-first-contact and NR-20261225-boundary-counts condition on later strip membership.

## Amendments (append only)

None at registration.
