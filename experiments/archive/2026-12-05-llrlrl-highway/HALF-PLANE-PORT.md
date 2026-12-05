# A 29-cell outgoing port for LLRLRL

Private working note for technical review. This is a six-colour analogue of [Hao Ke's four-black-cell construction](https://www.kehao.me/papers/langtons-ant-four-cell-port/), not a sharp threshold result.

**Claim.** Take any finite-support initial state of the LLRLRL ant and any finite prefix of its trajectory. There is a way to colour 29 initially blank cells, outside any prescribed finite exclusion region, so that all reads, turns and moves in the prefix are unchanged, but the trajectory eventually follows the particular period-220 highway observed from the blank start. The choice of where to put the patch depends on the initial state and prefix.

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

**Check.** Run `uv run --no-project experiments/archive/2026-12-05-llrlrl-highway/scripts/verify_port.py` from the repository root (no third-party dependencies). It checks the one-period certificate and the placement for a concrete three-cell start, preserving 11,561 reads and the arrival pose, then matching 100 cycles. That example tests the implementation; the first-exit argument gives the general result. The witness is an upper bound, not evidence that 28 cells cannot suffice. This note makes no priority claim and does not replace the blank-start note.
