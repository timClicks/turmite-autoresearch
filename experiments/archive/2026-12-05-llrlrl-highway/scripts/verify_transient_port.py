# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Verify two transient LLRLRL half-plane ports and an extremal exit."""
from verify_port import BLANK_WORD, P, observe, rotate, step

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


def make_seed(port, left):
    return {(i + left, j - 5): int(c) for j, row in enumerate(port.splitlines())
            for i, c in enumerate(row) if c != "."}


def verify_seed(seed, size, onset, start, phase, previous, comparisons):
    assert len(seed) == size and all(y <= 0 for _, y in seed)
    g = seed.copy()
    s = (0, 0, 0)
    trace = []
    for t in range(onset + P + 1):
        assert s[1] <= 0
        trace.append(observe(g, s))
        if t == onset:
            initial = {p: c for p, c in g.items() if c}
        if t < onset + P:
            s = step(g, s)
    assert trace[onset] == start
    x, y, h, c = start
    assert trace[onset + P] == (x + 2, y - 2, h, c)
    assert (trace[onset - 1][3], trace[onset + P - 1][3]) == previous
    word = "".join(str(c) for *_, c in trace[onset:onset + P])
    assert len(word) == len(BLANK_WORD) == P
    assert 0 <= phase < P
    assert word == BLANK_WORD[phase:] + BLANK_WORD[:phase]
    footprint = {(x, y) for x, y, _, _ in trace[onset:onset + P]}
    # Compare nonzero support of the two aligned states on F + k(2,-2).
    aligned = {(x - 2, y + 2): c for (x, y), c in g.items() if c}
    sweep = {(x, y) for x, y in initial.keys() | aligned.keys()
             if any(x >= a and (x - a) % 2 == 0 and x - a == b - y
                    for a, b in footprint)}
    assert len(sweep) == comparisons
    assert all(initial.get(p, 0) == aligned.get(p, 0) for p in sweep)
    print(f"{size} cells: exact onset {onset}, phase {phase}, {len(sweep)} nonzero comparisons.")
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
    for t in range(100 * P):
        if t == P:
            assert s == (x0 + 2, y0 + 2, h0)
        assert s[0] >= 17 and observe(patched, s)[3] == int(word[t % P])
        s = step(patched, s)
    assert s == (x0 + 200, y0 + 200, h0)
    print(f"Placement preserves 11561 updates, then {len(transient)} transient updates and 100 exact cycles.")


def verify_exit():
    g = {(-1, 0): 4, (-1, -2): 2, (-3, -2): 2, (0, -5): 4, (-1, -7): 1}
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
    verify_exit()
