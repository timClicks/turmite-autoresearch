# Lab notebook · record speed

### 2026-12-18 19:49 +1300 · 68aaee2e · intent

Audit the six-cell obstruction from 39bad77b. Try to break the rare
excursion proposal by looking at first visits to successive coordinate
levels. A future that wanders behind a record is the difficult case.
No trace measurements yet.

### 2026-12-18 19:49 +1300 · 68aaee2e · decision

Index 68aaee2e76979485c78151d5e44596b434b32671. Listed all files, read
titles and predicates, searched with rg -ni
`LLRLRL|crossing sequence|ballistic|aperiodic|retained radius|square-ring|RLRLLL|RRLL`.
NR-20261218-bounded-passage-delays covers bounded fixed strides. Skip
that search, retain calibration. NR-20261022-additive-laws-order-blind,
NR-20261025-crawler-window-single-letter, NR-20261205-excursion-linear-scale
and NR-20261026-wall-vs-memory-no-wall-porous concern different objectives
(laws, birth cost, boundary durations, noise). No signature for unbounded
passages at positive speed. Proceed with proof and small deterministic
controls only. No sweep. The census lead in Q8 already has a growing-height
RLRLLL model, worth using as a slow control.

### 2026-12-18 19:49 +1300 · 68aaee2e · observation

Default uv cache and then existing .venv inaccessible. Synced frozen
in target/record-env with the checkout's offline cache. Ran
`uv run --frozen experiments/_lib/lawmod.py LLRLRL RLRLLL --family F2`.
Same factors (2,2,2,12,12), as expected. The proof will need no invariant.

### 2026-12-18 19:49 +1300 · 68aaee2e · interpretation

The erasure proof looks sound. At a first record, only the last b levels
could have written in its forward half-plane starting b behind it, beyond
the seed. If a cheap such history repeats, the intervening block must
retreat deeper or pump forever. Charge each retreat only for records
within a scale-dependent distance. Disjoint depth bands should prevent
charging one huge retreat at every scale.
