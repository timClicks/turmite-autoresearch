# Opposed passages in the continuous RRLLR walk

25 December 2026. Partial theorem. The independent-cycle conjecture
remains open. The estimate here uses the chronological order of the
crossings and holds at every stop including a first landing. It does
not require a return to home or an assumption about the size of the
explored region. The only computer assistance is a small exact check of
local inequalities, reproduced by
`uv run --frozen experiments/active/2026-12-rrrll-shifts/scripts/check_continuity.py`.
There is no finite-horizon assumption.

## What is left to count

Use the [face coordinates and definitions](DISCOVERY.md), with x east
and y north, home (0,0). Start RRLLR at the origin, north, all sites
at colour zero. Fix integers d,T ≥ 0. S consists of the vertices at
distance |x|+|y| > d. B is the pre-turn time at distance d, F the
number of vertices reached in S including the landing at T, and k
the independent-cycle count of the simple graph G of crossings inside S.
A site is an edge. Use **all** edges touching S, including the cut.

The stream of crossings at a site consists of pairs of consecutive
left instructions A,E, possibly followed by an unmatched A. Call a
completed pair **parallel** if both crossings went in the same direction,
and count it once, with multiplicity across successive pairs. Let M
count these parallel pairs. An A and an immediate return through that edge never
contribute. Our first bound is

    k ≤ 2F,       F ≤ 225 (B + 1 + M).                         (1)

We can discard most types of parallel pairs in a coherent flow.
Here is one precise version with deliberately large constants.

Choose an integer L ≥ 10⁶. Take a centre (a,b) with |a|,|b| ≤ L.
For every horizontal edge set j to the smaller distance of its endpoints
from x=a. For every vertical edge set j to d−1 **minus** the smaller
distance of its endpoints from y=b. Labels can be negative. Partition
the integer line of labels into intervals of L consecutive integers,
using a common offset. Classify each parallel pair as outward or inward
relative to this centre. In each interval count only the **smaller**
of these two counts. Sum these minima to obtain N.

**Theorem.** For each d,T one can choose the centre and offset with
at most 4F/L reached S vertices on the seams defined below. For **every**
such choice,

    F ≤ 40,000 L (B + 1) + 40,000 N.                           (2)

In particular every prefix with coherent parallel traffic (one direction
in each interval for such a choice) has k = O(B+1) uniformly at fixed L.
An equivalent target for the full conjecture is an affine
bound in B on the minimum N over the allowed choices. We prove necessity
at the end. The intervals are groups of **cuts**, not patches of nearby
sites. A westward and an eastward pair can be opposed even far apart
along a cut. Conversely a horizontal and a vertical cut can be coupled
by the condition that the potential be nearly constant on layer d.
The shift of the centre matters. (2) makes no assertion that the original
unshifted axes always have few visits.

## Reduction and the clock account

At every vertex other than home the number of incident marks (an A
waiting for E) is odd just when active. Each crossing toggles one mark
and both active indicators, proving this from the empty initial board.
Orient each mark as its A crossing.

Use [Miller's return deletion](https://github.com/josh150/rrrll-logarithmic-growth/blob/a113641a1e73fc54e25b547cce4722e2f3e37c6a/PROOF.md).
Replace A, three rights on the child, and E back through the same edge
by one right on the parent, until impossible. The pose and marks at the
end are unchanged. This is a visible path, with synthetic rights. Each
deletion removes one complete opposite pair at its edge. It leaves all
other pairings, directions and open marks intact. A marked port always
forces E. Each surviving right replaced either an original right or a
whole deleted trip starting at that port. In particular it requires a
raw read there. We only impose site clocks on the raw path.

For an incident edge e let r,c be its raw right and crossing counts and
o = c mod 2. Write

    D_e = r − c − o,       D = Σ D_e,       O = Σ o.

For c=0 this is r. Otherwise with p=ceil(c/2) we have r ≥ 3p−1
(two initial rights and three before each further A), so D_e ≥ p−1.
In particular, if a crossed edge has D_e=0, it has seen exactly RR A
or RR A E. Put D* = Σ D_e over crossed edges only.

Write R−C for rights minus crossings **based in S** on the fully
reduced path. Then

    D + O ≤ R−C + 3B.                                         (3)

Indeed the raw difference over incident edges adds at most B to the
raw difference based in S. In a deletion the raw-minus-reduced
difference is +2 at the child and −2 at the parent. An increase for S
costs a distinct original entry from layer d. There are at most B.
In particular (3) does not silently treat a reduced right as a raw one.

## The oriented local inequality

Decompose the reduced path at a vertex v in S into stays from entry to
exit. Number ports 0,1,2,3 clockwise. A completed stay arrives at i
and departs at j after scanning clockwise through length l, counting
the departure and excluding entry. Its contribution to R−C is l−2.
Here l is 1,2 or 3. Odd degree forces an exit by the fourth port,
and an exit at the fourth would be the deleted return. There are at
most three rights in the final incomplete stay. At the final vertex
omit the last arrival and its incomplete stay from the local calculation.

Between stays record which ports have open marks, I for an A into v,
U for an A out of v. This mask starts empty and always has even size.
A stay toggles both endpoint ports, with new marks I at i and U at j.
The skipped ports must be vacant. Count a parallel incidence q for
each arrival erasing I and departure erasing U. Each parallel pair
can contribute at most twice in total. Put

    P = clockwise distance from I to U minus 2
        if there is exactly one of each, and 0 otherwise.

For every such transition,

    l − 2 − q ≤ P(after) − P(before).                          (4)

We use either of two terminal mark charges. The flat charge is 1/2
per mark. For the tilted charge, rotate so that ports 2 and 3 point
in the directions in which a chosen function increases. The table
gives **twice** the charge.

| mark | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| I | 1 | 3 | 1 | −1 |
| U | −1 | 1 | 3 | 1 |

Both total charges at a face dominate P. Thus the local slack

    g(v) = terminal charge + Σ q − Σ (l−2)

is a nonnegative half-integer. At the final vertex use the mask before
the omitted arrival. That differs from the actual mask by one port.

**Finite verification and scope.** [The checker](scripts/check_continuity.py)
tries all 3⁴ masks of vacant, I, U, retaining even size, and all ordered
distinct ports subject only to vacant skips. Its 236 transitions verify
(4) and both charge inequalities, with integers after doubling.
This covers every reduced stay regardless of earlier visits.

We also need two equality cases at a nonfinal face where every crossed edge has D_e=0 and no incident
edge has more than one A. There are at most eight incident crossings,
so at most four completed stays. A port sealed by E cannot be read
again when every crossed edge there has D_e=0. The checker starts
empty, records sealed ports, and forbids both crossing and skipping
them. It leaves the other vacant ports free, even when a real clock
would impose more restrictions. It tests every prefix. In the following
lists ij means arrival i, departure j.

* Flat, no parallel pairs, g=0 and some open mark. The only words
  are single stays 03, 10, 21, 32.
* Tilted, all incident parallel pairs increasing, g=0 and at least
  one such pair. The only words are (03,03), (10,13), (32,02).
  In particular a parallel arrival can only use port 0 and a parallel
  departure only port 3. Adjacent vertices with a common orientation
  cannot both obey this rule at the two ends of a parallel pair.
  Port 3 at its source is port 1 at the destination.

The claim about sealing requires D_e=0 on crossed edges, not on
uncrossed edges. This distinction will let us spend the latter's
rights on an unfinished journey.

## First bound, paying for the unfinished clocks

Use flat charges and let G₀ denote the sum of g(v). Their total
terminal charge is at most O+1/2. By (3) and the three final rights,

    D + G₀ ≤ 3B + 4 + 2M.                                    (5)

Designate as exceptional the endpoints in S of crossings through
the cut, the final vertex if in S, endpoints of parallel pairs,
endpoints of edges with positive D_e and vertices with g>0.
There are at most

    2B + 1 + 2M + 2D + 2G₀ ≤ 8B + 9 + 6M

such vertices. Only reached vertices need be designated.

An internal open edge must have an exceptional endpoint. Otherwise
both endpoints have just one reduced stay of length three by the
flat equality check. The edge carries an open A, so two raw rights
preceded it. Neither endpoint can have supplied even one. Indeed
at either endpoint the open edge is an endpoint port of its sole
stay and cannot be a skip. Any earlier raw right there lost under
reduction must have been removed as one of the three child rights
in a deletion with this vertex as child. That entire deletion lies
before the surviving A (a surviving crossing is never inside a
deleted block). Its return E seals a port. But the length-three
stay uses **all four ports**, starting with its arrival. When the open A is the departure,
a deletion
containing the earlier right could conceivably be nested after the
surviving arrival. That too is impossible. From that arrival onward
its I port stays marked forever. A deleted trip into this vertex
would have to use that port either as an A entry or as one of its
three visible right scans, both forbidden. Deletion intervals are
disjoint or nested by the substitution rule. This addresses rights
lost even several levels down a deleted tree.

Away from the exceptional set and its neighbours, every crossing
is paired and opposite, with exactly four total reads on its edge.
At such a reached vertex the raw counts of reads from this vertex at
the four ports are identical. Indeed the count at the next port equals
that at the current port minus departures there plus arrivals there.
There is no initial or final correction. Call the common count h.
At a discovery from one such vertex to another, the parent supplied
the two initial rights and A. Thus the child has h ≤ 1 and cannot
itself make a discovery. Following two discovery ancestors therefore
puts every reached vertex within distance three of the exceptional
set (roots are cut endpoints). A radius-three ball has 25 vertices.
This proves (1).

## Using continuity

For the stated partition take h on the integers with increment +1
on a block of labels if outward parallel pairs are at least as numerous
as inward ones, and −1 otherwise. Thus h(j+1)−h(j) is constant within
each block. Here h is a new function unrelated to the local port count.
Use the potential on the whole lattice

    Φ(x,y) = h(|x−a|) − h(d−|y−b|).

Every step along an edge changes Φ by ±1. In the positive blocks
moving outward increases Φ, in the others moving inward increases it.
Exactly N parallel pairs decrease Φ. At every point of the actual
layer d we have |Φ| ≤ |a|+|b| ≤ 2L. This is why the two sets of cuts
are indexed together. The same construction works for any choice
of signs if N counts decreasing pairs.

A seam vertex is one where the two adjacent slopes along either
coordinate disagree. A uniform average over a,b in [−L,L] and block
offset in [0,L−1] gives at most 4F/L reached seam vertices. Indeed,
in each coordinate the centre line costs probability 1/(2L+1)
and off that line the two labels are consecutive, separated by a
block boundary with probability 1/L. This is a finite averaging
argument. Fix any choice meeting the bound.

Put the reached seam vertices and the final vertex if in S into a
set of size X ≤ 4F/L + 1. Use flat charges there. At all other reached
vertices in S, rotate the table so the two increasing directions
are 2 and 3. The local orientation is the same at adjacent nonseam
vertices by separability of Φ. Let G₁ be the sum of these slacks.

On an internal open edge with both endpoints outside X, terminal
charges sum to 1+σ where σ is the sign of its step in Φ. At edges
touching X the error in this upper bound is at most 2 per edge
(each flat charge is 1/2). A cut edge with an open mark costs at
most 2 extra. There are at most 2B crossings of the cut. Including
the possible discrepancy of one final incidence separately, (3) gives

    D + G₁ ≤ 7B + 4 + 8X + 2M + Σ_open σ.

To see the sign, G₁ equals total terminal charges plus the wrong
erasures minus the reduced difference on complete stays. The total
charges are bounded by O + Σ_open σ plus the errors. An opposite
pair contributes zero net displacement. Increasing and decreasing
parallel pairs contribute +2 and −2. Consequently

    2M + Σ_open σ = 4N + Δ,

where Δ sums the Φ changes of all crossings touching S.

This is where the continuous trajectory matters. Partition those
crossings into the actual exterior excursions. The differences
telescope from the departure on layer d to the return on that layer,
at cost at most 4L per complete excursion. No constraint is needed on
the intervening interior travel. If the last excursion is unfinished,
its first crossing costs at most one. The rest costs at most w+z,
where w and z are the numbers of columns and rows in the **one**
connected component of G containing its landing at T, by unit slopes
and connectedness. Set w=z=0 if there is no unfinished excursion.

## Paying the terminal displacement

For each of these w columns, the horizontal slope is fixed throughout
the column unless the column is a seam. Select the topmost vertex of
the component if the horizontal slope is negative, the bottommost
otherwise. For each of the z rows select the leftmost vertex if the
vertical slope is negative, the rightmost otherwise. In a seam column
or row choose either extreme. Use the port facing out of the selected
extreme. There is no crossing through it to another S face, or that
face would be in the component. All selected edges are distinct.

Discard selections at X (at most 2X) or on an edge crossed through
the cut (at most 2B). A remaining selected port that was read costs
at least one unit of D−D*, even if read from the other side. At a
remaining selected vertex the chosen ports are among 0 and 3 in the
rotated numbering. This follows by checking increasing directions
south and west and rotating.

**An unread selected port costs at least two units of local slack,
and two at the same vertex cost at least four.** To check this, an
unread port precludes any deleted visit with this vertex as child
(such a visit uses all four ports). A reached nonfinal vertex with an
unread port therefore has at least one completed reduced stay and no
deleted crossing incident to it as child. With 0 unread, the only
stays are 12, 13 and 23. With 3 unread, they are 01, 02 and 12.
Call the multiplicities in either list a', b', c'. At the first
available port all crossings enter and at the last all leave.
Let x'=a'+b', y'=b'+c'. The contribution from length-one stays
and parallel incidences is at least

    a' + c' + floor(x'/2) + floor(y'/2).

Here the two end ports have only one direction on the reduced path.
Every second such crossing erases a mark from that same direction.
The charges at the three available ports are nonnegative for these
directions. The bound is at least the number of stays minus one.
For up to four stays the checker adds the charges for odd counts
using the table (a lower bound of 1/2 at the middle port).
If both 0 and 3 are unread, only 12 occurs and both open endpoints
cost 3/2 each when present. This proves the claim also with repeated
clocks. No equality-case restriction on D* was used here.

Consequently

    w + z ≤ 2X + 2B + (D−D*) + G₁/2,
    D* + G₁/2 ≤ 4N + (4L+9)B + 5 + 10X.                      (6)

The second bound spends no surplus at a crossed site on the terminal
displacement. It retains half the local slack.

## Why most increasing pairs must now be paid for

Flag X, the S endpoints of cut crossings, endpoints of decreasing
parallel pairs, endpoints of crossed edges with D_e>0 and vertices
with positive slack. At most

    Y = X + 2B + 2N + 2D* + 2G₁

vertices are flagged. Every parallel pair touches a flag. Otherwise
it is an internal increasing pair, neither endpoint has an incident
repeated crossing pair or a post-E read, and both have zero tilted
slack with a common orientation. The tilted equality check excludes
exactly this possibility. Each flagged vertex has at most four
incident edges. Additional pairs at a site cost at most D_e in count,
so

    M ≤ 4Y + D* ≤ 8N + 8B + 4X + 16(D* + G₁/2)
      ≤ 72N + (64L+152)B + 80 + 164X.

By (1) and X ≤ 4F/L + 1 this gives

    (1−147600/L) F ≤ 225 (72N + (64L+153)B + 245).

For L ≥ 10⁶ this implies (2). None of the constants is optimised.
The same estimates bound the number of parallel pairs itself. For
L=10⁶, substitute X ≤ 4F/L + 1 and (2) back into the estimate on M.
The coefficient of N is at most 72 + 656·40000/10⁶ < 100, and that
of B is at most 64·10⁶ + 152 + 656·40000 < 10⁸. Thus

    M ≤ 10⁸(B+1) + 100 N.                                     (7)

Equivalently, with the cut and shift conditions above, at least
(M−100N)/10⁸ − 1 visits to the separating layer are required.
This conclusion concerns whole prefixes, not individual excursions.

## What the reduction does and does not imply

If the desired cycle bound holds, the [branch theorem](DISCOVERY.md)
implies F = O(B+1). Then [the earlier occupation estimate (3)](CONTRACTION.md)
gives V = O(B+1), so N ≤ M ≤ V+B = O(B+1). Conversely (2) gives
the cycle bound from such a bound on N. All estimates are uniform in
the stopping time and the layer. Only the necessity direction of this equivalence
uses the older occupation bound.

In particular a hypothetical failure requires many **opposed** pairs
even after choosing which way to count each group of cuts. To make
this quantitative, fix L and take a sequence with k/(B+1) unbounded.
Along a subsequence with that ratio tending to infinity, for every
allowed partition liminf N/F ≥ 1/40000. This statement includes
the time spent arranging second passages and the unfinished trip.

Continuity pays for a directional excess. It does not tell us how
often two corridors can carry compensating traffic. A circulation
around an annulus can make the signed displacement vanish in every
separable potential. No claim is made that such an abstract current
is a feasible blank RRLLR history. Bounding this remaining count is
open. In particular this argument does not prove logarithmic growth.

### A version with no site multiplicities

In each interval match outward to inward parallel pairs one to one.
Exactly N matches are possible over all intervals. From such a matching
greedily keep matches with disjoint **sites**, discarding a match if
either site has already been kept. A match may use the same site
twice, in which case it reserves just that site. Write J for the
number retained. The at most 2J reserved sites meet every original
match. Each match can be assigned a distinct raw crossing at a reserved
site. Those based outside S use at most B steps. The inside steps are
based at at most 4J faces, so [(5) of the occupation note](CONTRACTION.md)
with RRLLR weight two yields

    J ≤ N ≤ 50B + 350 + 3,880,800 J.

Thus even an affine bound on the number of **site-disjoint** matches
suffices at fixed L. Long repeated traffic on a few exceptional sites
cannot defeat the conclusion. A same-way pair u→v, u→v necessarily
has an intervening continuous walk from v back to u avoiding that edge.
It is the supply of many such detours with opposed projections that
remains to be explained.

## Two direct boundary-cost corollaries

**Two directions in one quadrant.** Suppose all parallel pairs except
P of them go east on edges with both x coordinates nonnegative or
north on edges with both y coordinates nonnegative. Their orthogonal
coordinate is unrestricted. Then uniformly in d and T,

    F ≤ 4·10¹⁰(B+1) + 40,000 P,      k ≤ 2F.

Take L=10⁶ and restrict a and b to [−L,0]. Each coordinate's seam
probability is now at most 1/(L+1)+1/L, so a choice with the same
seam guarantee still exists. All the specified pairs are outward,
hence N ≤ P. Rotate the statement freely, or interchange all the
specified directions (then the pairs are inward). For example,
an arbitrary number of eastbound double passes east of home cannot
by themselves give an unbounded ratio k/(B+1), even if the
intervening return trips go far inside the charged layer.

**Any two directions with a bounded spread of return points.**
Choose any one of Φ = ±x ±y and let P count decreasing parallel pairs.
Let W be the range of Φ at the actual departure and return points
on layer d for completed exterior excursions (zero if none). Then

    F ≤ 225 (72P + (16W+153)B + 245).

Use the same proof with no seams, X ≤ 1 and 4L replaced by W in the
excursion estimate and (6). The final displacement still uses exposed
ports. This applies anywhere in the plane. For the home layer W=0.
In general W can be as large as 2d, so this corollary alone gives
no uniform result for unrestricted directions and arbitrary d.
