# Linear escape forces a highway

18 December 2026 · proof for review. Coordinates are relative to the
initial head. A highway means eventual repetition of the state, read
and move sequences, translating the path by a fixed nonzero vector per
period. Old tape left behind need never repeat.

**Theorem.** Let one deterministic finite-state head read and rewrite
only its current site on an otherwise passive finite-alphabet lattice
Z^d, then move by a unit coordinate step (stays allowed). Its transition
is translation invariant. Start on a constant background with finitely
many exceptions. Then either it enters a highway or

    max_{0 ≤ s ≤ t} ||P(s)||∞ = o(t).

Consequently every such trajectory has a limiting velocity, zero or a
nonzero rational vector. A positive *limsup* of displacement/time suffices.
This includes every finite generalised ant. Reversibility, turn balance
and the unboundedness theorem are unnecessary.

## 1. A finite certificate at records

Fix a signed coordinate x. Choose H ≥ 1 beyond all initial exceptions
in x. Suppose x = H+N is reached. Let τ_i be the first time at x = H+i
for 0 ≤ i ≤ N. Call [τ_i,τ_{i+1}) passage i, write T = τ_N − τ_0 and let

    d_i = H+i − min x in passage i.

In particular T ≥ N + 2 Σ d_i. These passages refer only to first
records and need no markers on the tape.

At record n ≥ b ≥ 1 take the state and the **entire** board on
x ≥ H+n−b, translated to put the head at the origin. If records n < m
have equal such data and the run from τ_n up to τ_m never goes below
H+n−b, it is a highway from τ_n. Indeed the second board can replay
every step translated by P(τ_m)−P(τ_n). At its end, restricting to
the next translated half-space gives the same data again, since these
half-spaces are nested. This argument includes the transverse displacement.
An equal small patch would not suffice.

Call n cheap if τ_n−τ_{n−b} ≤ Kb, K a positive integer. On the indicated
half-space the board was entirely blank at τ_{n−b}, before the read.
No earlier step could have written there. Thus cheap data have at most

    S(b,K) = Q Σ_{l=0}^{Kb} A^l

possibilities, for Q head states (including heading), A alphabet symbols.
The starting state and the word of l reads determine all relative
positions, writes, final state and final centring, including excursions
outside the half-space. This deals with the infinite transverse coordinate.
At most T/K records are expensive, by summing the costs of the sliding
b-passage windows. Each step occurs at most b times.

## 2. The depth budget

Suppose no certificate above occurs. Split the N record indices 0,…,N−1
into consecutive blocks of M = 4S(b,K) indices, with a possible short
last block. Discard the first b indices and the expensive ones. In each
block retain the last occurrence of each remaining datum as an exception,
at most S per block. Every other n has a later match m in that block.
There must be a passage i in [n,m) with

    d_i > b + i − n.

Otherwise §1 certifies translation. Assign n to one such i. For fixed i,
the integers i−n are distinct, between 0 and M−1. So i pays at most
min(M, max(0,d_i−b)) assignments. Equivalently this counts the integers
in (b,b+M] up to depth d_i. The finite inequality is

    3N/4 ≤ b + S(b,K) + T/K + Σ_i min(M, max(0,d_i−b)).       (1)

Here the incomplete block costs at most S beyond N/4. In particular,
counting a retreat once for every earlier record, without the cap M,
would lose the next step.

Take any positive integer k, K = 2k, b_1 = 1 and
b_{j+1} = b_j + 4S(b_j,K) for j = 1,…,k. The charged depth intervals
are disjoint **for each passage**, however long or rare. Summing (1),

    3kN/4 ≤ Σ_j (b_j + S(b_j,K)) + T/2 + Σ_i d_i
           ≤ k b_{k+1} + T − N/2.                         (2)

For N ≥ 4 b_{k+1}, absence of a certificate therefore implies
T ≥ (k+1)N/2. The thresholds are enormous but independent of the seed
once the blank half-space starts. For every fixed k this holds at
every sufficiently distant record on a non-highway. Hence T/N → ∞
along any unbounded signed coordinate. Bounded coordinates contribute
O(1) to the corresponding maximum. Taking all 2d signs proves the theorem.
Conversely a translating period gives its displacement divided by
its duration as velocity, by bounded within-period deviations. ∎

Equation (2) is an effective, very weak rate bound. For example it gives
T = Ω(N log* N) for fixed Q,A (base two, iterate to ≤ 1). Indeed with
u_j = max(b_j,k,Q,A,16), the recurrence gives
u_{j+1} ≤ 2^(2^u_j) by bounding the sum by (2u_j²+1)u_j^(2u_j²).
Thus log* (4 b_{k+1}) ≤ 1 + 2k + log* u_1. Take k = floor((log* N)/4)
for sufficiently large N. No claim of sharpness.

The same proof works for a spatially periodic background with a finite
fundamental domain and finite defects. Include the initial head's
background phase at τ_{n−b} in the history count (multiply S by the
index of a lattice of periods). This cannot handle an arbitrary infinite
program. Even the finite-seed theorem only needs one blank half-space
for the conclusion about **that** sign.

## 3. A stronger bound in a strip

At each cut into x ≥ H+i, 1 ≤ i ≤ N, list the entries from the left
through time τ_N inclusive. Record the head state on arrival and the
transverse position relative to the first entry at that cut. These
lists must all be distinct on a non-highway.

Indeed, two identical lists force identical translated right-half
boards and poses just at the last entries. Each right side starts blank.
Each entry except the last runs deterministically to the next exit,
including the write before leaving. While the head is absent that side
is frozen. Induct over the list, without assuming equal time away.
For cuts i < j the last entry into i precedes the last into j, since
the endpoint is on the right of both. The intervening run stays on the
right of i. The nested half-space proof of §1 now applies.

In two dimensions let W bound the range (max minus min) of entry heights
at each individual cut. Put B = max(2,Q(2W+1)). Fewer than B^l lists
have length below l for l ≥ 1. The sum of list lengths is at most T
(each forward crossing occurs after τ_0). Thus

    T ≥ l (N − B^l).

For fixed W this gives Ω(N log N), including any fixed-width strip
with nonvertical axis (swap axes as needed). It also rules out uniformly
bounded crossing counts in a strip on a non-highway that advances
arbitrarily far. The estimate permits slow motion in a strip. It does
not prove an ant can achieve it.

## 4. What changes for scheduled targets?

For times t_j at p+jD, D ≠ 0, even liminf t_j/j < ∞ forces a highway.
Otherwise t_j/j → ∞. On a highway velocity is nonzero, so these targets
also force D parallel to velocity and t_j/j convergent. A deterministic
finite-state transducer reading the trace eventually cycles on the
periodic input. If it marks infinitely often its gap sequence eventually
repeats. No conclusion about the periodicity of arbitrary outside choices.
The finite LLRLRL seed cannot autonomously vary the delay forever at
positive speed, even by sparse trips back to a growing counter. No
asymptotic failure of velocity convergence is possible either. None of
this bounds the duration of an apparent highway before the last initial
defect, or local speeds on isolated late windows.

**Audit of the earlier argument.** In
[FINITE-SEED §§2–3](../../archive/2026-12-05-llrlrl-highway/FINITE-SEED.md)
erasure is simultaneous and depends on the true infinite future. A first
changed read would contradict erasure. Equality of two centred retained
states is sufficient, and both turn letters exclude a trapped zero shift
by [Gajardo, Lutfalla and Rao §2](https://arxiv.org/html/2409.10124#S2).
The bounded-ball interpolation uses collinear ordered joins and a convex
norm ball. Finite support at the first join is needed there. No gap found.
The constant-turn rule trapped on a square shows why the earlier zero-shift
qualification matters. The new proof uses no inference from absent rereads.

A useful further distinction concerns sublinear excursions. If passage
radii about p+jD are o(j), then P(t)=p+jD+o(j) throughout passage j,
so the direction converges and the head escapes. This by itself supplies
no time estimate. In fact if B_n is the **maximum** radius of the first
n passages, then B_n = Ω(√log n) on any such non-highway in the plane.
For joins i in [n/3,n/2] all retained cells written in earlier passages
and read before join n lie within B_n by the original convexity argument.
The finite board at join zero cannot reach these late passages. Passages
j ≥ n cannot meet the earlier writes either, since their distance from
p is at least j||D||−o(j) while the writes lie within n||D||/2+o(n).
The order-n distinct centred states thus fit in at most
4 A^(1+2B_n(B_n+1)) possibilities in Manhattan distance. This leaves
o(j) radii at zero speed open for ants.

For comparison, a general single head with a richer transition table
can carry an increasing binary number on a line. At its rightmost bit
(least significant), increment with a leftward carry into blank if
necessary, scan to the left end, then shift the whole word one cell
right by carrying a displaced bit in the state while scanning right.
Halt that scan on the first blank to deposit the final bit. The new
right end is the next join (use a stay for the state change if needed).
Starting with 1, the jth delay and radius are Θ(log(j+2)). The length
changes infinitely often, giving unbounded gaps and zero velocity.
This is a finite-alphabet one-head construction, **not** an L/R rule.
It attains the strip order and illustrates the cost of transporting memory.

## 5. A finite ant really can do it at zero speed

Use the archived [RLRLLL ideal-plane theorem, L5](../../archive/2026-10-rlrlll-macro-transition/README.md#l5-continuation-any-number-of-cycles-in-the-infinite-plane-2026-10-23-registered-here-then-done-in-one-session).
The precise finite seed is [initial0 0](../../archive/2026-10-rlrlll-macro-transition/lean/L4Data.lean)
on zero elsewhere, with the column index shifted by −3 and row index
by −14, starting west at p = (0,6), south positive. This is a prepared
board, with no assumption about entry from blank.

By [forever_ideal and clockQ](../../archive/2026-10-rlrlll-macro-transition/lean/PlaneForever.lean),
cycle i (from zero) translates the window three west and (2,0,1)[i mod 3]
north, increasing the bulk height from 2+2i by two. It costs
12(2+2i)+(934,1058,898)[i mod 3]. After each triple the pose within
the window resets. Thus for every j ≥ 0,

    P(t_j) = p + j(−9,−3), heading west,
    t_{j+1} − t_j = 3034 + 216j,     t_j = 108j² + 2926j.

In particular this is unbounded, with zero velocity even between
joins (each intervening block costs O(j)). It cannot be a highway.
By the retained-board lemma, increasingly distant nonzero reads must
span every sufficiently late cut and eventually come from its own writes.

**Independent observable.** The successful window runs used by
good_step0/1/2 only read columns −3 to 47 relative to cycle start
([Model](../../archive/2026-10-rlrlll-macro-transition/lean/Model.lean),
[window definitions](../../archive/2026-10-rlrlll-macro-transition/lean/L4Data.lean)).
Each cycle starts at relative x = 0 and ends at −3. So the first
arrival at x = −9j (j ≥ 1) occurs within cycle 3j−1, inclusive of its
endpoint. Between consecutive such arrivals are at least two full
cycles, so these gaps tend to infinity. A finite-state observer tracks
x minus the running minimum (0 through 50 suffice), marking every ninth
decrease of that minimum. Thus the physical trace itself exhibits
aperiodic forward progress. These marks need not coincide with the
exact pose joins. The construction does not prescribe arbitrary bits
or establish a similar sweeper for LLRLRL.

## 6. Context

[Hennie's crossing sequences](https://www.eecs.tufts.edu/~aloupis/comp260/lectures/hennie-1965.pdf)
motivate §3. [Jeandel](https://doi.org/10.4230/LIPIcs.STACS.2014.421)
studies maximum speed over one-tape configurations. Here the input is
fixed and finite and a planar cut has infinitely many ports, which is
why §§1–2 replace a crossing list by a bounded recent history.
[Turmite universality](https://www.mat-unab.cl/~hellouin/Articles/Turmites.pdf)
does not grant a finite-seed simulation at linear spatial speed.
Reversibility of the ant on the whole board does not require the
departure-side record to be recoverable from the forward half.
[Ke's scattering](https://www.kehao.me/papers/langtons-ant-four-cell-port/)
allows finite excursions and old-cell returns. [Lutfalla](https://arxiv.org/abs/2505.05426)
describes growing non-highway patterns from finite seeds.
[Rotor range bounds](https://arxiv.org/abs/1408.5533) concern distinct
sites. Even linear range in the plane need not give linear distance.
A rotor head with uniform rotors outside a finite patch also satisfies
the theorem, whereas a general random rotor background is outside it.
No priority claim.

## 7. The sweeper carries a square-root number of live writes at every cut

Post hoc deduction, 18 December 2026. This section uses the archived
cycle theorem, independently of the finite-window values. A live write
at cut t is a nonzero departure at a < t whose **next** read b exists
and satisfies b ≥ t. No initially planted cell counts until rewritten.
For the ideal seed of §5, at **every sufficiently late** t, each of

* number of live writes,
* greatest Manhattan distance to one,
* largest b−a among them

is Θ(√t). In fact a follow-up of O(√t) steps suffices to see them all.

**Row budget.** Work in cycle i starting at bulk height m = 2+2i.
Keep rows in the common bulk of cycles i−1 through i+2. There are
m−O(1) such rows because the three top lengths are fixed, the origin
shifts at most two rows per cycle, and the height changes by two.
All phases have the same [bulk row](../../archive/2026-10-rlrlll-macro-transition/lean/Data.lean)
indexed from −3. The following columns are relative to cycle i.

| x | −2 | −1 | 0 | 1 | 2 |
|---|---:|---:|---:|---:|---:|
| Start | 0 | 0 | 0 | 1 | 4 |
| End (next bulk, index x+3) | 1 | 4 | 4 | 3 | 5 |
| Minimum departures | 1 | 4 | 4 | 2 | 1 |

Each departure increments mod six. Each such row therefore needs at
least twelve steps. The entire cycle costs 12m+O(1), so all but O(1)
of these rows have exactly the indicated counts and no other departures
in this cycle. This is a counting argument, with no assumption about
the order of the visits.

**A parity obstruction to clearing a row.** At a cut in the cycle,
omit the rows of the starting and current head. In any other row the
number of departures so far in this cycle is even. Every completed
visit to a row enters vertically, takes exactly one horizontal step,
then leaves vertically. This uses the quarter-turn rule.

Suppose an exact-count row like this has no live write.

* The cells at 1 and 2 must have finished all three departures.
  Their initial colours here were written in cycle i−1 (offsets −2
  and −1 went from zero to 1 and 4). They stay nonzero throughout
  this cycle. Any remaining read would witness a live write.
* The cells at −2 and −1 cannot have started. Once touched they stay
  nonzero through cycle end, and must be read in cycle i+1, since
  offsets 1 and 2 change again by the table.
* Column zero has either zero or four departures so far. Any intermediate
  count leaves a nonzero colour waiting for its next read.

This gives three or seven departures, both odd. Thus each of m−O(1)
different rows has a live write. Every witness just used is read by
the end of the next cycle. The most distant is at least
(m−O(1)−1)/2 rows away, and a return spanning that distance r from
the cut has b−a ≥ 2r by unit speed.

**Upper bounds and censoring.** The horizontal windows [−3,47] shift
three west per cycle. Two cycles sharing a read site differ by at most
16 indices. For a live link at a cut in i both endpoints thus occur
in cycles i−16 through i+16. Together those cycles cost O(m) updates.
This bounds the number of departures, distances, gaps and necessary
follow-up. Since t = 12i²+O(i) throughout cycle i, the claims follow.
The number of overlapping pairs at a cut is consequently Θ(t).
This counts actual nonzero symbols needed to reproduce the reads by
erasure alone. It gives no lower bound on the number of independent
bits or the size of a compressed description of the sweeper.
