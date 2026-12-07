# Reproduce the board-size note

[Read the working draft](paper.md). The census result comes from the archived audit; a small independent replay tests one labelled tail. It does not depend on the cube-root manuscript, its build system, or its figures.

## Independent small check

```sh
node research-outputs/working-papers/board-size-highways/verify-filler.mjs
```

This stdlib-only replay checks the exact exit step and visited bounding box at widths 1,024, 2,048 and 4,096. On the 2,048 board it also checks every period-16 displacement from step 4,141,550 through the first mismatch at step 4,145,552. The 1,024 boundary is crossed at step 4,145,548. The replay uses the archived onset, period and drift as inputs; it does not discover them or rerun the Rust detector. Expected exit steps: 4,145,548; 16,678,284; 66,909,580.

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
