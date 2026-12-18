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

### 2026-12-18 19:51 +1300 · a5d68ed0 · surprise

One retreat of depth d can spoil at most min(M, (d-b) positive part)
starts within its block of M levels. This is exactly the part of the
depth interval in (b,b+M]. Take the next b equal to b+M. This avoids
assuming uniform integrability of the passage durations. For a strip,
feed just the rightward crossings into an initially blank half-plane.

### 2026-12-18 19:51 +1300 · a5d68ed0 · observation

Checked archive L5, in particular lean/{Model,L4Data,Plane,PlaneForever}.lean.
The ideal phase-zero RLRLLL window with m=2 returns after three cycles
with offset (-9,-3), extending the bulk by six. Summing clockQ gives
3034+216j for triple j. This answers the weaker motion question already.
The arbitrary real blank-start apron is outside the proof. Checked Hennie,
Jeandel, Ke, Gajardo et al., Lutfalla and rotor range for scope. No priority claim.

### 2026-12-18 19:54 +1300 · a5d68ed0 · decision

Wrote PROOF.md including the disjoint-depth inequality, crossing bound,
slow counter contrast and autonomous west-record observer for the ideal
sweeper. Registered P1/P2 on the same two rules and synthetic controls.
No new sweep or change of scope. Use the sparse archive and verify the
phase-zero seed literally. No asymptotic classification from finite data.
