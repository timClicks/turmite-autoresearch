# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Verify a transient LLRLRL half-plane port and an extremal exit."""
from verify_port import BLANK_WORD, P, observe, rotate, step

PORT = """222.....
4.2.....
..332...
....4122
..334.52
..4...4."""
SEED = {(i - 3, j - 5): int(c) for j, row in enumerate(PORT.splitlines())
        for i, c in enumerate(row) if c != "."}
ONSET = 215


def verify_seed():
    assert len(SEED) == 19 and all(y <= 0 for _, y in SEED)
    g = SEED.copy()
    s = (0, 0, 0)
    trace = []
    for t in range(ONSET + P + 1):
        assert s[1] <= 0
        trace.append(observe(g, s))
        if t == ONSET:
            initial = {p: c for p, c in g.items() if c}
        if t < ONSET + P:
            s = step(g, s)
    assert trace[ONSET] == (0, -3, 1, 3)
    assert trace[ONSET + P] == (2, -5, 1, 3)
    assert (trace[ONSET - 1][3], trace[ONSET + P - 1][3]) == (1, 0)
    word = "".join(str(c) for *_, c in trace[ONSET:ONSET + P])
    assert len(word) == len(BLANK_WORD) == P
    phase = (BLANK_WORD * 2).find(word, 0, 2 * P - 1)
    assert 0 <= phase < P
    footprint = {(x, y) for x, y, _, _ in trace[ONSET:ONSET + P]}
    # Compare nonzero support of the two aligned states on F + k(2,-2).
    aligned = {(x - 2, y + 2): c for (x, y), c in g.items() if c}
    sweep = {(x, y) for x, y in initial.keys() | aligned.keys()
             if any(x >= a and (x - a) % 2 == 0 and x - a == b - y
                    for a, b in footprint)}
    assert len(sweep) == 33
    assert all(initial.get(p, 0) == aligned.get(p, 0) for p in sweep)
    print(f"19 cells: exact onset {ONSET}, phase {phase}, {len(sweep)} nonzero comparisons.")
    return trace[:ONSET], word


def verify_placement(transient, word):
    initial = {(-2, 0): 3, (1, 0): 5, (0, 2): 1}
    original, patched = initial.copy(), initial.copy()
    for (x, y), c in SEED.items():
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
    assert s == (20, -2, 2)
    for t in range(100 * P):
        if t == P:
            assert s == (22, 0, 2)
        assert s[0] >= 17 and observe(patched, s)[3] == int(word[t % P])
        s = step(patched, s)
    assert s == (220, 198, 2)
    print("Placement preserves 11561 updates, then 215 transient updates and 100 exact cycles.")


def verify_exit():
    g = {(-1, 0): 4, (-1, -2): 2, (-3, -2): 2, (0, -5): 4, (-1, -7): 1}
    s = (0, 0, 0)
    for _ in range(7922):
        assert s[1] <= 0
        s = step(g, s)
    assert s == (3, 1, 2)
    print("The five-cell witness exits at (3, 1) facing south after 7922 updates.")


if __name__ == "__main__":
    verify_placement(*verify_seed())
    verify_exit()
