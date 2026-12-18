# Positive upper forward speed forces a highway

18 December 2026 · Deduction, independent of the blank-start computation.

Let X(t) be the position before update t of a single deterministic ant on
the square lattice with a finite seed on an otherwise blank plane. The ant
has finitely many internal states (including heading), reads and writes only
its current cell in a finite alphabet, and moves to a neighbour. Its rule is
translation invariant. Explicitly, the same map (state, symbol) → (new
state, written symbol, step) applies at every time. All other cells
remain unchanged. This includes LLRLRL.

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

## 2. A finite tree for one episode

Revision after adversarial review. The [original induction by subsequences](https://github.com/timClicks/turmite-autoresearch/blob/0199dbc858b57dc9b84aeda060002a484edc408d/experiments/archive/2026-12-05-llrlrl-highway/FORWARD-SPEED.md)
can be replaced by a uniform statement, using the first-read idea of
the six-cell proof. Write M = |a+s b|, an upper bound on absolute
height change per step. An entry into H_m = {x : h(x) ≥ m} starts
before the arrival cell is read. Its episode ends on the first step
out, counting that step. Translate the entry to zero. The inside now
has h ≥ −δ with 0 ≤ δ ≤ M. Outside marks are irrelevant until exit.

**Uniform episode lemma.** Suppose at entry the inside contains at most
r nonzero cells, all in |h| ≤ B in these coordinates. There is a common
finite bound on every finite episode duration. Every infinite episode
has one of finitely many relative traces (positions, head states, reads
and writes). The bounds depend on the machine, h, r and B. They are
uniform over all placements, entry states and δ.

For each entry state build a tree. A node is a partial assignment A
of the initially nonzero marks, starting empty. Run the full-plane
trajectory Y_A with just A present and zero elsewhere. This is among
the countable restarts of §1. At the node choose a time τ and finite
candidate set as follows.

* If h(Y_A) is unbounded below, choose τ with h(Y_A(τ)) < −M. Use
  the sites read before τ. For any δ the isolated run exits by τ.
* Otherwise §1 gives only finitely many distinct sites visited in
  |h| ≤ B. Use all of them, even if visited very late. The visited
  sites at height ≤ 0 also form a finite set, by the lower bound,
  and include the origin. Take τ attaining the global minimum.
  For every δ simultaneously this run exits by τ or stays forever.
  Equality with −δ stays inside.

At depth less than r add children assigning any one candidate outside
A a nonzero symbol, retaining the other assignments. The tree is finite.
It is a proof device. We need no algorithm to decide boundedness or
to list the finitely many relevant sites from an infinite run.

To see coverage, let U be the actual set of marks at episode entry.
Follow nodes with A a restriction of U. Until the first read of a
site of U omitted from A, or exit if earlier, the actual and isolated
runs agree. Every earlier read and write, **including a write of zero**,
is identical. Such a first read before exit occurs at a candidate
site, so pass to that child and argue again from the original entry.
After at most r additions there is no such read. At this last node the
whole episode equals the isolated run up to exit or forever. Taking
the maximum τ over nodes and keeping the finite list of possible
infinite traces proves the lemma.

## 3. Uniformity over the first k entries

Choose an integer H strictly above the starting head and all initial
nonzero sites in height. Every H_m with integer m ≥ H starts blank.
For any fixed positive k the first k episodes at **each** such level
have a common finite duration bound L_k when they exit, and a common
finite set of possible permanent traces of size F_k otherwise.

Indeed, before the first entry use r = 0. Suppose the preceding
completed episodes at that cut cost at most R steps in total, using
the bounds already obtained. At most R nonzero marks remain inside.
Each came from a write **inside** H_m. Relative to the new entry its
absolute height is at most M(1+R), since both entry heights are in
[m,m+M] and the previous episode had length at most R. Outside steps,
including the one entering the half-plane, write only outside. Apply
the lemma with r = R, B = M(1+R), then add the resulting finite-exit
bound to R for the next induction step. A permanent entry prevents
any further entries at that cut. This proof allows arbitrary time
away, transverse offsets and information carried by the returned state.

## 4. Count deep cuts at an arbitrary time

Suppose the trajectory has no translating tail. Put C = ceil(M).
One step enters at most C integer levels, since entry uses an interval
open on the left and closed on the right. At time t consider integers

    H ≤ m < h(X(t)) − M(1+L_k).

The current episode at such a level, if among the first k entries,
has already lasted more than L_k steps. It must be permanent, even
beyond the observation horizon. Any one of the F_k relative infinite
traces can start at most once in time. Two different start times
would give equal infinite futures up to translation. The shift would
be nonzero because the head reaches arbitrarily large heights by
the hypothesis of §1. More generally this argument applies whenever
h is unbounded above. The same entry step can serve at most C levels.

Thus at most C F_k of these levels have at most k entries through t.
The rest cost at least k+1 entries each. Counting integers gives

    C t ≥ (k+1) [h(X(t)) − M(1+L_k) − H − C F_k].

For fixed k divide by t and take limsup. This gives an upper bound
C/(k+1) for the upper speed in height. Letting k grow contradicts
the positive lower bound c along the chosen times. Thus there is a
translating tail. Its velocity is D/P by periodicity, with a · D > 0
by the original speed hypothesis.

**Uniform consequence.** For a fixed machine and ε > 0 there are only
finitely many eventual periodic traces up to phase and translation
with ||D/P||∞ ≥ ε across all finite seeds. Choose a generic tilt with
|s| < ε/2 for each of the four signed coordinate axes. For a qualifying
velocity, one tilted projection exceeds ε/2 (unit step bound). Fix k
with C/(k+1) < ε/2 for that tilt. If no permanent episode among the
first k entries ever occurred at any level m ≥ H, the same count
would hold with F_k replaced by zero, a contradiction. Thus the tail
comes from a finite trace list in §3, independent of H and the seed.
The [record proof](../../active/2026-12-record-speed/PROOF.md)
even gives a computable upper bound on the period.

For any one translating tail the drawdown in the original direction
a from the running maximum is bounded. So is the gap between visits
to the same site. If F is the set visited in one period, visits in
period blocks whose indices differ by n require n|D| ≤ diam(F).
Their time gap is less than (n+1)P. This excludes even sparse retrievals
of increasingly old writes. The argument gives no transient bound or
decision from measured prefix speed alone.

In particular, applying the contrapositive to both signs of both coordinate
axes gives |X(t)| = o(t) for every trajectory without a translating tail.
This closes the positive speed case of [the finite-seed question](FINITE-SEED.md).
An infinite initial tape and retrieval during sublinear escape remain outside
the argument.

[Adversarial review and related work](FORWARD-SPEED-REVIEW.md) includes
a finite-state walker for which the separation step fails on vertical cuts.
