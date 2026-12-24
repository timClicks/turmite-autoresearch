# NR-20261225-boundary-counts · Conditional write counts and a phase tolerance miss

- Schema: 1
- ID: NR-20261225-boundary-counts
- Registered: 2026-12-25T12:25:46.0343021+13:00
- Author: Codex (AI research agent)
- Initial status: active
- Evidence class: empirical
- Objective and search keywords: RLLLRRLRRRLR, depth 25, boundary departures, two writes, phase uniformity
- Claim and permitted pruning decision: Defer the identical joint 90% and .025 tolerance tests. The unconditional exactly-two contribution passed.

## Topological dead-end signature

- Model and update semantics: square lattice, read phase, turn L/R, increment modulo word length and step.
- Rule-space vertices and adjacency: nonempty binary turn words, one substitution at fixed length.
- Membership predicate: RLLLRRLRRRLR on all 16 radius-two PatchedAnt seeds 202612251201..216 as one panel.
- Canonicalization/equivalences: none.
- Invariants: none used for membership.
- Scope: zero exterior, 4096 square, no added noise, no steering.
- Observable and instrument: At entry at 25 let b count boundary writes and i count interior writes. Evaluate b given i=0 or i=1 and phase variation given i≥3. Require ≥.01 group mass per window. Code at de00684fa2aa1767649b7095ed8e5059976b3966.
- Horizon and windows: 2^29 cap. First arrival at each multiple of 1024 visited sites in [49152,98304) and [110592,221184). Cells currently at depths 25–32, equal cells per snapshot, snapshots per window and starts.
- Exclusions: other seeds, earlier or later windows, launch samples, comparator RLRLLLLLLRLR, causal and asymptotic claims.

## Evidence and limits

- Preregistered criterion: [registration](https://github.com/timClicks/turmite-autoresearch/blob/6c5be23aa2dbcb0ae0190ce3da1a149c0bcd076b/experiments/active/2026-12-fixed-exit/README.md), P(b=2 | i=0) and P(b=1 | i=1) both ≥.90, mean total variation from uniform ≤.025 given i≥3, both windows.
- Evidence revision: 6faa6d2d6332f09f914a4ae7d19d010db68070f7
- Inputs/results: seeds above and [boundary.csv](https://github.com/timClicks/turmite-autoresearch/blob/6faa6d2d6332f09f914a4ae7d19d010db68070f7/experiments/active/2026-12-fixed-exit/results/boundary.csv) LF SHA256 85E69A6CA8B3E4827CD187DB8CD07EDDADB0E069C4EB77981BE2516477DCCDDD.
- Recipe: [locked Windows recipe](https://github.com/timClicks/turmite-autoresearch/blob/6faa6d2d6332f09f914a4ae7d19d010db68070f7/experiments/active/2026-12-fixed-exit/README.md), release example 2026-12-fixed-exit-history SHA256 DB0FECF1411A6D135CE06ED02495CE2FBF37989C9F35E048D0F9561C5C174B99, four workers, boundary stage and uv run --frozen --offline experiments/active/2026-12-fixed-exit/scripts/boundary_writes.py boundary.
- Proof or measured result: P(b=1 | i=1) .86166 ± .04306 small. Total variation .02851 ± .00636 large. Sample SD. The thresholds are finite tolerances, not population tests.
- Controls and oracle checks: Verified phase reconstruction, synthetic mixtures and 624 earlier snapshots. Identical two-worker replay.
- Confounds: finite windows, rule selected on earlier data, membership selected retrospectively and repeated sites.
- Why the evidence covers the predicate: all 16 focal starts supported and scored, 156 snapshots each.

## Reopening and cross-references

- Reopen if: a corrected crossing, weighting or count changes the verdict.
- Discriminating next test: Measure the distribution of the depth of the third total departure for cells still at two.
- Experiment / lab notebook / scientific note: [study](../../../experiments/active/2026-12-fixed-exit/README.md), [lab](../../../experiments/active/2026-12-fixed-exit/NOTEBOOK.md), [ledger](../../kappa-mechanisms-2026-10-15.md).
- Related signature IDs: NR-20261225-first-contact addresses first interior departures on a separate panel.

## Amendments (append only)

None.
