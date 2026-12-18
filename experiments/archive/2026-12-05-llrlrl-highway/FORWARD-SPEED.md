# Positive upper forward speed forces a highway

18 December 2026 · Deduction, independent of the blank-start computation.

Let X(t) be the position before update t of a single deterministic ant on
the square lattice with a finite seed on an otherwise blank plane. The ant
has finitely many internal states (including heading), reads and writes only
its current cell in a finite alphabet, and moves to a neighbour. Its rule is
translation invariant. This includes LLRLRL.

**Theorem.** If for some unit vector a

    limsup as t → ∞ of a · X(t) / t > 0,

then for some T, P > 0 and lattice vector D with a · D > 0, the entire
sequence of positions from T repeats translated by D every P steps.
The internal states, reads and writes repeat exactly. The board left behind
need not translate. No strip, prescribed joins or bound on excursions is assumed.

## 1. Choose a direction that works for every possible local restart

Let b be perpendicular to a and of unit length. Put h(x) = (a + s b) · x.
Choose times t_j tending to infinity with a · X(t_j) ≥ 2c t_j for some
c > 0. There is an open interval of s around zero on which h(X(t_j)) ≥ c t_j
for all large j, since |X(t)| ≤ |X(0)| + t.

Consider *every* full-plane trajectory Y from a finite seed and a starting
state at the origin. There are only countably many. For each, the set

    I(Y) = {s : inf over t of (a + s b) · Y(t) > −∞}

is an interval by convex combination of lower bounds. Avoid all finite
endpoints of all these intervals, including singletons. This still leaves
a choice in our open interval. Fix it for the entire proof.

For this choice, whenever h is bounded below along Y, **every bounded
height band contains only finitely many distinct positions of Y**.
Indeed s ± ε both belong to I(Y) for some ε > 0. The two lower bounds
on h(Y) ± ε b · Y together with an upper bound on h(Y) bound both
coordinates. This statement permits infinitely many visits to a finite set.

## 2. Find arbitrarily distant cuts with few entries

At time t_j consider H_m = {x : h(x) ≥ m} for integer m between
c t_j / 3 and 2c t_j / 3. For large j these all start blank, with the
ant outside. Count entries only through t_j. Each step enters at most
ceil(|a + s b|) such half-planes. The total is O(t_j) over a number of
levels proportional to t_j. Choose one level per j with uniformly bounded
count. Pass to a subsequence with increasing levels and exactly k ≥ 1
observed entries each.

An episode starts at an entry site before reading it and ends on stepping
out. The last observed episode is still in progress at t_j. Its observed
duration tends to infinity since it has gained at least c t_j / 3 minus
one step's height and steps have bounded height. All entry sites have height in
[m, m + |a + s b|]. Pass to a subsequence fixing the k entry states.
For each pair of entry sites their vector difference can also be taken
constant or tending to infinity in norm, by successive subselection on
the lattice. Group sites with constant relative offsets together.

## 3. Separated groups cannot communicate inside the half-plane

Induct over the k episodes. After further subselection each completed
episode has exactly the same finite trace relative to its entry across
the subsequence. Here is the induction step, also handling the final entry.

Centre the current entry at zero. The board inside H_m was blank initially.
Earlier episodes in its group have left a fixed finite pattern by induction.
Earlier episodes in other groups have left at most a fixed number of cells
whose distances tend to infinity. Nothing done outside H_m writes inside,
even on the step entering it.

Run the current state on the full plane with just the fixed pattern,
blank elsewhere. Call this trajectory Y. The actual episode agrees until
exit or contact with a distant cell. The translated half-plane is
h ≥ −δ_m with 0 ≤ δ_m ≤ |a + s b|.

* If h(Y) is unbounded below, a fixed finite prefix goes below
  −|a + s b|. Distant cells miss that prefix for all sufficiently large
  levels in the subsequence. Exit is therefore uniformly early.
* Otherwise §1 says Y visits only finitely many sites in any bounded
  height band. The distant cells all lie in one such band because their
  entry heights differ by a bounded amount and their earlier traces are
  fixed and finite. Thus Y misses them altogether for sufficiently large
  levels. Any first exit must land in the band [−2|a + s b|, 0].
  Its landing site must be visited for the first time on Y, since the
  threshold is fixed during that episode. The finitely many first-visit
  times in this band bound all finite exits.

For an episode before k, select a common finite exit time and hence a
common trace. For episode k the observed duration eventually exceeds the
uniform bound on any finite exit. Thus there is no exit even after t_j,
the second case applies and the whole infinite future is Y. This proves the induction without
requiring any control on time spent outside or on the spacing of entries.

## 4. Compare two last entries

Choose two levels in the remaining subsequence far enough apart that their
entry bands are disjoint. The higher last entry occurs later, since after
it the ant cannot be in the lower band. Their infinite futures agree up
to translation. Subtracting their times and positions gives P and D.
The original speed hypothesis gives a · D / P > 0.

Consequently the forward drawdown from the running maximum is bounded.
So is the gap between visits to the same site on the tail. If F is the
set visited in one period, visits n periods apart require n|D| ≤ diam(F).
This excludes even sparse retrievals of increasingly old writes. The
argument gives no effective transient bound or test from a finite prefix.

In particular, applying the contrapositive to both signs of both coordinate
axes gives |X(t)| = o(t) for every trajectory without a translating tail.
This closes the positive speed case of [the finite-seed question](FINITE-SEED.md).
An infinite initial tape and retrieval during sublinear escape remain outside
the argument.
