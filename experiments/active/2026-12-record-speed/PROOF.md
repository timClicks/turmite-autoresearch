# Linear escape forces a highway

18 December 2026 · proof for review. Coordinates are relative to the
initial head. A highway means eventual repetition of the state, read
and move sequences, translating the path by a fixed nonzero vector per
period. Old tape left behind need never repeat.

**29 December 2026 · formalisation.** Oliver Boersma’s
[Steady.lean](https://github.com/oliverboersma/langtons-ant-4x4/blob/5596abe20bf15174450d7d2b05ef32931a3fd680/lean/Steady.lean) proves the
dichotomy and velocity conclusion below, crediting T. S. McNamara for
the theorem and the idea of §§1–2. It allows steps of at most one in
each coordinate, including diagonals. [Local replay and scope](REFEREES.md#lean-replay)
include a [corollary](scripts/SteadyRadius.lean) for the running maximum
used here. The later bounds and sweeper calculations have separate proofs.

**Theorem.** Let one deterministic finite-state head read and rewrite
only its current site on an otherwise passive finite-alphabet lattice
Z^d, then move by a unit coordinate step (stays allowed). Its transition
is one fixed map from (state, symbol) to (state, symbol, step),
independent of position and time, with d fixed and finite. Start on a constant background with finitely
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
An equal small patch would not suffice. More generally, the argument
works for any region U containing the intervening reads, provided
U+Δ ⊆ U for the displacement Δ ≠ 0, the states coincide and the
starting board on U equals the ending board on U+Δ after alignment.
Indeed determinism transports one block, and restricting the resulting
equality to U+Δ supplies exactly the same hypothesis one block later.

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
in (b,b+M] up to depth d_i. Explicitly charge n to the integer
b+i−n+1 at passage i. The finite inequality is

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
along any unbounded signed coordinate. If N(t) is the largest record
index reached by t, then N(t) → ∞ and t ≥ T(N(t)), so
(H+N(t))/t → 0. Bounded coordinates contribute
O(1) to the corresponding maximum. Taking all 2d signs proves the theorem.
Conversely a translating period gives its displacement divided by
its duration as velocity, by bounded within-period deviations. ∎

Equation (2) is an effective, very weak rate bound. For example it gives
T = Ω(N log* N) for fixed Q,A (base two, iterate to ≤ 1). Indeed with
u_j = max(b_j,k,Q,A,16), the recurrence gives
u_{j+1} ≤ 2^(2^u_j) by bounding the sum by (2u_j²+1)u_j^(2u_j²).
In detail, for u = u_j ≥ 16 the whole next maximum is at most
u^(2u²+4) ≤ 2^(u³) ≤ 2^(2^u). Since 4u ≤ 2^u,
log* (4 b_{k+1}) ≤ 1 + 2k + log* u_1. Take k = floor((log* N)/4).
For fixed Q,A the right side becomes strictly less than log* N
for sufficiently large N, so 4 b_{k+1} < N by monotonicity.
No claim of sharpness.

The same proof works for a spatially periodic background with a finite
fundamental domain and finite defects. Include the initial head's
background phase at τ_{n−b} in the history count (multiply S by the
index of a lattice of periods). This cannot handle an arbitrary infinite
program. Even the finite-seed theorem only needs one blank half-space
for the conclusion about **that** sign.

### Finitely many fast highways, with an effective bound

Fix the machine and a rational ε > 0. Across **all finite seeds and
initial head states** on a constant background, the translating tails
with ||v||∞ ≥ ε have only finitely many different periodic traces up to
time phase and spatial translation. These traces can in principle be
listed. This says nothing about deciding the fate of a specified seed.

Choose an integer k with c = (k+1)/2 > 1/ε, and freeze N = 4 b_{k+1}
using §2. Some signed coordinate has speed v_x ≥ ε. Beyond the seed,
partition its new levels into consecutive blocks of N. The mean time
per level over the first r blocks tends to 1/v_x as r → ∞, by evaluating
x(t)/t at their terminal first hits. Thus some block costs T < cN.
The proof of (2) applies afresh with H equal to the block's starting
level. It must give a §1 certificate **within this block**, of period
at most T and positive x shift. In particular the primitive trace
period is bounded independently of the seed.

For explicit enumeration let L = ceil(cN). At the earlier record of
the certificate, keep just its certified forward half-space. It was
blank at the first hit of the block's starting level, so all nonblank
sites kept were written within the preceding T steps and lie in the
radius-L ball about the head. Erasure outside leaves the repeated
run intact. Enumerate all A background choices if allowed to vary,
such ball seeds, states, the 2d signed axes, depths 0 through
N and durations 1 through L. Test confinement, positive signed shift,
state return and aligned whole-half-space equality on the union of the
two finite supports. Retain the required speeds, comparing velocities
exactly. Every passing block repeats by §1 and every qualifying tail is
represented. Reduce to primitive cyclic words to remove duplicates.
This list concerns reads, moves and states, not arbitrary
unread decorations of the wake. Zero is the only possible accumulation
point of distinct velocity vectors.

## 3. A stronger bound in a strip

Return to the constant background outside the seed. At each cut
into x ≥ H+i, 1 ≤ i ≤ N, list the entries from the left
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

In fact, let F be the number of forward x moves during those T
updates. Each entry uses one such move at just one cut. Sum the
number of lists of length at least r over r = 1,…,floor(log_B N).
Since the geometric sum of B^r is at most 2N, we get

    F ≥ Σ_i length(list_i) ≥ N(log_B N − 3).

There are F−N backward x moves. Thus T ≥ 2N log_B N − 7N. This
gives Ω(N log N) in any fixed-width planar strip with nonvertical
axis (swap axes as needed), irrespective of its slope. It rules
out uniformly bounded crossing counts across all cuts on a non-highway
advancing arbitrarily far there. On a
periodic background, include the first entry's background phase
in each list, multiplying the short-list count by at most the
period index. The fixed-width order is unchanged.

For an L/R ant every entry heading points along the chosen axis, so
B = max(2,2W+1) suffices on blank ground. Alternating axes give
T ≥ 2(2F−N)−1 ≥ 4N log_B N−14N−1. If W = 0 the lists are unary,
even if different cuts have different entry heights. Their N positive
lengths are distinct, so F ≥ N(N+1)/2 and T ≥ 2N²−1.
These bounds do not establish that slow strip motion is possible for ants.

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

**How small can the excursions be?** Take strictly increasing joins
t_0,…,t_n in the plane with p_i = p+iD, and let B be the greatest
Manhattan distance from the respective start in the first n passages.
Let R bound the nonblank support at t_0 about p. If there is no
translating tail, then even for these finitely many joins

    n ≤ floor((R+B)/||D||₁) + Q A^(1+2B(B+1)).

Indeed take U_i to be the union of radius-B balls about p_k for all
integers k ≥ i. These are geometric sets, with no assumption about
future visits. If i > (R+B)/||D||₁, the support at t_0 misses U_i.
At t_i every nonblank there was written in some passage h < i.
It is within B of both p_h and some p_k with k ≥ i, hence within B
of p_i by convexity. Equality of the head states and centred ball
contents at two such joins i < j ≤ n implies agreement on U_i and its
translate U_j. The full intervening block lies in U_i and U_j ⊆ U_i,
so §1 certifies a highway. Counting distinct states among indices 1
through n proves the inequality. It needs no knowledge of later radii.

Thus B = Ω(√log n) on an infinite such non-highway, with Q = 4 for
ordinary ants. In a fixed-width strip parallel to D, for sufficiently
late indices as above, only O(B+1) sites in each ball can contain
writes, in the same centred strip. This improves the lower bound to
Ω(log n). For the separate hypothesis of individual radii o(j), the
whole passage stays at p+jD+o(j), hence the direction converges and
the head escapes. This does not give a positive speed.

For comparison, a general single head with a richer transition table
can carry an increasing binary number on a line. Use a blank distinct
from both binary digits. At its rightmost bit
(least significant), increment with a leftward carry into blank if
necessary, scan to the left end, then shift the whole word one cell
right by erasing its leftmost bit to blank and carrying that bit in
the state, exchanging the carried and encountered bits while scanning right.
Halt that scan on the first blank to deposit the final bit. The new
right end is the next join (use a stay for the state change if needed).
Starting with 1, the jth delay and radius are Θ(log(j+2)). The length
changes infinitely often, giving unbounded gaps and zero velocity.
This is a finite-alphabet one-head construction, **not** an L/R rule.
It attains the strip order and illustrates the cost of transporting memory.

## 5. A finite ant really can do it at zero speed

Use the archived [RLRLLL ideal-plane theorem, L5](../../archive/2026-10-rlrlll-macro-transition/README.md#l5-continuation-any-number-of-cycles-in-the-infinite-plane-2026-10-23-registered-here-then-done-in-one-session).
For §§5 and 7 use canonical seed coordinates (subtract p for §1).
Place [initial0 0](../../archive/2026-10-rlrlll-macro-transition/lean/L4Data.lean)
on zero elsewhere, with the column index shifted by −3 and row index
by −14, starting west at p = (0,6), south positive. This is a prepared
board, with no assumption about entry from blank.

**Pose as well as board.** In [PlaneForever.lean](../../archive/2026-10-rlrlll-macro-transition/lean/PlaneForever.lean)
apply `forever` with q=n=0, origin (0,−14) and `good_ideal` at that
origin. The shorter `forever_ideal` statement alone drops the pose.
Let S_i = tsum 0 0 i. Cycle i is [S_i,S_{i+1}). The theorem gives the
next window three west and (2,0,1)[i mod 3] north, bulk height increasing
from 2+2i by two. Its cost is 12(2+2i)+(934,1058,898)[i mod 3].
After each triple the pose within the window resets. Thus for j ≥ 0,

    P(t_j) = p + j(−9,−3), heading west,
    t_{j+1} − t_j = 3034 + 216j,     t_j = S_{3j} = 108j² + 2926j.

In particular this is unbounded, with zero velocity even between
joins (each intervening block costs O(j)). It cannot be a highway.
By the retained-board lemma, increasingly distant nonzero reads must
span every sufficiently late cut and eventually come from its own writes.

**An observer finds exactly these joins.** The three
[cycle_runN and first_arrival lemmas](../../archive/2026-10-rlrlll-macro-transition/lean/L4Data.lean)
give a successful full cycle and −2 ≤ x ≤ 47 for every successful
strict prefix in cycle coordinates. Every such prefix succeeds, since
[runN_add](../../archive/2026-10-rlrlll-macro-transition/lean/Model.lean)
would propagate failure to the full cycle. Transfer each prefix to the
plane by [runN_sim](../../archive/2026-10-rlrlll-macro-transition/lean/Plane.lean)
using the embedding in Good. See [RecordJoins.lean](scripts/RecordJoins.lean)
for the clock, triple pose and prefix checks.

Each cycle starts at relative x = 0, first reaches −3 exactly at its
endpoint and begins at the running minimum by induction. So it sets
exactly three new westward records. Tracking x minus the running minimum
(0 through 49 suffice) and the record count modulo nine, a finite-state
observer marks every ninth decrease. These marks occur exactly at the
t_j for j ≥ 1. The growing gaps are intrinsic to the motion. This
corrects the earlier suggestion that marks and joins might differ.
The construction does not prescribe arbitrary bits or establish a
similar sweeper for LLRLRL.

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
at cut t is a departure writing a nonzero symbol at a < t whose **next** read b exists
and satisfies b ≥ t. No initially planted cell counts until rewritten.
For the ideal seed of §5, at **every sufficiently late** t, each of

* number of live writes,
* greatest Manhattan distance to one,
* largest b−a among them

is Θ(√t). In fact a follow-up of O(√t) steps suffices to see them all.

**Row budget.** Work at S_i ≤ t < S_{i+1}, i ≥ 1, starting at bulk
height m = 2+2i. At S_i the bulk is exactly B_i = [29−i,30+i]
in physical row coordinates, inclusive. Indeed the top lengths
29,30,29 and north shifts 2,0,1 put the top of the bulk one row
higher each cycle. The two added rows make the bottom one lower.
Thus the common bulk of cycles i−1 through i+2 is B_{i−1}.
All phases have the same [bulk row](../../archive/2026-10-rlrlll-macro-transition/lean/Data.lean)
indexed from −3. The following columns are relative to cycle i.

| x | −2 | −1 | 0 | 1 | 2 |
|---|---:|---:|---:|---:|---:|
| Start | 0 | 0 | 0 | 1 | 4 |
| End (next bulk, index x+3) | 1 | 4 | 4 | 3 | 5 |
| Minimum departures | 1 | 4 | 4 | 2 | 1 |

Each departure increments mod six. Each such row therefore needs at
least twelve steps. This applies to every row of B_i since B_i ⊂ B_{i+1}.
The starting and ending head rows are strictly above B_i in all phases.
Hence each full bulk row costs an even number of departures by the
parity argument below. The cycle costs at most 12m+1058, so at most
529 bulk rows can have any departures beyond the table. Call the
others exact. This requires no particular order of visits.

**A parity obstruction to clearing a row.** At a cut in the cycle,
omit the rows of the starting and current head. In any other row the
number of departures so far in this cycle is even. Every completed
visit to a row enters vertically, takes exactly one horizontal step,
then leaves vertically. This uses the quarter-turn rule.

Restrict now to the common bulk B_{i−1}, so the previous and following
cycle comparisons both apply. Suppose an exact-count row like this
has no live write.

* The cells at 1 and 2 must have finished all three departures.
  Their initial colours here were written in cycle i−1 (offsets −2
  and −1 went from zero to 1 and 4). They stay nonzero throughout
  this cycle. Any remaining read would witness a live write.
* The cells at −2 and −1 cannot have started. Once touched they stay
  nonzero through cycle end, and must be read in cycle i+1, since
  offsets 1 and 2 change again by the table.
* Column zero has either zero or four departures so far. Any intermediate
  count leaves a nonzero colour waiting for its next read.

This gives three or seven departures, both odd. The arithmetic is
checked separately by `row_witness` in [RecordJoins.lean](scripts/RecordJoins.lean).
Losing two end rows, at most 529 exceptional rows and the
current head row gives at least m−532 different witness rows. Each
witness was written in cycle i−1 or i and is read in i or i+1.
For m > 532 the most distant is at least
(m−533)/2 rows away, and a return spanning that distance r from
the cut has b−a ≥ 2r by unit speed.

**Upper bounds and censoring.** The horizontal read windows [−2,47] shift
three west per cycle. Two cycles sharing a read site differ by at most
16 indices. For a live link at a cut in i both endpoints thus occur
in cycles i−16 through i+16. Together those cycles cost O(m) updates.
This bounds the number of departures, distances, gaps and necessary
follow-up. In particular all reads before S_{i+17} suffice for an
exact reconstruction at any cut of cycle i. Since t = 12i²+O(i)
throughout cycle i, the claims follow.
The number of overlapping pairs at a cut is consequently Θ(t).
This counts actual nonzero symbols needed to reproduce the reads by
erasure alone. It gives no lower bound on the number of independent
bits or the size of a compressed description of the sweeper.

## 8. How memory varies within a sweep

The following sharper deductions came out of the referee pass. They
use no fit. Write L(t) for the live count, R(t) for its maximum distance
and z = y(t)−(29−i) for head depth below the top of B_i. Uniformly at
all cuts of cycle i as i grows,

    R(t) = max(z, m−1−z) + O(1),
    L(t) = 2m + 2z + O(1).

**Radius.** The witness rows in §7 miss at most a constant number at
either end, giving the lower bound. The head stays in the cycle window,
with only bounded vertical padding beyond B_i. Both endpoints of any
live link lie within 16 cycles of i, so the rows available to such
links lie in B_i with only bounded additional padding. Horizontal
distances are bounded by the window width plus 16 shifts. This gives
the matching upper bound, including when the head is outside the bulk.

**Count.** This part also uses the stage certificates. For large i
discard rows outside the common bulk of cycles i−16,…,i+16 and rows
exceptional in §7 for any of those cycles. Only O(1) possible live
rows are lost, each with O(1) possible live sites by the same window
bounds. On every remaining row, cycle i has the exact table in §7.
Earlier cycles read only x ≥ 1 and later ones only x ≤ −1 on this
row, in cycle-i coordinates, by the table translated three per cycle
within that range. More distant cycles cannot supply a live endpoint.

The five stages in [cycle_chain](../../archive/2026-10-rlrlll-macro-transition/lean/Cycle.lean)
are a bounded top routine, i downward tiles, a bounded bottom routine,
i upward tiles and a bounded top finish. See the three instantiations
in [L4Data](../../archive/2026-10-rlrlll-macro-transition/lean/L4Data.lean),
the [iteration proof](../../archive/2026-10-rlrlll-macro-transition/lean/IterB.lean)
and the literal [rows and tile certificates](../../archive/2026-10-rlrlll-macro-transition/lean/Data.lean).
Each tile has three rows. A downward tile replaces A, bulk, bulk
by rp, rp, A, writing “rp” here for either identical row of the
two-row list. An upward tile replaces rp, rp, Ap by Ap, rpp, rpp.
The moving single row advances two rows per tile. Success on the
three-row input means all its reads stay inside it, even when the
last step lands outside. Thus apart from O(1) rows at the two ends
and at the current tile, all rows above the head are rp. Below are
untouched bulk rows on descent and finished rpp on ascent. During
the bounded top routines all but O(1) rows are untouched or finished,
and during the bottom routine all but O(1) are rp.

An extra check on the exceptional rows is possible here. Across
columns −2 through 2, the minimum increments mod six in the three
downward tile rows are (1,2,1,0,0), (1,4,4,1,0), (0,2,3,1,0).
They sum to the full 20 steps. On return each of the first two
rows needs (0,0,0,1,1), consuming all four steps. Thus there are
no further departures, including colour wraps. Each interior bulk
row of depth 1 through m−3 goes from bulk to rp (possibly through A)
then to rpp (possibly through Ap). The top routines reach at most
depth 0 and the bottom routine reaches no higher than m−2. Hence
each such interior row is exact and in B_{i−1}. With these additional
facts the parity lower bound in §7 improves to **m−4** live rows
after removing the current head row.

| Status | Colours at −2,−1,0,1,2 | Live columns |
|---|---|---|
| Untouched | 0,0,0,1,4 | 1,2 |
| Descended (rp) | 1,4,4,2,4 | −2,−1,1,2 |
| Finished (rpp) | 1,4,4,3,5 | −2,−1 |

To verify this table, columns 1 and 2 have prior writes from i−1
and are live until their last current-cycle read. The partial counts
in rp are forced by the colours and the exact totals, with no possible
wrap. Thus both still await a read there. Columns −2 and −1 are live
after their first writes, since they are needed next cycle. Column 0
has no previous or later cycle read within reach and its four current
departures are complete by rp. Sites outside these five columns cannot
link past to future on a retained row. There are z+O(1) rows of type
rp and m−z+O(1) of the other two types together. This proves the count.

Since m/√t → 2/√12 and every bulk row is visited during each cycle,
both extreme depths and the middle occur to within O(1) every cycle.
The resulting limits are

| Quantity | liminf | limsup |
|---|---:|---:|
| R(t)/√t | 1/√12 | 2/√12 |
| L(t)/√t | 2/√3 | 4/√3 |

These are hand deductions about the ideal seed. The count profile
uses more than the parity proof. In particular it depends on the
intermediate row states, not just the total time and displacement.
