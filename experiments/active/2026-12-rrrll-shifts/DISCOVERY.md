# The cost of a branch in the discovery tree

25 December 2026. A partial answer to [the first-discovery question](CONTRACTION.md).
No simulation or assumption about typical clocks enters this argument.

Take the five literal starts in the [registration](README.md). For any d,T ≥ 0
let S be the faces strictly beyond layer d. Let B be pre-turn time on
layer d and F the number of distinct S faces reached, including the landing
at T. Write G for the **simple** graph on these F faces with just the
internal edges actually crossed at least once. Let

    k = |edges of G| − F + number of connected components of G.

This is the dimension of the cycle space, zero for a forest. In particular
two opposite traversals of one edge create no cycle. The square graph here
is the lattice of accessible right faces, with a port for each physical site.
Use [Miller's clockwise convention](https://github.com/josh150/rrrll-logarithmic-growth/blob/a113641a1e73fc54e25b547cce4722e2f3e37c6a/PROOF.md).

**Theorem.** For RRRLL, RRLLR and RLLRR,

    F ≤ 1,000,000,000 (B + k + 1).                              (1)

Thus on these three starts it suffices to bound the number of independent
cycles, irrespective of their length. A second route through an arbitrarily
long branch costs just **one** in k. Even arbitrarily many complete trips
out along a tree and back, interspersed with other excursions, cannot
violate the conjecture on their own. The converse follows from k ≤ 2F.

The constants below are deliberately loose. The local combinatorics will
first give an estimate **without Miller's bound**, in terms of the actual
traffic at a small set of junctions. We then pay for that traffic using
Miller once. The proof does not assume that the graph is known to the ant.

## What a first entry permits

At an unseen face none of its ports has ever been crossed. On an R-first
start write a = 3, 2, 1 respectively for the initial number of rights.
Every port has between zero and a prior reads, all from the other side.
On entry the incoming port has exactly a such reads and takes the first
left A. Its next read must be the second left E. Inspect the other three
ports clockwise in order. The first with a prior reads gives an immediate
exit there to an **old** face. If there is none, all three give rights,
then E returns through the incoming port. A port with fewer than a prior
reads can be partly prepared. A face with three untouched other ports
always sends the ant back. The first stay cannot discover another face.

For LLRRR and LRRRL every port at the unseen face is untouched before
entry, since even one read would have crossed. The entry is A or E,
respectively. The next clockwise port forces a left to a neighbour
which may be old or new. Four successive lefts restore the original pose.
These descriptions give the exit from the local data whenever the walk
continues that far. They make no sufficiency claim about global reachability
of arbitrary lists of prior reads.

## Mark a small part of the forest

Keep the first-discovery edge for each S face first reached from S.
This gives a forest rooted at the r faces discovered from outside S.
There are at most B such roots. The number of other edges of G is

    k + r − number of components ≤ k + B.

Make terminals of both endpoints of those other edges, all S endpoints
of crossings through the boundary, and the final face if in S. There
are at most B entries and at most B exits across the boundary. Hence the
number t of terminals is at most 4B + 2k + 1.

Retain in the forest all paths from roots to terminals. Call this the
skeleton. Put all terminals and all skeleton vertices with two or more
skeleton children in J. Since every leaf is a terminal, |J| ≤ 2t.
All remaining skeleton vertices are **ordinary**. Each has two skeleton
ports, one parent and one child. Every crossed edge there apart from
these two leads down a hanging tree. At a vertex outside the skeleton
every crossed edge is a forest edge, and none goes through the boundary.

## How many faces can hang from one port?

For a hanging vertex v let m(v) be the total number of entries from its
parent. Each such entry is matched to a return before T, since this is
the only way out of its subtree and the final face is elsewhere. On the
first entry its parent port reads A. Until it returns it cannot read
that port from the parent side. On its first encounter with the port
from v the instruction must be E. The same holds on every subsequent
trip, since the next crossing after E is A.

During one trip each of the other three ports is scanned **exactly once**
from v. A detour to a child resumes at the next clockwise port after it
returns. In particular a child makes no right reads on its own parent
edge. This reasoning uses the order of scans even if the trips are nested.
There is no assumption on the duration of the detours.

For a child u of v write b=m(u)>0. The first trip needs at least two
scans from v (a rights, then A), and each further trip needs four
(three rights, then A). Thus

    m(v) ≥ 4b − 2,       4 h(b) ≤ h(m(v)),       h(x) = 3x − 2.

There are at most three children and h ≥ 1 on positive integers.
Summing down generations, the whole subtree at v has at most 4h(m(v))
vertices, at most 12m(v). All previous trips count even if made during
different exterior excursions.

## Why a long connecting path is expensive

Let C be the number of crossings of skeleton edges with multiplicity,
R the rights at those edges, and H the total pre-turn time at J.
For one skeleton edge with c crossings, the number of A crossings is
ceil(c/2). Let P be their sum over skeleton edges.

Consider an ordinary vertex from arrival along one skeleton port to
departure along a skeleton port. These intervals cover the traffic there
because roots and the final S face are terminals. Ignore detours down
hanging trees, each of which advances the scan by one port on its return.

* After an A arrival the entry port is marked. At most one right can be
  read on the two skeleton ports together, at the other port before a
  reversal.
* After an E arrival the entry port is unmarked. At this active nonhome
  face marked degree is odd. All nonskeleton ports here are unmarked
  at this instant, since their excursions return in A,E pairs or they
  were never crossed. Thus the other skeleton port is marked and forces
  departure. Neither skeleton port supplies a right.

Each interval also launches at most two hanging trips. Consequently

    R ≤ H + P,     number of trips from skeleton to hanging roots ≤ H + 2C.

Now count the same rights by site clocks. At c ≥ 1 crossings at least

    a + 3 (ceil(c/2) − 1)

rights preceded them. This is at least ceil(c/2) for every c, and
at least ceil(c/2) + c/2 for c ≥ 3. Every edge whose child is ordinary
has c ≥ 3. Indeed, at first entry the child has no other previously
crossed port. An exit via a prepared port to an old face would be a
nonforest edge or a boundary crossing, making it a terminal. Hence it
returns immediately after three rights. To discover its skeleton child
it must be entered again through its parent, since any other way in
before discovering a child would also make it a terminal.

Edges whose child is in J contribute at most |J| edges with c ≤ 2. Thus

    P + C/2 − |J| ≤ R ≤ H + P,      C ≤ 2H + 2|J|.

This is where keeping the two kinds of left separate matters. Giving
every arrival permission to scan both ports would lose the estimate.

## Paying for junctions

There are r roots and at most C other skeleton vertices. Adding the
hanging trees gives

    F ≤ B + C + 12(H + 2C) ≤ B + 62H + 50|J|.                (2)

Use [(5) in the contraction note](CONTRACTION.md#how-sparse-would-a-failure-have-to-be)
on J. Since the starting weight is at most four for these words,

    H ≤ 49B + 350 + 1,940,400 |J|,      |J| ≤ 8B + 4k + 2.

Substitution proves (1). In a forest with a single entrance and no
unfinished excursion one can bypass this large coefficient. The hanging
tree estimate applies directly at the entrance if there is only one
boundary edge per component and the last face is outside. Then F ≤ 12B.

## Short circuits suffice

There is a local version. Put D = 10^9. Count vertices Z in G belonging
to a simple cycle of length at most 8D. Then

    F ≤ 2D (B + 2Z + 1).                                     (3)

For each connected component use its plane drawing in isolation. Euler's
formula gives k bounded complementary regions in total. Their boundary
walks have total length at most twice the number of edges, hence at most
4F. At most F/(2D) have length greater than 8D. Each remaining bounded
region has a simple cycle on its boundary (delete spurs and split at
repeated vertices). Count incidences of one such cycle per region with
its vertices. Each region uses at least four vertices and each vertex
is incident to at most four regions. In particular the number of short
regions is at most Z, even stronger than the 2Z used in (3). Absorb the
long regions in (1).

One can even restrict to cycles on which **every** vertex has bounded
occupation. Put L = 10^13 and Z' equal to the number of vertices on at
least one such short cycle whose vertices all have pre-turn time ≤ L.
By (5) of the contraction note at most (49B+350)/(L−1,940,400) vertices
exceed L, each incident to at most four regions. Discard the short
regions whose selected cycle hits any such vertex. This gives directly

    k ≤ F/(2D) + Z' + 4(49B+350)/(L−1,940,400),
    F ≤ 4D (B + Z' + 1).

Thus for these starts even a bound on just this local event is equivalent
to the conjecture. There is no assertion that all local assignments are
reachable. The cutoffs are proof constants, far too large to recommend
literal enumeration.

## Limits

For an L-first start the hanging recurrence would have 4b−3 on its
right. Worse, LRRRL enters on E. In fact counting cycles alone loses
its force here. Split the sequence of moves into maximal runs of moves
landing on previously unseen faces in S. A run has length at most three
and every move is a left. After any such landing the next port has never
been read, so, unless stopped, the next move is also a left. If it ends
the run by landing in S it crosses a previously uncrossed edge to an old
face. Otherwise it exits S. There are at most k+B such internal edges
as counted above, at most B exits and at most one unfinished run. Hence

    F ≤ 3(k + 2B + 1).

This holds for both L-first shifts, so (1) and the short-cycle reduction
also hold for the entire panel (use 2,910,600 in the visit cutoff
calculation). For them many cycles are forced just by discovery. A
useful explanation must account for their cost. In particular a general
claim that closing a circuit requires two independently prepared ends
would already fail on the first four lefts at home.

For the R-first shifts the theorem rules out exploration on trees and
on graphs with too few cycles even if individual returns take arbitrarily
long. It does **not** rule out a growing dense patch with many short
cycles. No logarithmic upper bound for a new rotation follows yet.
