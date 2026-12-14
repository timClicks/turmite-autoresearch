# When the board invents a highway

**Finite-board artefacts in a census of generalised Langton’s ants** · Working draft

Stopping a simulation at the board edge can hide where a periodic-looking path stops repeating. In a census of generalised Langton’s ants on a 32,768 × 32,768 square, the audit classified 26 of 54 candidate late highways as boundary artefacts (25 board fillers and one truncated ray). The other 28 matched their positional onset, period and drift on a square twice as wide. A later proof establishes persistence for one of those matches, `RRLRLR`, by studying its mirror image.

## The board-size test

The ant starts at the centre of a blank square grid facing north. At each update it reads the cell’s colour, turns according to the corresponding rule letter, advances the colour cyclically, then moves one cell. Write `X(t)` for its position after `t` completed updates and `c(t)` for the colour it reads there before the next turn.

[Gajardo, Lutfalla and Rao](https://doi.org/10.1007/s11047-025-10018-9) use periodicity of the colour trace to detect highways in simulations. The [census detector](https://github.com/timClicks/turmite-autoresearch/blob/77575064faeeeee589db5daf20b17273212a7704/src/lean.rs#L251-L284) reports the earliest state from which `X(t + p) − X(t) = d` for every comparison through escape, given period `p` and nonzero drift `d`. Enlarging the board lets the same walk continue past the old edge. Even a perfect match on both boards tests only a finite stretch of motion.

## Three traces

| Rule | What changed when the board grew? |
| --- | --- |
| `RLRRRRL` | The detected onset moved from **4,141,534** to **16,670,174** to **66,893,278** steps on boards of width 1,024, 2,048 and 4,096 respectively. The detector returned period 16 each time. The visited bounding box nearly filled each square, and the onset roughly quadrupled for each doubling. |
| `RLLLRLRRR` | The smaller board produced a period-8 escape tail with onset **5,723,529,364**. On the 65,536 board the two traces agreed up to the smaller board’s exit; the larger run continued and did not escape within **6 billion** steps. |
| `RRLRLR` | On both 32,768 and 65,536 boards, the detector found period **220**, drift **(2, −2)** and positional onset **1,076,356,698**. The larger board delayed the exit without delaying the detected onset. |

In a post hoc screen, 25 of the 54 candidates had a visited bounding box at least 99% of the board width in both dimensions. In the registered scaling test on three fillers, one of nine values fell outside the preset 1% tolerance. The truncated ray did not resemble a filler by the footprint measure. Of the 28 remaining candidates, 26 matched in the larger-board recheck and two matched in separate runs.

A separate JavaScript replay reproduces the filler’s exits and footprints. On the 2,048 board it also follows the smaller board’s reported period-16 drift of (0, 4) over the entire reported suffix. Four updates after crossing the smaller boundary, the displacement over 16 steps is (0, 2). Stopping at the edge hid the break. See the [final ledger](https://github.com/timClicks/turmite-autoresearch/blob/77575064faeeeee589db5daf20b17273212a7704/experiments/archive/2026-10-late-highway-board-check/results/classify.txt) and [experiment record](https://github.com/timClicks/turmite-autoresearch/blob/77575064faeeeee589db5daf20b17273212a7704/experiments/archive/2026-10-late-highway-board-check/README.md).

## One highway, two onsets

The [blank-start certificate](https://github.com/timClicks/turmite-autoresearch/blob/93f5016159bdcc6014abd2e6ed88ccb552df3e37/research-outputs/working-papers/llrlrl-blank-start/paper.md) uses `LLRLRL`. Both accounts take east and south as positive x and y. Reflecting across the north–south axis sends `(x, y)` to `(−x, y)` and swaps every L and R. The blank grid and initial north heading are unchanged. At every update the reflected ant reads the same colour at the mirrored cell, so the certificate’s northwest drift **(−2, −2)** becomes the census rule’s northeast drift **(2, −2)**. Reflection preserves time.

The first state from which `c(t + 220) = c(t)` holds forever is **1,076,356,750**, exactly **52 updates after** the positional onset. Different colours can prescribe the same turn. In the [last failed comparison](https://github.com/timClicks/turmite-autoresearch/blob/93f5016159bdcc6014abd2e6ed88ccb552df3e37/experiments/archive/2026-12-05-llrlrl-highway/results/blank-start.txt), `c(1,076,356,749) = 1` and `c(1,076,356,969) = 0`. Both colours turn left under `LLRLRL` and right under `RRLRLR`. The positions already agree up to translation while the reads still differ.

## Why the motion persists

Starting at the colour onset, the [C verifier](https://github.com/timClicks/turmite-autoresearch/blob/93f5016159bdcc6014abd2e6ed88ccb552df3e37/experiments/archive/2026-12-05-llrlrl-highway/scripts/verify_blank.c) checks that 220 updates restore the heading and move the ant by `d`. The block reads 63 distinct cells. Call their set `F` and let `U` be the union of `F + kd` over all integers `k ≥ 0`. For every cell `q` in `U`, its colour before the block equals the colour at `q + d` afterwards. The verifier checks 54,198 cells inside its grid. Beyond the grid both cells are untouched and blank.

The next block therefore starts with the same heading and the same colours along the translated path. It repeats every read, turn and write. Since `U + d` lies inside `U`, the comparison covers every subsequent block by induction. This proves persistence for the blank start and its reflection. The verifier also rules out every proper divisor of 220 as a period of the repeated colour word, so **220 is its least period**.

## What to report

Report the footprint and check whether positional onset, period and drift survive a change in board size. Give the colour onset separately when known. The ledger’s `confirmed` label records a two-board match. The certificate leaves the counts unchanged and gives no persistence verdict for the other 27 matches. The 26-of-54 fraction applies only to this detector and cohort.

**Review status.** This draft, the certificate and their checks were prepared with AI assistance. They have not received independent human review.

[Reproduction and source data](README.md) · [Langton’s original model](https://doi.org/10.1016/0167-2789(86)90237-X)
