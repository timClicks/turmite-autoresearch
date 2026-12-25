# NR-20261225-first-contact · A missed first contact explains only half of the third-write decline

- Schema: 1
- ID: NR-20261225-first-contact
- Registered: 2026-12-25T12:21:14.5735074+13:00
- Author: Codex (AI research agent)
- Initial status: active
- Evidence class: empirical
- Objective and search keywords: RLLLRRLRRRLR, depth 25, first contact, third visit, exposure time
- Claim and permitted pruning decision: Defer only the identical 75% prediction for first departures. The equal-time result was positive.

## Topological dead-end signature

- Model and update semantics: square lattice, read phase, turn L/R, increment modulo word length and step.
- Rule-space vertices and adjacency: nonempty binary turn words, one substitution at fixed length.
- Membership predicate: RLLLRRLRRRLR on all 16 radius-two PatchedAnt seeds 202612251101..116 as one panel.
- Canonicalization/equivalences: none.
- Invariants: none used for membership.
- Scope: zero exterior, 4096 square, no added noise, no steering.
- Observable and instrument: Small minus large probability of at least one versus at least three departures at depths 1–24. Code at f94b62a21f3562af975bcaa1b2fad9d528a8f0de.
- Horizon and windows: 2^29 cap. First arrival at each multiple of 1024 visited sites in [49152,98304) and [110592,221184). Cells currently at depths 25–32, equal cells per snapshot, snapshots per window and starts.
- Exclusions: other seeds, earlier or later windows, launch samples, comparator RLRLLLLLLRLR, causal and asymptotic claims.

## Evidence and limits

- Preregistered criterion: [registration](https://github.com/timClicks/turmite-autoresearch/blob/1ad34849a264b27a0a86d7e8d2745665bfb61ff5/experiments/active/2026-12-fixed-exit/README.md), first decline ≥75% of positive third decline.
- Evidence revision: db31e438369f33a44d56357983757f75c9e21a59
- Inputs/results: seeds above and [exposure.csv](https://github.com/timClicks/turmite-autoresearch/blob/db31e438369f33a44d56357983757f75c9e21a59/experiments/active/2026-12-fixed-exit/results/exposure.csv) LF SHA256 B11F6478F2E17DE8755E51F28770964DC3F79B69D306A35202502BF01001B2D5.
- Recipe: [locked Windows recipe](https://github.com/timClicks/turmite-autoresearch/blob/db31e438369f33a44d56357983757f75c9e21a59/experiments/active/2026-12-fixed-exit/README.md), release example 2026-12-fixed-exit-time SHA256 6782BDAB533DEC476994E38B07DA513067567E05B885E11C583E42A1215CCC19, four workers, exposure stage and uv run --frozen --offline experiments/active/2026-12-fixed-exit/scripts/exposure.py exposure.
- Proof or measured result: First drop .088126 ± .057195 versus .173438 ± .112885 third, sample SD. Ratio of means 50.8%.
- Controls and oracle checks: Online depth property test, all-pairs toy and 624 prior membership and third-count comparisons passed. Two-worker replay identical.
- Confounds: finite windows, rule selected on earlier data, membership selected retrospectively and repeated sites.
- Why the evidence covers the predicate: all 16 focal starts supported and scored, 156 snapshots each.

## Reopening and cross-references

- Reopen if: a corrected crossing, weighting or count changes the verdict.
- Discriminating next test: Compare the absolute number of boundary departures in the zero and one groups.
- Experiment / lab notebook / scientific note: [study](../../../experiments/active/2026-12-fixed-exit/README.md), [lab](../../../experiments/active/2026-12-fixed-exit/NOTEBOOK.md), [ledger](../../kappa-mechanisms-2026-10-15.md).
- Related signature IDs: NR-20261225-phase-one concerns phase rather than arrival probability.

## Amendments (append only)

None.
