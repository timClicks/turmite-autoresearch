# A common contraction in two crossing regimes

2026-12-25 · Partial result for the [conjecture](../../../blog/_posts/2026-12-25-five-ants-one-inequality.md).
The middle regime remains open. This is a mathematical argument using
Miller's local estimate as an input. It has not been formalised in Lean.

## Setting and conclusions

Use any of the five literal rotations, starting north at the origin on a
blank infinite plane. Count the faces on the right of the incoming heading.
Write H(d,T) for pre-turn time at face distance at least d from home in
the first T moves, and fix d ≥ 0. Set

    S = {faces at distance ≥ d+1}
    V = H(d+1,T),   U = H(d,T),   B = U−V.

Let C count left turns across edges touching S, including internal, entry
and exit crossings. Each site is an edge between two accessible faces.
A left crosses that edge. A right stays on its face. The face graph is a
square grid rotated through 45 degrees, with the maximum coordinate
difference as its graph distance in the original coordinates.

**Theorem 1.** For every d and T, for all five starts,

    C ≤ 2U/5    implies   V ≤ (49/50) U + 7,
    C ≥ 5U/6    implies   V ≤ (71/72) U.

Thus a single bound V ≤ (71/72) U + 7 holds in the union of these
regimes. The upper regime includes the first four moves of both L-first
words at d=0. It need not persist. No division is needed when U=0.

**Theorem 2.** For these starts the full conjecture is equivalent to
either of two uniform counting bounds below. Both take the form
count ≤ A B + D with fixed finite nonnegative A,D.

1. Count distinct faces in S reached through time T, including the final
   landing. It suffices to check times when this count increases.
2. Count only sites touching S with i > 0 reads and c left turns such
   that 49c ≥ 20i. These sites have at most 147 reads each. It suffices
   to check times when this count increases.

Neither counting bound is established here. A restriction on the number of
reads at one site is different from a bound on the number of such sites.

## Low frequency

The external input is [Josh Miller's local_window](https://github.com/josh150/rrrll-finite-starts/blob/281f753996d91165139c4d9750fe4defdf0fe660/window/WindowLocal.lean).
Under the prescribed arrival axes, with the parity condition on S, it gives

    20 V ≤ 49 C + 140.                                        (1)

Uniform starting phases 0 through 4 of RRRLL implement the five words.
Mark the sites in phase 4. Initially all corners are marked or none
are. The active-face indicator plus marked degree is therefore even
off home. Crossing toggles one mark and moves the indicator, preserving
these parities. The starting axis is correct and alternates with the
checkerboard. These are the hypotheses needed in (1). Substitution proves
the first implication. Using Miller's stronger blank bound for phase 0
is unnecessary.

## High frequency

For the three R-first words every site has c ≤ 2i/3, by inspection of
the five possible remainders after complete periods. All incident reads
occur in the expanded set, so C ≤ 2U/3. Only **LLRRR and LRRRL** need
attention when C ≥ 5U/6 and U > 0. For those two words, every run of
right instructions at an individual site starts at the first of three
rights. The terminal run may be incomplete.

Split the actual path into episodes that start with a crossing from
outside S to inside S. Include the entry step and the exit step, if any.
Stop the last episode at T if still inside. Let E be the number of entries.
Each entry uses one distinct pre-turn time on layer d, so E ≤ B. All C
crossings occur in these disjoint episodes. Let R count the right turns
in them. These occur in S and R+C ≤ U.

Count consecutive left turns in each episode.

* The initial run has length at most four. Four consecutive lefts restore
  the original pose and hence the right face just outside S. The episode
  ends by then.
* After each right in the episode count the immediately following lefts,
  possibly none. No run exceeds eight. Nine would require three successive
  left instructions at the same site, read four moves apart.
* After a right at site x, the fourth following left would have to occur
  at x. The first three lefts would have brought the ant back there.
  This is impossible unless that right was the **third** right in its
  site's run. So the allowance is three lefts, plus at most five more
  for a third right.

Let J count these third rights in the episodes. Each has two distinct
preceding rights at its own site in the same instruction run. They may
precede the episode, but they are reads of a site touching S and therefore
fall in U. Triples are disjoint, and none of their moves is in C. Thus
3J ≤ U−C. Summing gives

    C ≤ 4E + 3R + 5J ≤ 4B + (14/3)(U−C),
    17C ≤ 14U + 12B.                                         (2)

At C ≥ 5U/6 this forces B ≥ U/72. This proves the second implication.
The argument uses both the clock order and a geometric return. It does
not infer compensation from the two ratios sharing C.

More generally, (1) and (2) force any sequence violating **all** possible
common constants to have U tending to infinity, B/U tending to zero
and limiting crossing fractions in [20/49, 14/17] after passing to a
subsequence. Indeed a uniform bound on U/(B+1) is equivalent to the
conjecture, so failure gives a sequence with this ratio tending to infinity.
In the R-first cases use the stronger individual prefix bounds 2/5,
1/2 and 2/3 respectively. This excludes phase zero from a failure sequence.

## Reducing the remaining gap to first discoveries

The conjecture is equivalent to V ≤ a B + b for some fixed a,b ≥ 0.
Rearrange using U=V+B. In the reverse direction take ρ=a/(1+a),
K=b/(1+a), increasing a if necessary. Let F be the first count in
Theorem 2. Necessity follows from F ≤ V+1.

For sufficiency let i,c denote reads and crossings at each physical
site touching S. Their sums are I ≤ U and C. At starting phase p let
w be the corresponding entry of W = (0,2,4,6,3). The [clock identity](PROOF.md)
gives 5c−2i = w−W(final phase). If c=0 this difference is nonpositive.
If c>0 the farther endpoint of this site has actually been reached
and is in S. Charge this edge to that endpoint **once**. In square
graph coordinates distance is the sum of absolute values, so a vertex
has at most two neighbours closer to home. Consequently

    X = 5C−2U ≤ 5C−2I ≤ 2w F,
    V ≤ 49B + (49/2)X + 350 ≤ 49B + 49w F + 350.             (3)

The middle inequality follows from (1). In particular V ≤ 49B + 294F + 350
uniformly. This changes a question about all revisits into one about
how many new faces are reached. F can increase only on entry to a
previously unseen face and B never decreases. The same observation
applies to the second count between its successive increases.

## Reducing the gap to sites with short read histories

Let N count sites with 49c ≥ 20i and i > 0. Necessity follows from
N ≤ I ≤ U. The weight identity gives 5c ≤ 2i+6. Hence any counted
site has 100i ≤ 245c ≤ 98i+294 and thus i ≤ 147.

We need a strict gap on the other sites. For i ≥ 152, 5c ≤ 2i+6
implies 76c ≤ 31i. For 1 ≤ i < 152, if 49c < 20i then c/i ≤ 31/76.
To check the latter without rounding, 20·76−31·49 = 1. Any fraction
strictly between 31/76 and 20/49 has denominator at least 125, since
i = 49(76c−31i) + 76(20i−49c). For i < 152 the only possibility is
both parentheses equal to one, i=125 and c=51. At i=125 every word
has c=50, excluding this case.

On the counted sites 76c−31i ≤ 90. For i ≥ 2 use
5(76c−31i) ≤ 456−3i. For i=1 use c ≤ 1. Thus

    76C ≤ 31U + 90N,
    1520V ≤ 1519U + 4410N + 10640,
    V ≤ 1519B + 4410N + 10640.                               (4)

This proves Theorem 2. The endpoint 147 is real at the level of one
clock. LLRRR has 60 lefts in its first 147 reads. At 152 reads it has
62 lefts and attains 31/76. The proof uses no inference that every
locally admissible collection of clocks is reachable.

## What this leaves open

A sequence violating contraction would have to create unboundedly many
outer faces and unboundedly many of the sites in (4) per unit of B+1.
In fact (3) and (4) force lower limits F/U ≥ 1/294 and N/U ≥ 1/4410
along it. Long residence built solely from revisits to a bounded set of
sites cannot do this. What remains is to control the rate of discovery
relative to the time spent on one intervening layer. A bound on F or N
proportional to the area of the whole explored region cannot close the gap.

## How sparse would a failure have to be?

One can control *all* the visits above a fixed threshold at once.
For an outer face f let v(f) be its pre-turn time. With w as in (3), put
M = 485100w. Then for every d,T,

    Σ_{f in S} max(v(f)−M, 0) ≤ 49B + 350.                  (5)

To prove this, start with any finite set A of n faces in S. Write
A₀ = A and Aⱼ₊₁ = expand(Aⱼ) ∩ S. Its unclipped expansion can only
add faces of layer d beyond Aⱼ₊₁. Every Aⱼ lies in n balls of radius j.
Each ball has 4(j+1)² incident sites as counted in the [ball proof](PROOF.md).
Miller's [faceSet_window](https://github.com/josh150/rrrll-finite-starts/blob/281f753996d91165139c4d9750fe4defdf0fe660/window/Window.lean)
with q = 49/50 gives

    V(Aⱼ) ≤ q V(Aⱼ₊₁) + q B + (49/100) w n · 4(j+1)² + 7.

Here V(Aⱼ) denotes time on that set. Iterate to infinity at fixed T.
The remaining term is at most q^k T after k iterations. Summing the
geometric series and its quadratic moment gives
V(A) ≤ 49B + Mn + 350. Now choose precisely the faces with v(f) > M.
This proves (5) with a **single** boundary term, regardless of their count.

For example, faces with v(f) > 2M account for at most 98B + 700 moves
altogether. In a failure sequence that is a vanishing share of outer
time. Even for the largest w, all but a vanishing fraction of the outer
moves would be on faces visited at most 5,821,200 times. This large
threshold is for the proof, not a fitted prediction.

## Why the middle regime needs more than two averages

Consider a relaxation in which the ant may choose any corner of its
current face, keeping the site clocks and the rule that a left crosses
and a right stays. This drops the clockwise order of successive corners.
It is **not** a counterexample to the original conjecture.

Use uniform RLLRR and a simple ray from home on the face graph. Read
each next edge twice. It gives R then L. Time per face is two and
there is one crossing per two ticks. For any face set, each completed
pair based in that set has a distinct incident crossing. A final
incomplete pair adds at most one tick. Hence the relaxation even obeys
V ≤ 2C + 1 for every set and every prefix, as well as the actual local
clock and mark-parity identities. But at d=0, B stays at two forever.
There can be no contraction. In the real walk the first right forces
the next read to a different corner.

Thus the separate residence estimate (1), the uniform site budgets
and mark parity cannot by themselves finish the proof. A successful
argument must use another constraint, such as how the clockwise scans
at adjacent faces can be interleaved. The high-frequency proof illustrates
one use of that order.
