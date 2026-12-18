# See the highway in 220 steps

Run `uv run --no-project experiments/archive/2026-12-05-llrlrl-highway/scripts/check_seed.py` from the repository root, using the saved read word. There is no need to build or wait for the blank-start replay to check this witness. The source uses only Python's standard library.

With x to the right and y down, start the LLRLRL ant at (0,0), facing north. The top-left cell below is (−5,0). Dots and the rest of the infinite grid are zero.

```text
....22.
....3.4
..2232.
..223..
22231..
254....
135....
13.....
.4.....
```

Exactly 25 cells are nonzero. The ant moves by (−2,−2) every 220 steps, with the same cyclic read word as the blank run, starting 30 updates into that cycle. The checker verifies shifted colour equality on the entire future footprint and also checks 100 periods. It recomputes the forced initial colours from the earliest read of each cell for all 220 phases. Twenty-five is minimal **for that exact read word, with no transient, among those phases**. This does not establish a minimum for other highways or for seeds allowed to have a transient.

This fixture shows the pattern and its persistence. To show when and how it appears from blank, retain and run the C verifier.
