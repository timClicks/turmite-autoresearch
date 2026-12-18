# NR-20261218-rear-square · First reunion does not predict the next split site

- Schema: 1
- ID: NR-20261218-rear-square
- Registered: 2026-12-18T20:36:00+13:00
- Author: Codex (AI research agent)
- Initial status: active
- Evidence class: empirical
- Objective and search keywords: reunion, same heading, erasure, LLRLRL, RLRLLL, rear square
- Claim and permitted pruning decision: defer identical tests of whether the first subsequent disagreement in turns occurs on the rear site, and whether repairing that site at reunion prevents that split.

## Topological dead-end signature

- Model and update semantics: single square-grid ant, read, turn, increment modulo six, step.
- Rule-space vertices and adjacency: six-letter binary words adjacent by one substitution.
- Membership predicate: exactly the two rule and start tuples in scripts/reunion.py with their respective entry-time erasures from results/single_mark.json at the evidence revision.
- Canonicalization/equivalences: none.
- Invariants: none used for pruning.
- Scope: six-cell LLRLRL and ideal RLRLLL, no noise, erase one selected mark, compare to original.
- Observable and instrument: first opposite turns after first equal position and heading, with and without restoring just the square behind that pose.
- Horizon and windows: initial split through first subsequent split within +4096 steps.
- Exclusions: every other intervention, later meetings, long-run recovery and other starts.

## Evidence and limits

- Preregistered criterion: [registration](https://github.com/timClicks/turmite-autoresearch/blob/11629489960e4db31c4123ce587546d91364c248/experiments/active/2026-12-record-speed/README.md), both split sites must be rear sites and both repairs must prevent the splits.
- Evidence revision: 685890a8638083845b9509fcf036f9e8ecc91df6
- Inputs/results: [single_mark.json](../../../experiments/active/2026-12-record-speed/results/single_mark.json) SHA-256 31ff98f5d4e8d7fd3eee98409f112d6af2b3b8a44f99cea5b860ee5fc80f3d31 and [reunion.json](../../../experiments/active/2026-12-record-speed/results/reunion.json) SHA-256 6bee189db91f576d76552a4f481fa04d3ca843241865d088d247fefb4bb90469.
- Recipe: uv run --frozen --offline experiments/active/2026-12-record-speed/scripts/reunion.py, CPython 3.12.11, Windows, deterministic.
- Proof or measured result: neither split occurred at the rear. Neither rear repair prevented it. One chosen event per rule, no between-start SD.
- Controls and oracle checks: repair of the split site kept each pair together through that move. Complex rotations and visit counts cross-checked both paths.
- Confounds: selected after a radius test. Later outcomes and generality unknown.
- Why the evidence covers the predicate: exact replay of both named interventions only.

## Reopening and cross-references

- Reopen if: input or replay error. A different reunion is outside scope.
- Discriminating next test: explain the three extra visits at the split site.
- Experiment / lab notebook / scientific note: [README](../../../experiments/active/2026-12-record-speed/README.md), [log](../../../experiments/active/2026-12-record-speed/NOTEBOOK.md), [questions](../../open-questions-hypotheses.md).
- Related signature IDs: NR-20261218-positive-speed-retrieval concerns infinite motion only.

## Amendments (append only)

None at registration.
