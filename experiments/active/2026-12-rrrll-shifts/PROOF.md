# A uniform bound on local time far from home

Here is a partial answer to Q19/Q25. It uses Josh Miller's
[faceSet_window](https://github.com/josh150/rrrll-finite-starts/blob/281f753996d91165139c4d9750fe4defdf0fe660/window/Window.lean)
and its definition of stock, taken as given. The application to expanding balls
below is our derivation. We did not recheck Lean.

## A ball centred at the destination

Fix a uniform starting phase p of RRRLL, home face o and any face f at graph
distance m from o. Use the arrival convention and coordinates in the [registration](README.md).
The accessible faces form a square lattice with diagonal steps. Transforming
(x,y) to ((x−y)/2,(x+y)/2) turns these into unit axial steps. Thus the ball
is a diamond in transformed coordinates and a square restricted to the accessible
parity in the original ones. Each physical site corresponds to one graph edge.

Write V(j) for pre-turn time in the radius-j ball around f, over any T moves.
Let q = 49/50 and w be the initial weight per site.

| p | word | w |
|---|---|---:|
| 0 | RRRLL | 0 |
| 1 | RRLLR | 2 |
| 2 | RLLRR | 4 |
| 3 | LLRRR | 6 |
| 4 | LRRRL | 3 |

These are Miller's weights. To see their meaning, let W be the last column
indexed cyclically. For a read of phase i, five times the crossing indicator
minus two equals W(i) − W(i+1). The sum over reads at a site telescopes.
For p = 4 all edges start marked. Each face then has four marked corners.
For p < 4 each has zero. In both cases only home starts with odd parity
after including the ant. This checks the off-face hypothesis even in the
all-marked case.

For j < m the ball omits home and expands to the next ball. It has
1 + 2j(j+1) vertices and 4j² internal edges (count horizontal edges by
rows, then double). Counting four edges per vertex and subtracting internal
edges once gives 4(j+1)² distinct incident sites, including unread ones.
The local estimate therefore gives

    V(j) ≤ q V(j+1) + (49/100) w · 4(j+1)² + 7.

Iterate to m, use V(m) ≤ T and extend only the nonnegative error sum to
infinity. With G of mass (1−q)q^i at i ≥ 0, its mean is 49 and variance 2450.
Consequently

    V(j) ≤ q^(m−j) T + K_p(j),                  0 ≤ j ≤ m
    K_p(j) = 350 + 98 w ((j+50)² + 2450).

In particular **each individual face** gets at most q^m T + 350 + 485100 w
visits. The allowance is independent of time and of the area explored. It
applies simultaneously to every face because the argument was deterministic.
The bound even allows nonuniform phases of weight at most w provided every
nonhome face starts with even marked degree. Miller's diagonal escape example
has that property. This is a warning about what the estimate can prove.

## What would finish the argument?

All faces with at least K_p(0)+1 visits lie within log(T)/log(50/49) of home.
More generally, fix α < 1 with α ≥ 0. At the first hit of every sufficiently
large m, it suffices to find **one** j ≤ αm for which the pre-hit count
B(j) exceeds K_p(j). These are integers, so 1 ≤ q^(m−j) T, and

    m ≤ log(T) / ((1−α) log(50/49)).

This asks for just a quadratic count in one ball if j grows proportionally
to m. No independence, common growth coefficient, or monotone one-layer
ratios are required. The site differs from its face label by at most one
per coordinate. Taking the last record through a horizon transfers the
upper bound to site radius and hence the inclusive box side. Miller's
[mixed-word lower bound](https://github.com/josh150/rrrll-finite-starts/blob/281f753996d91165139c4d9750fe4defdf0fe660/PROOF.md)
would give the other direction.

The missing step is to rule out records reached through a region of low
occupation. The constant in K is large. A single transit only guarantees
B(j) ≥ j, which cannot overcome it. In particular the estimate does not
bound the largest radius of a face visited just once. It gives no classification
of any shifted word.

## A sufficient condition using only nearby sites

2026-12-25, after registering P6–P8. For the literal RRLLR walk let e be
a site, viewed as an edge between the two accessible faces. At a first
face record, let i(e) count reads and c(e) count crossings. Put

    z(e) = a c(e) − b i(e),   (a,b) = (5,2) or (99,40).

Choose a nonnegative integer r. Suppose every positive z can be paid from
negative z at line-graph distance at most r, without using any unit twice.
Equivalently, each subset of positive sites has total demand no greater
than the supply in its radius-r neighbourhood (capacitated Hall condition,
or split each site into unit copies). Sites between endpoints of a payment
need not have been read.

Take **any** set S of faces excluding home, E its incident sites, and
F the sites within r hops of E. Every payment to E comes from F. Hence

    a C(S) − b I(E) = Σ_E z ≤ Σ_(F outside E) max(−z,0)
                            ≤ b I(F outside E).

Here I counts reads and C crossings. Every read at a site of F has
pre-turn face at most r+1 steps from S. This follows by following the
chain of shared endpoints from a face of S to the read's face. Thus

    a C(S) ≤ b V(expand^(r+1) S).

Apply Miller's [local_window](https://github.com/josh150/rrrll-finite-starts/blob/281f753996d91165139c4d9750fe4defdf0fe660/window/WindowLocal.lean)
with its additive 7. The parity condition holds as above. Put L = r+1
and q = 49b/(20a), either 49/50 or 98/99. For d ≥ L at a first record m,

    H(d) ≤ q H(d−L) + 7.

If r is bounded uniformly over all sufficiently large records, choose
k = ceil(log(T)/log(1/q)). Then H(kL) ≤ 1 + 7/(1−q), and unit speed
gives m ≤ kL + 1 + 7/(1−q). This proves the desired upper bound
**if the uniform matching exists**. A uniformly bounded unmatched
demand D also works by replacing 7 with 7 + 49D/(20a). Finite failure
of one particular choice of r and D leaves the general criterion open.

### Why the second weighting is different

At RRLLR read counts i = 5h + s with 0 ≤ s ≤ 4, the number of crossings
is 2h + max(0,s−2). The exact and relaxed balances by residue are

    5c − 2i   = [0, −2, −4, −1, 2][s]
    99c − 40i = [0, −40, −80, −21, 38][s] − 2h.

Thus only sites with exactly 4,9,…,94 reads can need help in the relaxed
version. In particular the proof need not explain a dense patch of sites
ending at phase zero if they all received at least 99 reads. These
deterministic identities are independent of any fit or stationarity claim.
