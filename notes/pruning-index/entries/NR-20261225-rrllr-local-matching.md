# NR-20261225-rrllr-local-matching · Local crossing shortages and a failed shuffle prediction

- Schema: 1
- ID: NR-20261225-rrllr-local-matching
- Registered: 2026-12-25T13:53+13:00
- Author: Codex (AI research agent)
- Initial status: active
- Evidence class: empirical
- Objective and search keywords: RRLLR local cancellation, matching radius, parity shuffle, crossing budget, signed excess.
- Claim and permitted pruning decision: defer identical P8 and P9 trials and the direct counterexample to all-time exact two-hop matching. No rule exclusion.

## Topological dead-end signature

- Model and update semantics: one square-lattice ant, rotate according to colour, increment modulo five, step.
- Rule-space vertices and adjacency: five-letter binary words with cyclic shift edges. Only the literal word RRLLR belongs.
- Membership predicate: same blank start and either (i) one-hop 99c−40i cancellation at every first face record through 2^30, (ii) two-hop 5c−2i cancellation at every time including 1113894, or (iii) the complete P9 shuffled panel with its original majority threshold.
- Canonicalization/equivalences: none.
- Invariants: W = (0,2,4,6,3) in absolute RRRLL phases. RRLLR starts at phase one. P9 preserves crossing parity, read support and the multiset of (reads,crossings) at each outer face radius.
- Scope: north at origin, blank plane, no noise. Bounded grid 512 square with assertion. P9 shuffles saved counts within (radius, crossing parity) using PCG64 seeds 2026122501 through 2026122532.
- Observable and instrument: i reads, c lefts, positive balances covered once by negative ones using integral flow in the line graph of accessible faces. See [derivation](https://github.com/timClicks/turmite-autoresearch/blob/206900b41c37ee2a3900a987dab60959ca042ea4/experiments/active/2026-12-rrrll-shifts/PROOF.md).
- Horizon and windows: (i) all 25 first records, (ii) first singleton failure through 2^24, (iii) m=18..25 nested within each shuffle seed.
- Exclusions: other words or starts, larger distances, additive slack, all-time relaxed matching, record-only two-hop claims, radial inequalities and growth.

## Evidence and limits

- Preregistered criterion: [P8](https://github.com/timClicks/turmite-autoresearch/blob/f68aa82a2bdc7c6371d90323cffa07bc21ac2bbc/experiments/active/2026-12-rrrll-shifts/README.md) no misses. [P9 and P10](https://github.com/timClicks/turmite-autoresearch/blob/17f55e302074bd4dd8458c72a9ad11773422f634/experiments/active/2026-12-rrrll-shifts/README.md) >128 failures and at least one exact singleton failure respectively.
- Evidence revision: 206900b41c37ee2a3900a987dab60959ca042ea4
- Inputs/results: [sites.csv](https://github.com/timClicks/turmite-autoresearch/blob/206900b41c37ee2a3900a987dab60959ca042ea4/experiments/active/2026-12-rrrll-shifts/results/sites.csv) f80e5afc64ef3110abe8c5a5c2db5b7c31d985cbcbfa97236e1da431391ac491, [matching.csv](https://github.com/timClicks/turmite-autoresearch/blob/206900b41c37ee2a3900a987dab60959ca042ea4/experiments/active/2026-12-rrrll-shifts/results/matching.csv) a6050f845e598297baa186b4ed03ad2a0790ca2dadc86b746cea39d33d9d9bc8, [singleton.csv](https://github.com/timClicks/turmite-autoresearch/blob/206900b41c37ee2a3900a987dab60959ca042ea4/experiments/active/2026-12-rrrll-shifts/results/singleton.csv) c13061d66ca6e769e3f97f52b25582d7134b804af6d1fcadd42521185779972d, [shuffle.csv](https://github.com/timClicks/turmite-autoresearch/blob/206900b41c37ee2a3900a987dab60959ca042ea4/experiments/active/2026-12-rrrll-shifts/results/shuffle.csv) 28165f6023119f53a0e61776fffa44a603ff74bce6e28d89902437872f9b9e0e. SHA-256 of LF text.
- Recipe: [P6–P11 commands and binary hashes](../../../experiments/active/2026-12-rrrll-shifts/README.md#reproduction-for-p6p11). From the evidence revision run `uv run --frozen experiments/active/2026-12-rrrll-shifts/scripts/witnesses.py` for both deterministic shortfalls.
- Proof or measured result: P8 missed eight records. At t=45630, (−7,−2) needs 36 and has 14. At t=1113894, (0,2) needs two and has one for exact two-hop matching. No P9 failures in 256 cases, seed-mean failure fraction and between-seed sample SD both zero.
- Controls and oracle checks: RRRLL zero demand. Flow against exhaustive small cuts, sparse oracle against incremental counters, independent [direct replay](https://github.com/timClicks/turmite-autoresearch/blob/206900b41c37ee2a3900a987dab60959ca042ea4/experiments/active/2026-12-rrrll-shifts/scripts/witnesses.py), [worst-case permutation](https://github.com/timClicks/turmite-autoresearch/blob/206900b41c37ee2a3900a987dab60959ca042ea4/experiments/active/2026-12-rrrll-shifts/scripts/adversary.py) creates a shortage in every tested shell panel.
- Confounds: one deterministic walk, nested stops. Shuffled states may be unreachable. Null result does not imply angular independence.
- Why the evidence covers the predicate: two exact single-site witnesses defeat the specified universal inequalities. Only the measured panel bears on the P9 threshold.

## Reopening and cross-references

- Reopen if: altered costs, radius, slack, record selection, shuffle conditioning or implementation correction.
- Discriminating next test: bound signed incident sums directly without angular pairing.
- Experiment / lab notebook / scientific note: [README](../../../experiments/active/2026-12-rrrll-shifts/README.md), [log](../../../experiments/active/2026-12-rrrll-shifts/NOTEBOOK.md), [Q19/Q25](../../open-questions-hypotheses.md).
- Related signature IDs: NR-20261225-shift-crossings concerns three different words.

## Amendments (append only)

None at registration.
