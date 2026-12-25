# Two passes prepare a whole new row

25 December 2026. A counterexample to an auxiliary assertion about
arbitrarily driven patches. **It does not disprove the radial conjecture.**

## Statement

Take an n by n square Q of the right-face graph, n ≥ 1. Use coordinates
east and north, so clockwise order is W,N,E,S. All physical sites start
at colour zero in the stated word, including every edge from Q to its
exterior. Use one ant. Whenever its current face is outside Q we allow
choosing another outside face and its next port. This selection changes
no clock. Every read, including every input, executes the ordinary turn,
increment and step. Inside Q the trajectory is compulsory. Charge one
unit for **every** read based outside. Only nearest exterior neighbours
are used. A reset can be as far as the other end of a row.

**Theorem.** With these controls there are schedules with the following
counts. All n² faces receive at least four pre-turn visits.

| Word | Exterior reads | Interior reads | Maximum reads per site |
|---|---:|---:|---:|
| RRLLR | 7n−4 | 8n²−4n | 4 |
| LLRRR | 3n | 8n²−4n | 4 |

In particular no fixed constants can bound discoveries in such patches
by an affine function of input count, even with an additional term
proportional to perimeter. The same obstruction holds with an extra
bounded charge per intervention. There is no permission to write clocks,
to select an interior corner, or to change the starting phase of an
individual site. In both examples every interior horizontal and vertical
edge is crossed twice. In particular the internal crossed graph has
(n−1)² independent cycles, the dense case left by [the tree argument](DISCOVERY.md).
Every interior face has the correct marked-degree parity throughout.
Exterior resets cannot change the active indicator at any interior face.

## RRLLR from the bottom up

Call the two left instructions A and E in order. A bounce north consists
of A at a north port, rights at W,N,E in the row above, and E at S there.
The ant resumes at the east port of the lower face. This uses five moves.

Prepare the bottom row by bouncing into each face from below, west to
east. At each bottom edge use two exterior rights before the initiating A,
resetting the exterior pose as needed. These bounces work. When the ant
scans W in the upper face it has either zero or one previous read there
(the eastern scan of the preceding bounce). N and E are untouched.
Thus each gets a right and the entry edge returns the ant as claimed.

After these bounces the row satisfies the following conditions.

* Internal horizontal edges have received two rights, one from each end.
* Each horizontal edge leading out of the row at either end has one right.
* Each north port has one right. All edges strictly higher, apart from
  the shared ports, are untouched.

For each row except the top, supply one exterior right on each horizontal
end edge. Now send the ant twice from west to east.

1. Enter through the west edge on A. At each face the north port gives
   its second right. The east port gives A. This includes the final exit.
2. Enter on E. Now each north port gives A. The resulting bounce works
   for exactly the same reason as at the bottom. Returning from that
   bounce the ant is at the east port which gives E, and so continues
   to the right all the way out.

The second pass has prepared precisely the next row. This proves the
induction, with no wrapping at either side. In each completed row every
horizontal edge has seen RR followed by **two lefts eastwards**. Each
vertical entry edge has seen RR followed by **one left each way**. Both
histories leave the same colour. The top row needs only its bounces.

Each face receives four turns during its initial bounce, then two on
each pass if there are passes. The two side preparations and two west
entries per completed row together with bottom preparation cost
3n + 4(n−1) exterior reads. This also covers n=1.

## LLRRR from the top down

Reversing a completed RRLL history suggests LLRR. Reflecting the path
restores clockwise order after reversal. To avoid any issue with the
partly read perimeter, here is a direct construction.

Process rows from top to bottom. Enter each twice from the west. The
horizontal edges of the new row are virgin, as are its north edges.
On the first pass every horizontal crossing uses A. At each north port
use A to initiate a bounce. At the top this is an exit, so choose the
immediate exterior return through the same port on E. In any lower row
this bounce is automatic, as shown below. After returning, cross east.
On the second pass every horizontal crossing uses E and each north port
gives its first right after the bounce. Both passes exit east.

Indeed, when the following row fires a bounce into this row, W and E
have already had their two lefts. W can also have one additional right
from the preceding bounce. N has had two lefts and one right. So W,N,E
all give rights and S gives E. This proves the induction and leaves the
next lower row's horizontal and north edges untouched until its turn.
Each row receives four turns per face plus four more if another row
follows. Outside reads consist of n immediate returns and 2n west entries.
No site needs more than four reads.

## Which proof strategies does this exclude?

Suppose a potential argument is valid on arbitrary such squares. Suppose
it gives a cost of at least one per discovery after telescoping, with
initial minus final potential at most O(perimeter + 1), and it allows
a bounded error per exterior read or reset. Summing gives a linear
upper bound in n, contradicting the theorem. This includes nonlinear
potentials satisfying these hypotheses. It also excludes a proof by
summing identically valid local inequalities over the bulk of each
such history, if their only uncancelled errors are uniformly bounded
per boundary event or per site of a fixed-width boundary strip. Each
site in that strip has at most four reads. Removing the strip leaves
quadratically many discoveries.

In contrast, an argument that controls **how the next input is reached**
need not extend to the drive. Both passes go east. Even the displacement
from one east exit to the next west entry on the same row is n+1 face
steps. A single unreset ant connecting these particular poses outside
the square would have to take at least that many moves each time.
This is a quadratic total travel requirement over rows. For the radial
problem an intervening trip might go deep inside the separating layer,
where moves are free in B. A distance charge on its own therefore does
not settle the problem. Neither does the construction show that the
required input sequence is reachable, even from an arbitrary finite
patch with no resets. The unresolved case is the single blank walk.

## Verification

[The example](../../../examples/2026-12-rrrll-shifts-drive.rs) specifies
the scheduled ports and expected pre-read colours. It executes all moves
with the sparse reference ant in physical coordinates and checks both
the port and the landing, permitting a reposition only after checking
the current face is exterior. It checks occupation face by face and
the two totals for all sizes 1 through 32. The proofs above, independently
of these finite regression tests, cover all positive integer sizes.

```sh
cargo test --release --locked --example 2026-12-rrrll-shifts-drive
```
