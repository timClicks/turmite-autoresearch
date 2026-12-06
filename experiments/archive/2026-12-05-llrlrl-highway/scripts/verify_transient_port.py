# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Verify five transient LLRLRL half-plane ports and an extremal exit."""
from verify_port import BLANK_WORD, observe, rotate, step

if not __debug__:
    raise SystemExit("Run this verifier with Python assertions enabled.")

PORT_19 = """222.....
4.2.....
..332...
....4122
..334.52
..4...4."""
PORT_13 = """2........
...4.....
....5....
......322
...454.52
...2...4."""


PORT_6 = {(0, 0): 2, (1, -1): 2, (1, -2): 3, (-1, -4): 4, (-3, -7): 3, (-2, -1): 1}
EXIT_SEED = {(-1, 0): 4, (-1, -2): 2, (-3, -2): 2, (0, -5): 4, (-1, -7): 1}
PORT_420 = EXIT_SEED | {(23, -18): 5, (20, -12): 5, (14, -10): 5}
PORT_492 = EXIT_SEED | {(17, -24): 3, (28, -15): 2, (13, -9): 2}


def make_seed(port, left):
    return {(i + left, j - 5): int(c) for j, row in enumerate(port.splitlines())
            for i, c in enumerate(row) if c != "."}


def verify_seed(seed, size, onset, start, phase, previous, comparisons, *, period=220, footprint_size=None):
    assert len(seed) == size and all(y <= 0 for _, y in seed)
    g = seed.copy()
    s = (0, 0, 0)
    trace = []
    for t in range(onset + period + 1):
        assert s[1] <= 0
        trace.append(observe(g, s))
        if t == onset:
            initial = {p: c for p, c in g.items() if c}
        if t < onset + period:
            s = step(g, s)
    assert trace[onset] == start
    x, y, h, c = start
    assert trace[onset + period] == (x + 2, y - 2, h, c)
    assert (trace[onset - 1][3], trace[onset + period - 1][3]) == previous
    word = "".join(str(c) for *_, c in trace[onset:onset + period])
    assert len(word) == period
    assert all(word != word[k:] + word[:k] for k in range(1, period))
    if phase is not None:
        assert len(BLANK_WORD) == period and 0 <= phase < period
        assert word == BLANK_WORD[phase:] + BLANK_WORD[:phase]
    footprint = {(x, y) for x, y, _, _ in trace[onset:onset + period]}
    # Compare nonzero support of the two aligned states on F + k(2,-2).
    aligned = {(x - 2, y + 2): c for (x, y), c in g.items() if c}
    sweep = {(x, y) for x, y in initial.keys() | aligned.keys()
             if any(x >= a and (x - a) % 2 == 0 and x - a == b - y
                    for a, b in footprint)}
    assert len(sweep) == comparisons
    assert all(initial.get(p, 0) == aligned.get(p, 0) for p in sweep)
    if footprint_size is not None:
        assert len(footprint) == footprint_size
    description = f"phase {phase}" if phase is not None else f"least period {period}, footprint {len(footprint)}"
    print(f"{size} cells: exact onset {onset}, {description}, {len(sweep)} nonzero comparisons.")
    return trace[:onset], word


def verify_placement(seed, transient, word, onset_pose):
    initial = {(-2, 0): 3, (1, 0): 5, (0, 2): 1}
    original, patched = initial.copy(), initial.copy()
    for (x, y), c in seed.items():
        a, b = rotate(x, y, 1)
        point = (17 + a, -2 + b)
        assert point[0] >= 17 and point not in patched
        patched[point] = c
    s = (0, 0, 0)
    for _ in range(11561):
        assert max(abs(s[0]), abs(s[1])) <= 16
        assert observe(original, s) == observe(patched, s)
        assert step(original, s) == (nxt := step(patched, s))
        s = nxt
    assert s == (17, -2, 1)
    for x, y, h, c in transient:
        a, b = rotate(x, y, 1)
        assert observe(patched, s) == (17 + a, -2 + b, (h + 1) % 4, c)
        assert s[0] >= 17
        s = step(patched, s)
    assert s == onset_pose
    x0, y0, h0 = onset_pose
    period = len(word)
    for t in range(100 * period):
        if t == period:
            assert s == (x0 + 2, y0 + 2, h0)
        assert s[0] >= 17 and observe(patched, s)[3] == int(word[t % period])
        s = step(patched, s)
    assert s == (x0 + 200, y0 + 200, h0)
    print(f"Placement preserves 11561 updates, then {len(transient)} transient updates and 100 exact cycles.")


def verify_exit():
    g = EXIT_SEED.copy()
    s = (0, 0, 0)
    for _ in range(7922):
        assert s[1] <= 0
        s = step(g, s)
    assert s == (3, 1, 2)
    print("The five-cell witness exits at (3, 1) facing south after 7922 updates.")


if __name__ == "__main__":
    seed = make_seed(PORT_19, -3)
    transient, word = verify_seed(seed, 19, 215, (0, -3, 1, 3), 110, (1, 0), 33)
    verify_placement(seed, transient, word, (20, -2, 2))
    seed = make_seed(PORT_13, -4)
    transient, word = verify_seed(seed, 13, 497, (-1, -8, 1, 5), 100, (1, 2), 39)
    verify_placement(seed, transient, word, (25, -3, 2))
    transient, word = verify_seed(PORT_6, 6, 735, (0, -7, 1, 2), 0, (1, 0), 28, footprint_size=63)
    verify_placement(PORT_6, transient, word, (24, -2, 2))
    verify_exit()
    transient, word = verify_seed(PORT_420, 8, 11352, (30, -26, 0, 2), None,
                                  (3, 4), 63, period=420, footprint_size=117)
    verify_placement(PORT_420, transient, word, (43, 28, 1))
    transient, word = verify_seed(PORT_492, 8, 13988, (28, -22, 0, 2), None,
                                  (3, 4), 95, period=492, footprint_size=156)
    verify_placement(PORT_492, transient, word, (39, 26, 1))
