---
title: "A period-220 highway from a blank grid"
subtitle: "The six-colour ant LLRLRL · Working note for a technical reader"
---

A six-colour Langton ant with rule `LLRLRL`, started on the all-zero grid, begins a permanent period-220 read-colour sequence after **1,076,356,750 updates**. Its position shifts two cells northwest per period. The highway has the same period, drift up to rotation, and colour counts as the online prepared example accompanying Gajardo, Lutfalla and Rao's *Ants on the highway*, but it follows a different route.

### Finding the highway

Start at the origin facing north. At each update the ant reads the current cell, turns as specified by that colour's letter, increments the colour modulo six, and takes one step. We number a state by the updates already completed and take positive y to be south. At state 1,076,356,750 the ant is at (−709, −599), facing north. After 220 more updates it is at (−711, −601), again facing north. No step in the computation hits the boundary. The earlier [board-size audit](https://timclicks.github.io/turmite-autoresearch/experiments/2026-10-late-highway-board-check/) already detected the corresponding motion in the reflected rule `RRLRLR`; the present check establishes persistence.

### Why it keeps going

Let F be the 63 cells read in that block, d the displacement, and U the union of F and all its forward translates F + kd for integers k ≥ 0. At every p in U, the colour before the block at p equals the colour after the block at p + d. The verifier checks 54,198 in-board cells; farther along each ray both cells are untouched and hence zero. Because U + d is contained in U, the same 220 updates can be repeated on the translated path by induction. The read word has no smaller period. The comparison beginning one step earlier fails, which locates the start of this permanent lag-220 colour sequence. This is not the onset reported by the positional detector.

### Independent replay

[Liam Welsh’s Turmite Highway Atlas](https://github.com/lcww1/turmite-highway-atlas/blob/147e1e777d38cc9388c87bdc48cb22e107da1326/data/period-220/README.md#direct-comparison-at-the-papers-horizon) reproduced the 220 reads and the exact blank-start onset using a separate implementation. The Atlas reports permanent lag-220 agreement first at **1,076,356,698** for translated position, **1,076,356,699** for translated position and incoming heading, and **1,076,356,750** when the read colour is included. At the last colour mismatch, the two colours both turn left, so the path already agrees. Its [direct C++ replay](https://github.com/lcww1/turmite-highway-atlas/blob/147e1e777d38cc9388c87bdc48cb22e107da1326/data/period-220/direct-10b.txt) ran to ten billion updates without using the certificate to skip ahead. That finite replay corroborates the onset and trace; the footprint argument establishes continuation beyond the replay.

### Relation to prior work

[Gajardo, Lutfalla and Rao's 2024 preprint](https://arxiv.org/html/2409.10124#S3) and the authors’ [Universidad de Concepción preprint](https://www.ci2ma.udec.cl/pdf/pre-publicaciones2/2024/pp24-22.pdf#page=10) report not observing a highway for this rule from a zero grid after 10 billion steps. The Atlas reports the same observation in the [journal version](https://doi.org/10.1007/s11047-025-10018-9) (§3, p. 503); we have not checked that edition directly. The discrepancy concerns the observation from a blank grid, not Theorem 3, which constructs highways from prepared grids. Its cause is unknown. We compared the blank-start word to the authors' [online n = 0 example](https://lutfalla.fr/ant/highway.html?antword=LLRLRL): even after checking all 220 cyclic alignments, at least 95 colour reads and 46 turns differ. This distinguishes the trajectories despite identical aggregate counts; it does not rule out a match to another previously known example.

**Reproduction.** The archived C verifier and Python comparator reproduce the result without the Turmite project's detector or third-party dependencies. For a quick check of persistence alone, the [25-cell prepared witness](https://github.com/timClicks/turmite-autoresearch/blob/d2b8b3431bd63ca5d63c90cefe8853ddc43b2f9b/experiments/archive/2026-12-05-llrlrl-highway/QUICK-REPLAY.md) has the same cyclic word; it does not establish that the blank start reaches it. See the [experiment README](https://github.com/timClicks/turmite-autoresearch/blob/d2b8b3431bd63ca5d63c90cefe8853ddc43b2f9b/experiments/archive/2026-12-05-llrlrl-highway/README.md) for commands, exact source provenance and the suggested checks for an independent reader. The draft and checks were prepared with AI assistance; the computational replication is not peer review.
