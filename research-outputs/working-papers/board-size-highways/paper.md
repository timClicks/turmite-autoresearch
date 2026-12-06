# When the board invents a highway

**Finite-board artefacts in a census of generalised Langton’s ants** · Working draft

Stopping a simulation at the board edge can hide where a periodic-looking path stops repeating. In a census of generalised Langton’s ants on a 32,768 × 32,768 square, 26 of 54 candidate late highways were classified as boundary artefacts: 25 board fillers and one truncated ray. The other 28 matched their detected onset, period and drift on a square twice as wide. This is a result about one census and one detector.

## The board-size test

The ant starts at the centre of a blank square grid facing north. At each step it turns according to the letter for the cell’s current colour, advances that colour cyclically, then moves one cell. A translating highway repeats a block of motion with nonzero displacement. [Gajardo, Lutfalla and Rao](https://doi.org/10.1007/s11047-025-10018-9) use periodicity of the colour trace to detect highways in simulations. The detector audited here instead checks a finite suffix of positions ending at an escape.

The audit rechecked candidate tails by changing the board width without changing the starting state relative to the centre. A repeating exit tail that moves substantially later or disappears when the board grows is evidence against that particular highway label. A match on two boards is stronger finite-run evidence, but it is not a proof that the motion persists forever.

## Three traces

| Rule | What changed when the board grew? |
| --- | --- |
| `RLRRRRL` | The detected onset moved from **4,141,534** to **16,670,174** to **66,893,278** steps on boards of width 1,024, 2,048 and 4,096 respectively. The detector returned period 16 each time. The visited bounding box nearly filled each square, and the onset roughly quadrupled for each doubling. |
| `RLLLRLRRR` | The smaller board produced a period-8 escape tail with onset **5,723,529,364**. On the 65,536 board the two traces agreed up to the smaller board’s exit; the larger run continued and did not escape within **6 billion** steps. |
| `RRLRLR` | On both 32,768 and 65,536 boards, the detector found period **220**, drift **(2, −2)** in the simulator’s y-down coordinates, and onset **1,076,356,698**. The larger board delayed the exit without delaying the detected onset. |

The audit applied a post hoc screen to the 54 candidates: 25 had a visited bounding box at least 99% of the board width in both dimensions. In the registered scaling test on three fillers, one of nine values fell outside the preset 1% tolerance. The truncated ray did not resemble a filler by the footprint measure. Of the 28 remaining candidates, 26 matched in the larger-board recheck and two matched in separate runs. 

The independent replay reproduces the filler’s exits and footprints. On the 2,048 board it also follows the smaller board’s reported period-16 drift of (0, 4) over the entire reported suffix. Four updates after crossing the smaller boundary, the displacement over 16 steps is (0, 2). The edge hid the break; it did not cause it. See the [final ledger](https://github.com/timClicks/turmite-autoresearch/blob/77575064faeeeee589db5daf20b17273212a7704/experiments/archive/2026-10-late-highway-board-check/results/classify.txt) and [experiment record](https://github.com/timClicks/turmite-autoresearch/blob/77575064faeeeee589db5daf20b17273212a7704/experiments/archive/2026-10-late-highway-board-check/README.md).

**Practical consequence:** before counting a periodic exit tail as a late highway, report its footprint and check whether onset, period and drift survive a change in board size. Treat any match as a finite observation unless a separate persistence argument is available. The 26-of-54 figure is not an estimated false-positive rate for other detectors or cohorts.

[Reproduction and source data](README.md) · [Langton’s original model](https://doi.org/10.1016/0167-2789(86)90237-X)
