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

## Registration · 2026-12-18 19:54 NZDT, a5d68ed0

[Deductive result](PROOF.md). The proof requires no sampling. Try to
catch mistakes with a separate trace analysis. Use the archived sparse
c1_ant simulator and verify its inputs and poses. No RNG for ant starts.

* For reads at 0,…,H−1, link consecutive visits a < b if the departure
  at a writes nonzero. At each pre-read cut a < t ≤ b, measure number
  of links, farthest Manhattan distance, largest full return span b−a,
  and overlap (sum of unordered simultaneous pairs over cuts). Count
  unread initial colours separately, and report the number of live
  writes still unresolved at H. Compare H and H/2 on identical cuts.
* Gate on exact agreement with brute force at every cut on short
  synthetic paths including erasure, overlapping intervals, straight,
  out-and-back and random walk. Check censor monotonicity. Validate the
  archived seed against the Lean table and six-cell poses against the
  paper. No fit, no distributional inference. One CPU, under a million
  ant updates. Stop on gate failure and record repairs.
* LLRLRL paper seed and seed plus compact program 01101001 (j from
  zero, see paper §5), H=65536. P1. For pure at t=23000,…,23999
  the three link statistics repeat after 220 and the radius is < 32.
  For the program at pre-slot cut 22621 there are exactly eight
  observed pending seed cells. Predict the program breaks at least
  one of the three equalities at lag 220 within that same window.
  Predict no difference between H/2 and H for either run on that window.
* RLRLLL ideal C(2,0), H=131072. P2. The triple joins in PROOF §5
  through H match. On cuts [H/4,H/2) the minimum witnessed radius
  exceeds the maximum pure-window radius, and extending H/2 to H raises
  at least one radius. A single failure rejects the respective conjunct.
  Inspect overlap and span descriptively. No other specs or exclusions.
  These tests check the instrument and finite predictions, never
  classify unknown tails. The census archive already supplies the
  growing sweeper (Q8) and warns of board-induced false positives
  (Q19). No long open-ended candidate search is needed.

### 2026-12-18 19:55 +1300 · 3b52751c · decision

Concurrent work appeared during the investigation. Repeated the index
listing and same search (rg -il with the original expression) at
3b52751c9906abc38d11d535c0364a33133ce375. Same hits plus
NR-20261218-positive-speed-retrieval. Its [tilted-cut proof](../../archive/2026-12-05-llrlrl-highway/FORWARD-SPEED.md)
agrees with the record argument in the plane. The review's two-entry
example has unbounded transverse offsets, outside the strip bound.
Skip positive-speed searches. Keep P1/P2 unchanged as finite controls
and examine the stronger rate bound separately.
