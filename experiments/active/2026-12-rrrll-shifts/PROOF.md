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
