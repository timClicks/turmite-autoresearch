# Can a finite ant sustain aperiodic drift?

Started 2026-12-18 19:49 NZDT at 68aaee2e, including 39bad77b.
Deductive target, before measuring anything on traces. Prove that
positive limsup displacement divided by elapsed time forces an eventual
translating highway. Try to defeat this with sparse deep excursions,
without assuming a fixed target, strip, or limit direction.

## Pruning-index preflight

At 68aaee2e76979485c78151d5e44596b434b32671 ran `git rev-parse HEAD`,
`rg --files notes/pruning-index/entries`, inspected all titles and
membership predicates and ran `rg -ni 'LLRLRL|crossing sequence|ballistic|aperiodic|retained radius|square-ring|RLRLLL|RRLL' notes/pruning-index/entries`.
NR-20261218-bounded-passage-delays rules out a bounded design. Skip that
search, keep the port as a control. NR-20261022-additive-laws-order-blind,
NR-20261025-crawler-window-single-letter, NR-20261205-excursion-linear-scale
and NR-20261026-wall-vs-memory-no-wall-porous address laws, mutations,
boundary times or noise. No matching exclusion for the unbounded geometry.
Proceed with analysis and small controls. No census rerun.
