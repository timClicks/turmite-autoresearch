# When the board invents a highway

[Fieldnotes 04 · PDF](main.pdf) · [Typst source](main.typ) · [Original Markdown](paper.md)

Compile from the repository root with `typst compile --root . research-outputs/working-papers/board-size-highways/main.typ`. The cover counts status labels in the per-rule section of the archived ledger. The displacement graphic shows the last comparison on the smaller board and the next four comparisons from the replay below.

[Read the working draft](paper.md). The archived audit supplies the census counts. A JavaScript replay checks the filler and a later C certificate proves persistence for one matched blank start. Both implementations run independently of the Rust detector. The draft and checks were AI-assisted and await independent human review.

## Independent small check

```sh
node research-outputs/working-papers/board-size-highways/verify-filler.mjs
```

This stdlib-only replay checks the exact exit step and visited bounding box at widths 1,024, 2,048 and 4,096. On the 2,048 board it also checks every period-16 displacement from step 4,141,550 through the first mismatch at step 4,145,552. The 1,024 boundary is crossed at step 4,145,548. The replay uses the archived onset, period and drift as inputs; it does not discover them or rerun the Rust detector. Expected exit steps: 4,145,548; 16,678,284; 66,909,580.

## Check the two onsets

For `RRLRLR`, compare the [32,768 census row](https://github.com/timClicks/turmite-autoresearch/blob/77575064faeeeee589db5daf20b17273212a7704/experiments/archive/2026-10-highways-unresolved-rules-1e10-1e11/results/h1e10/chunk_46.csv#L11) and [65,536 control row](https://github.com/timClicks/turmite-autoresearch/blob/77575064faeeeee589db5daf20b17273212a7704/experiments/archive/2026-10-late-highway-board-check/results/control_65536.csv#L2). Both give `period,dx,dy,onset = 220,2,-2,1076356698` for positions through escape.

The [certificate archive](https://github.com/timClicks/turmite-autoresearch/blob/93f5016159bdcc6014abd2e6ed88ccb552df3e37/experiments/archive/2026-12-05-llrlrl-highway/README.md) postdates the audit. From the root of a separate checkout at `93f5016159bdcc6014abd2e6ed88ccb552df3e37`, run the blank-start check with a C11 compiler.

```sh
exp=experiments/archive/2026-12-05-llrlrl-highway
mkdir -p target/llrlrl
cc -O3 -std=c11 -Wall -Wextra -Werror "$exp/scripts/verify_blank.c" -o target/llrlrl/verify_blank
target/llrlrl/verify_blank > target/llrlrl/blank-start.txt
diff -u "$exp/results/blank-start.txt" target/llrlrl/blank-start.txt
```

Expect an empty diff. The verifier checks a supplied onset on the north-facing, all-zero `LLRLRL` start. Its 220 updates take the ant from (−709, −599) to (−711, −601), facing north at both ends. Reflecting x gives the census drift. The last unequal lag-220 reads (1 and 0) locate the exact colour onset at 1,076,356,750 completed updates, **1,076,356,750 − 1,076,356,698 = 52** updates later. The forward-footprint check establishes persistence. This replay neither estimates the positional onset nor reclassifies the other candidates.

## Compare with the later Rust checkout

Use an isolated checkout at evidence revision `77575064faeeeee589db5daf20b17273212a7704`. From that checkout’s root, build in release mode and run one rule at three widths. This compares a later build with archived output; it does not rebuild the original binary.

```sh
cargo build --release --locked --bin sweep_lean
bin="${CARGO_TARGET_DIR:-target}/release/sweep_lean"
for width in 1024 2048 4096; do
  printf '%s\n' RLRRRRL |
    TURMITE_GRID=dense RAYON_NUM_THREADS=1 "$bin" - - 100000000 "$width"
done
```

Compare `period,dx,dy,onset` and the footprint with the `RLRRRRL` rows in [the committed 1024](https://github.com/timClicks/turmite-autoresearch/blob/77575064faeeeee589db5daf20b17273212a7704/experiments/archive/2026-10-late-highway-board-check/results/board_1024.csv), [2048](https://github.com/timClicks/turmite-autoresearch/blob/77575064faeeeee589db5daf20b17273212a7704/experiments/archive/2026-10-late-highway-board-check/results/board_2048.csv) and [4096](https://github.com/timClicks/turmite-autoresearch/blob/77575064faeeeee589db5daf20b17273212a7704/experiments/archive/2026-10-late-highway-board-check/results/board_4096.csv) CSVs. This small check is capped at 100 million steps per board; all three recorded exits are before that cap. Deterministic blank starts, no seeds.

## Recount from the archived files without simulating

```sh
uv run --frozen experiments/archive/2026-10-late-highway-board-check/scripts/classify.py
```

The expected split is **54 candidates: 25 fillers, 1 ray, 28 matched**, across the two survivor-census cohorts. This regenerates the classification ledger from the archived census and recheck CSVs. The script treats two separately confirmed rules and the truncated ray as named cases; it does not infer their status from the rerun files. See [the experiment record](https://github.com/timClicks/turmite-autoresearch/blob/77575064faeeeee589db5daf20b17273212a7704/experiments/archive/2026-10-late-highway-board-check/README.md), the [two larger-board control rows](https://github.com/timClicks/turmite-autoresearch/blob/77575064faeeeee589db5daf20b17273212a7704/experiments/archive/2026-10-late-highway-board-check/results/control_65536.csv), and the [smaller-board ray row](https://github.com/timClicks/turmite-autoresearch/blob/77575064faeeeee589db5daf20b17273212a7704/experiments/archive/2026-10-late-highway-board-check/results/rlllrlrrr_32768.csv) for those decisions.

## Historical recheck batch

The [run log](https://github.com/timClicks/turmite-autoresearch/blob/77575064faeeeee589db5daf20b17273212a7704/experiments/archive/2026-10-late-highway-board-check/results/recheck/recheck.log) for the 26 dedicated 65,536-board rechecks records source checkout `bbb904812d20ad9c2762306dd636142664cb5430` and binary SHA-256 `f7937a2a5a460a6b760cf36c417d79ce7d3d5ee39cacd86efb2e1fff33c109c6`. These identify that batch only, not the small-board runs or the two separately confirmed controls.

## Before submitting

- Reproduce the small fixture from a clean checkout and record the revision, toolchain, command and observed rows; have a second reader check the labels against the traces and receipts.
- Check the closest literature on finite-grid detection before making any priority or novelty claim. Add an author-reviewed account of agent-assisted code, analysis and drafting. Do not report a human replay until it has happened.
