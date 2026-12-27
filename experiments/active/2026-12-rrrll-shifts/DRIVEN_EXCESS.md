# Driven RRLLR squares have quadratic crossing excess

28 December 2026. A limitation on proof methods for the
[RRLLR crossing bound](README.md#why-rrllr-is-the-next-proof-target).
It does not refute the blank-start bound.

## Statement

Take the driven RRLLR squares of [DRIVE.md](DRIVE.md): an n by n square Q of
right faces, n ≥ 1, every site initially at colour zero, with exterior
repositioning allowed between inputs. Let S be the faces of Q, C the left
turns on edges incident to S, I the reads of those edges and U the pre-turn
time on S and its neighbouring faces. Every scheduled read is at a port of Q,
so it is incident to S and based in S or next to it. Hence I = U.

**Theorem.** At the end of the schedule,

    5C − 2U = 5C − 2I = 4n² − 6n − 2.

This is positive for n ≥ 2 and unbounded. The schedule uses 7n − 4 exterior
reads, and the excess exceeds that count for every n ≥ 4. It does not at n = 3,
where the excess is 16 and there are 17 exterior reads.

## Proof

The final colours are those asserted, port by port, at the end of `check()` in
[the drive example](../../../examples/2026-12-rrrll-shifts-drive.rs), whose
reference replay checks them for n = 1..32. The schedule in DRIVE.md fixes them
for every n by induction. Each site starts at colour zero and advances one
colour per read, so the final colour is the read count modulo five.

Count the distinct ports of Q. There are n(n+1) vertical edges (north or south
ports) and n(n+1) horizontal edges (east or west ports).

* Vertical edges: the n top edges end at colour 1. The other n² end at colour 4.
* Horizontal edges in the top row: the two rim edges end at colour 1 and the
  other n − 1 end at colour 2.
* Horizontal edges in lower rows: all (n − 1)(n + 1) = n² − 1 end at colour 4.

For RRLLR the site balance is `5c − 2i = 2 − W(f)`, with W = (0,2,4,6,3) and f
the final absolute phase, which equals the final colour. So the balances by
final colour are 0, −2, −4, −1, 2. Summing over read sites,

    5C − 2I = −2(n + 2) − 4(n − 1) + 2(n² + n² − 1) = 4n² − 6n − 2.

For n = 1 the top row is the only row, and the same counts give −4.

The schedule reads only ports of faces (x, y) with 0 ≤ x < n and −1 ≤ y < n,
and the reads at y = −1 use the north port, which is the south port of (x, 0).
The side reads use the east port of (−1, y) or the west port of (n, y), which
are ports of Q. So no other site is read.

Finally 4n² − 6n − 2 − (7n − 4) = 4n² − 13n + 2, which is −1 at n = 3 and
positive for n ≥ 4.

## Check

[scripts/driven_excess.py](scripts/driven_excess.py) replays the checker's read
schedule symbolically, without simulating turns. It counts reads per site,
compares final colours with the checker's assertions, confirms that every read
site is a port of Q, and sums the balances. For n = 1..64 there were no colour
mismatches and no read site off the square, and the excess matched the formula
in every row ([results](results/driven_excess.csv)). The existing reference test
`cargo test --release --locked --example 2026-12-rrrll-shifts-drive` passed.

## What this rules out

Suppose an argument proves `5C − 2U ≤ A` for a constant A, or more generally
`5C − 2U ≤ α·(exterior reads) + β·(perimeter) + γ·(resets) + δ`, and the
argument applies to these driven squares. The right side is O(n) here, and the
left side is quadratic, so no such argument exists. The same holds with any
bound that is affine in the exterior reads, the perimeter and the resets.
A proof of the blank-start bound must therefore use a property that the driven
squares lack, such as the continuity of one blank walk, which
[CONTINUITY.md](CONTINUITY.md) uses for discoveries.

## A weaker sufficient bound

The constant is not needed for logarithmic growth. Suppose
`5C − 2U ≤ K B + A` on every home tail at every prefix, with B the time on the
separating layer. Miller's local estimate `20V ≤ 49C + 140` gives

    V ≤ (49/50) U + (49K/100) B + 49A/100 + 7.

With U = V + B this yields `V ≤ (49 + 49K/2) B + 49A/2 + 350`, so V = O(B + 1).
Iterating the resulting contraction over layers bounds the record by a
logarithm, as in the [contraction note](CONTRACTION.md). By
`X = 5C − 2U ≤ 4F` for RRLLR (same note), any affine bound on the discoveries F
in terms of B also gives this weaker crossing bound. So the constant target is
sufficient but stronger than the logarithmic conclusion needs.

## Limits

The driven squares are not blank walks and not home tails of a continuous
trajectory. Nothing here shows that blank RRLLR violates `5C − 2U ≤ A`, and the
blank prefixes checked earlier kept the excess negative. No new blank run was
made.
