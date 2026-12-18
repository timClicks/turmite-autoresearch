# Outgoing half-plane ports for LLRLRL

Working note for technical review. This is an analogue of [Hao Ke's four-black-cell construction](https://www.kehao.me/papers/langtons-ant-four-cell-port/), in the six-colour rule LLRLRL. Starting north at the boundary of the closed half-plane y ≤ 0, **six initially coloured cells are necessary and sufficient** to launch a permanent translating highway without ever leaving the half-plane. The same six-cell witness launches the specific blank-start period-220 highway. With at most five cells the ant exits by step 7,922; that time is attained. This does not determine the minimum for immediate entry or for starts allowed to cross the boundary.

## Immediate entry into the blank-start highway

**Claim.** Take any finite-support initial state of the LLRLRL ant and any finite prefix of its trajectory. There is a way to colour 29 initially blank cells, outside any prescribed finite exclusion region, so that all reads, turns and moves in the prefix are unchanged, but at the first exterior arrival the trajectory immediately enters the particular period-220 highway observed from the blank start. The choice of where to put the patch depends on the initial state and prefix.

**Witness.** With x right and y down, put the initial ant at (0,0), facing north. The upper-left cell below is at (−5,−6). Dots and unlisted cells are zero. Read the current colour, turn according to LLRLRL, increment modulo six, then advance.

```text
3222....
5452....
.54332..
..5..3..
..533232
..133513
....21..
```

All coloured cells and all 220 reads lie in y ≤ 0. The ant returns to north facing and shifts by d = (2,−2). Let F be the read footprint and U the union of F + kd over k ≥ 0. The verifier checks that the initial colour at p equals the post-period colour at p+d for all p in U. Only the nonzero support of the two aligned states needs checking. Since U+d is contained in U and its translated copies do not leave the half-plane, the match proves that every subsequent period follows the translated path. The colour word is phase 133 of the separately verified blank-start word.

**Placement.** Choose a square containing the initial support, all positions in the prefix (including its endpoint), and any finite exclusion region. The unmodified orbit is unbounded for nontrivial generalized ants ([Gajardo, Lutfalla and Rao, §2](https://arxiv.org/html/2409.10124#S2)), so it has a first exit. The arriving ant faces along the outward normal of the side it crossed. Rotate the witness to face that way and place its origin on the first exterior cell. The exterior half-plane begins one cell beyond the square; it was initially blank and is untouched before exit. Placing the patch there in the initial grid cannot change any earlier reads or moves. The arrival pose is unchanged, the read at arrival may change, and the repeating highway thereafter never reads inside the square.

**Check.** Run `uv run --no-project experiments/archive/2026-12-05-llrlrl-highway/scripts/verify_port.py` from the repository root (no third-party dependencies). It checks the one-period certificates and the placements for a concrete three-cell start, preserving 11,561 reads and the arrival pose, then matching 100 cycles for each port. That example tests the implementation; the first-exit argument gives the general result. The witness is an upper bound, not evidence that 28 cells cannot suffice. This note makes no priority claim and does not replace the blank-start note.

## General extension lemma

Fix a nontrivial square-grid generalized-ant rule. If a permanent translating highway is realized from a finite-support start under that rule, there is a finite patch that places any finite-support orbit of the same rule onto that highway, up to translation, quarter-turn rotation and cyclic phase, while preserving any specified finite prefix. The patch can be placed outside any specified finite set.

Rotate the target highway so the drift has a negative y component. Pick a row visited in the permanent part. Each translated period has bounded footprint and moves north, so the row has a last visit. The next step must be north: an east or west step stays on the row, and a south step requires recrossing it to reach arbitrarily negative y. At the state just after this north step, retain the colouring in the closed half-plane ahead of the ant. All future reads are in that half-plane, so erasing the other cells cannot change the future. The retained support is finite; use it as the port in the first-square-exit construction above. Its size gives a bound for the chosen target, independent of the prefix being preserved. This is an existence result conditional on an established translating highway, not a claim that all rules admit one.

## One prefix, two exact futures

The [authors' prepared n=0 trace](README.md#prepared-comparison-provenance) gives a second port at phase 115. Use the same origin and north heading, with its upper-left cell now at (−6,−6):

```text
.1122....
43352....
..54332..
...5..3..
...533232
...133513
.....21..
```

This port has 30 nonzero cells. Both patches use the same first exit from the three-cell example at step 11,561. Both are certified to stay outside the square, repeat every 220 updates, and translate by the same vector. At the exit they agree for 76 further reads; the next read differs in both colour and turn. Across all cyclic alignments their words differ in at least 95 colours and 46 turns. This distinguishes their permanent futures even though the original prefix and the highway period and drift are the same. The [checker](scripts/verify_port.py) checks the two exact certificates and 100 periods after each placement. Neither size is claimed minimal.

## Minimum with a transient: six cells

Use the usual initial pose (0,0) north. Colour these cells, in (x,y,colour) order:

```text
( 0,  0, 2)
( 1, -1, 2)
( 1, -2, 3)
(-1, -4, 4)
(-3, -7, 3)
(-2, -1, 1)
```

After 735 updates the ant is at (0,−7) facing east, reading colour 2. At step 955 it is at (2,−9), with the same heading and read colour. The exact word is phase 0 of the blank-start word. The preceding lag-220 pair is 1 versus 0. Every read through the transient and first period stays in y ≤ 0. The 63-cell footprint gives 28 potentially nonzero comparisons on the translated sweep; all agree. This proves persistence and the half-plane condition indefinitely. In the rotated placement, the existing 11,561-update prefix is unchanged; 735 updates after entry the new orbit is at (24,−2) facing south. The checker compares another 100 periods there.

This witness was the first branch to reach the 100,000-update guard in an exploratory extension of the five-cell search to six cells, with the same branch order and coordinate guard. It was then separately checked by the sparse verifier; the interrupted search at budget six is not part of the lower-bound proof. The exhaustive five-cell exclusion below makes the six-cell result sharp.

### Faster entry with more cells

An exploratory deletion search found this witness. Its upper-left cell is (−3,−5).

```text
222.....
4.2.....
..332...
....4122
..334.52
..4...4.
```

The ant stays in the half-plane throughout its transient. After 215 updates it is at (0,−3) facing east. After another 220 it is at (2,−5) facing east. The verifier checks equality on the entire translated sweep by comparing the 33 potentially nonzero pairs there. The word is phase 110 of the blank-start trace. The lag-220 comparison at step 214 fails (1 vs 0), so 215 is the first exact colour-period onset. With the same three-cell example as above, rotating and placing this witness preserves the 11,561 updates through the first square exit, then gives the same 215-update transient and 100 verified periods. The placement argument works for any finite prefix, since neither the transient nor the permanent part reads inside the square.

A local search using deletions, recolourings and nearby relocations found a **13-cell** witness with a longer transient. Its upper-left cell is (−4,−5).

```text
2........
...4.....
....5....
......322
...454.52
...2...4.
```

At step 497 the ant is at (−1,−8) facing east and reading colour 5. At step 717 it is at (1,−10) with the same heading and read colour. All transient and period reads stay in the half-plane. The 220 reads match phase 100 of the blank-start word, the 39 potentially nonzero translated-sweep comparisons all agree, and the lag comparison at step 496 fails (1 vs 2). In the placement example the same prefix is preserved, and the exact phase begins after a 497-update transient at (25,−3) facing south. The checker also replays 100 periods there. The search is not exhaustive; the 19-cell fixture remains a faster example, not a minimum for transient length.

## Eight-cell starts for other highways

In the same half-plane and boundary pose, two eight-cell starts enter permanent translating highways with different periods. They show that small patches can also choose a future other than the blank-start period-220 highway. We do not know the minimum for either of these two particular cycles.

Both witnesses use the five-cell extremal exit seed below. Add (23,−18,5), (20,−12,5), (14,−10,5) for period 420, or (17,−24,3), (28,−15,2), (13,−9,2) for period 492. These are (x,y,colour) triples. The search that found them added colours on first visits along candidate trajectories; it was not exhaustive.

| Least read-colour period | Exact onset | First periodic position | Read footprint | Nonzero sweep comparisons |
| ---: | ---: | --- | ---: | ---: |
| 420 | 11,352 | (30,−26) | 117 | 63 |
| 492 | 13,988 | (28,−22) | 156 | 95 |

At the listed positions both ants face north and read colour 2. One period later both have moved by (+2,−2) with the same heading and read colour. Every read through the first period stays in the half-plane, and the translated-sweep equality proves this for every later period. In both cases the immediately preceding period-lag comparison reads 3 versus 4, certifying the exact onset. The placement replay preserves the same 11,561-update prefix and checks 100 periods for each seed. With equal drift and different periods the two highways have different speeds, even though their patches have the same size.

The [2024 preprint](https://arxiv.org/html/2409.10124#S3) lists period 420 and discusses lengths of the form 300 + 24n, which includes 492. This is a claim about these small outgoing seeds, not a novelty claim about either exact cyclic word.

## Exhaustive lower bound

At a first read the ant sees either zero or a previously undiscovered initially coloured cell (one of colours 1–5). Branch into all these options, decrementing the remaining support budget only for a nonzero choice. Later reads have no such choice: they see exactly what was last written. A finite initial grid induces one branch, and coloured cells never read before exit have no effect. Every finite branch reaching an exit is realizable by making all unread cells zero. This covers the unbounded half-plane without choosing a spatial box of candidate starts. The C implementation stops with an error if a step or coordinate guard is reached on **any** branch; neither guard was reached.

| Initially coloured cells encountered | Effective exits | Maximum updates to first exit |
| ---: | ---: | ---: |
| 0 | 1 | 2 |
| 1 | 10 | 30 |
| 2 | 115 | 86 |
| 3 | 3,015 | 330 |
| 4 | 118,485 | 2,594 |
| 5 | 6,071,375 | 7,922 |

All 6,193,001 effective branches exit through y = 1. The upper limit of 7,922 updates for **at most** five cells is attained by `(-1,0,4), (-1,-2,2), (-3,-2,2), (0,-5,4), (-1,-7,1)`, with each triple giving x, y, colour. This excludes any permanent trajectory in the half-plane under the stated initial pose and budget, not just the targeted highway. It says nothing about unrestricted seeds that cross the boundary. See [replay commands](README.md#reproduce).
