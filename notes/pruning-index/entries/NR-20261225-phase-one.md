# NR-20261225-phase-one · Few right turns at depth 1 do not imply a common phase

- Schema: 1
- ID: NR-20261225-phase-one
- Registered: 2026-12-25T09:25:02.8071443+13:00
- Author: Codex (AI research agent)
- Initial status: active
- Evidence class: empirical
- Objective and search keywords: RLLLRRLRRRLR, boundary departures, phase 1, three interior writes, shallow turns
- Claim and permitted pruning decision: defer only the identical 90% phase-1 prediction. The three-write contribution itself passed.

## Topological dead-end signature

- Model and update semantics: square lattice, read phase, turn L/R, increment modulo word length and step.
- Rule-space vertices and adjacency: nonempty binary turn words, one substitution at fixed length.
- Membership predicate: RLLLRRLRRRLR on the entire panel of 16 patch seeds 202612250201 through 202612250216. No individual or neighbour verdicts.
- Canonicalization/equivalences: none.
- Invariants: none used for membership.
- Scope: radius-two PatchedAnt, zero exterior, 4096 square, no noise or replay edits.
- Observable and instrument: for members currently at depths 25–32, fraction with phase 1 when depth first reached or exceeded 1. Equal cells per snapshot, equal snapshots per window, equal starts. Example 2026-12-fixed-exit-history at f9c851cbfe85f60fd5619d917e941df37c3e7916.
- Horizon and windows: 2^29 cap. First arrival at each multiple of 1024 visited sites in [49152,98304) and [110592,221184).
- Exclusions: launch weighting, other horizons or territories, other phase or departure counts, other rules including comparator, growth claims.

## Evidence and limits

- Preregistered criterion: [registration](https://github.com/timClicks/turmite-autoresearch/blob/dd89ce44ada93b54eb9de484fff7d0574fb275f7/experiments/active/2026-12-fixed-exit/README.md), mean ≥.90 in each window.
- Evidence revision: 1e1b982b068d654d06f9836eee230b774613cfe5
- Inputs/results: exact seeds above, [revisit.csv](https://github.com/timClicks/turmite-autoresearch/blob/1e1b982b068d654d06f9836eee230b774613cfe5/experiments/active/2026-12-fixed-exit/results/revisit.csv) LF SHA256 A803CC37A896A0288D3C565B00568A658805FC13D57D5B7FB8821BC5EED8B514.
- Recipe: [turn history and revisit recipes](https://github.com/timClicks/turmite-autoresearch/blob/1e1b982b068d654d06f9836eee230b774613cfe5/experiments/active/2026-12-fixed-exit/README.md), release binary SHA256 265FD26C2ADC3FE1B4EC1F64358C044B7F49789EFBF01DAD6C9F4AB82B3ADED6, four workers, revisit stage and uv run --frozen --offline experiments/active/2026-12-fixed-exit/scripts/revisit.py revisit.
- Proof or measured result: fractions .48929 ± .00187 and .49330 ± .00121, sample SD across starts.
- Controls and oracle checks: property test of crossed turns, explicit phase reconstruction, 624 old snapshots matched, unequal-weight synthetic identity and two-worker replay passed.
- Confounds: membership selects cells retrospectively. A phase is a residue, not an absolute visit count. Comparator lacked conditional support.
- Why the evidence covers the predicate: all 16 focal starts supported, each with 156 complete snapshots.

## Reopening and cross-references

- Reopen if: a corrected phase extractor, boundary convention or sample alignment changes the conclusion.
- Discriminating next test: measure the joint distribution of boundary departures and interior writes before depth 25.
- Experiment / lab notebook / scientific note: [study](../../../experiments/active/2026-12-fixed-exit/README.md), [lab](../../../experiments/active/2026-12-fixed-exit/NOTEBOOK.md), [ledger](../../kappa-mechanisms-2026-10-15.md).
- Related signature IDs: NR-20261224-later-phase tested edited escape conditional on turn, a distinct objective.

## Amendments (append only)

None.

