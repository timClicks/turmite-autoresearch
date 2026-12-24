# How much time does a shifted RRRLL ant spend near a new record?

## Question and registration

2026-12-25 12:43 (+1300), base 4c273d0. Q19/Q25, following the
[slow cohort](../2026-11-survivor-slow-growers/README.md#2026-12-25--what-is-now-known-about-rrrll).
Use RRRLL at uniform phase 0 as the positive control and phases 1 to 4
(RRLLR, RLLRR, LLRRR, LRRRL). The last two appear as RRLLL and RLLLR
under reflection in the census. Run the actual rotations so the right face
always has the same meaning. F2 factors are 2,20,20 for each. See recipe below.

In east/south coordinates take the NW corner of the face on the right of
the incoming edge. Start at face 0. Face graph distance equals the maximum
coordinate difference. At **each first hit** of face radius m by time 2^28,
stop at T, count pre-turn faces at times 0 to T−1. Let H(d) count distances
at least d from home and B(j) count distances at most j from the hit face.

* P1. For every shift, 50 H(d) ≤ 49 H(d−1) for 1 ≤ d < m.
* P2. For every shift, 50 B(j) ≤ 49 B(j+1) for 1 ≤ j < m.
* P3. Allow local bursts. On both tests replace one layer by four
  (d−4 for 4 ≤ d < m and j+4 for 1 ≤ j ≤ m−4), keeping 49/50.
  Predict no violation on either test for any shift.

One strict reverse inequality fails the respective prediction. Check each
applicable pair separately. A zero denominator has zero numerator. Use integer
comparisons. If either four-layer condition holds forever, iteration from
H(m−1) ≥ 1 or B(1) ≥ 1 forces logarithmic spread as an upper bound.
The motivation is that early crossings may redistribute motion locally while
leaving the cost of supplying the next few layers intact. A competing mechanism
is a burst sustained by newly available left turns on a growing set of sites.
Miller's phase-zero argument predicts both unit tests for the control.
Do not infer a universal bound from finite success.

## Pruning-index preflight

At 4c273d0520aec6c95c378f24f31b3ea117f54efe, ran `rg --files notes/pruning-index/entries`,
read titles and membership predicates and ran `rg -i -l 'RRRLL|RRLLR|RLLRR|LLRRR|LRRRL|RRLLL|RLLLR|logarithm|layer contraction|face crossing' notes/pruning-index/entries`.
No matching signature for a record-stop contraction test. Text hits (IDs with NR- prefix)
20261025-kappa-exposure-classes-exposed-edge, 20261026-wall-vs-memory-no-wall-porous,
20261205-excursion-linear-scale, 20261218-nine-letter-swap, 20261218-seven-slow-comparisons,
20261224-contour-traffic, 20261224-depth-shuffle, 20261224-fixed-exit-disk,
20261224-later-phase, 20261224-profile-forecast, 20261224-shallow-score and
20261225-phase-one refer to longer words or prescribed panels. NR-20261218-record-time
addresses asymptotically fast non-highways. NR-20261022-additive-laws-order-blind
covers the F2 fingerprint, not occupation. Run all five separately on blank boards,
north, origin, through 2^28 moves each, single CPU, deterministic, no seeds or exclusions.
No repeat fits, hazard estimates or classification tests.

## Recipe

```sh
uv sync --frozen
uv run --frozen experiments/_lib/lawmod.py RRRLL RRLLR RLLRR LLRRR LRRRL --family F2
```

## Additional registration before the panel

2026-12-25 12:47 (+1300), c0094d9. [Expanding balls](PROOF.md) give an
area-independent allowance K_p(j). P4 asks whether even the largest record
reached by each walk at the budget has B(j) > K_p(j) somewhere in
1 ≤ j ≤ floor(m/2). Predict yes for phase zero and no for each rotation,
since even the centre allowance for a shift approaches a million ticks.
A single different verdict fails the prediction. Report the largest signed
excess and its radius. This is a check on the usefulness of the sufficient
condition at this budget. It cannot test its eventual validity. Same inputs
and preflight, no new sweep.

## 2026-12-25 12:48 (+1300) · Follow-up on the crossing count

P1–P3 held at all recorded stops. Before replaying, distinguish the two
steps in [Miller's proof](https://github.com/josh150/rrrll-logarithmic-growth/blob/a113641a1e73fc54e25b547cce4722e2f3e37c6a/PROOF.md).
For each original unit pair (S, S⁺), let C count left turns on edges incident
to S, I count all reads there, V count time in S and U time in S⁺.
Test 5C ≤ 2I, 5C ≤ 2U and 20V ≤ 49C. The last two imply 50V ≤ 49U.
The first inequality is stronger than the second because I ≤ U.

P5. Predict 20V ≤ 49C in every case (parity survives all shifts).
For the middle inequality predict no exceptions for RRLLR, but at least
one for each of RLLRR, LLRRR and LRRRL, pooling both geometries per word.
RRLLR initially requires two rights and might have enough spare reads in
the next layer. In both L-first rotations the first two moves already give
two crossings at radius two, a known check, not a blind prediction.
Report the stronger first inequality descriptively. Require zero violations
of all three for RRRLL. One wrong word verdict fails P5.

At ff88cb26f67dc9eaa3d4af4344e7f9b3a1faf2e7 repeated the preflight above adding `|crossing fraction`.
Same candidate IDs and predicates (index unchanged), no matching exclusion.
Replay the identical five starts through 2^28 once to collect the missing
edge counts and compare every original row. No new words, horizons or seeds.
