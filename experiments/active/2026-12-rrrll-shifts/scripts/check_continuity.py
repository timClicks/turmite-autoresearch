"""Exact finite lemmas for CONTINUITY.md. No trajectory sampling."""
from itertools import product

# Ports 0,1,2,3 clockwise. Bits of g and the potential are doubled.
# '+' is an arrival mark, '-' a departure mark, '.' a vacant port.
incidence = {"+": [1, 3, 1, -1], "-": [-1, 1, 3, 1], ".": [0] * 4}


def potential(mask):
    if mask.count("+") == mask.count("-") == 1:
        return 2 * ((mask.index("-") - mask.index("+")) % 4 - 2)
    return 0


def cost(mask, tilted):
    if tilted:
        return sum(incidence[c][i] for i, c in enumerate(mask))
    return 4 - mask.count(".")


def lemmas():
    cases = 0
    for state in product(".+-", repeat=4):
        if state.count(".") % 2:
            continue
        for tilted in (False, True):
            assert cost(state, tilted) >= potential(state)
        for a, b in product(range(4), repeat=2):
            k = (b - a) % 4
            if not k or any(state[(a + j) % 4] != "." for j in range(1, k)):
                continue
            end = list(state)
            end[a] = "+" if state[a] == "." else "."
            end[b] = "-" if state[b] == "." else "."
            same = (state[a] == "+") + (state[b] == "-")
            assert 2 * (k - 2 - same) <= potential(end) - potential(state)
            cases += 1
    assert cases == 236


def tight(tilted):
    # Each port can have at most one crossing pair. Generate all
    # sequences of at most four ordered, reduced entry/exit pairs.
    found = set()

    def visit(word, marks, sealed, score, wrong):
        if score == cost(marks, tilted):
            if tilted:
                if wrong:
                    found.add(word)
            elif any(c != "." for c in marks):
                found.add(word)
        if len(word) == 4:
            return
        for a in range(4):
            for k in range(1, 4):
                b = (a + k) % 4
                if a in sealed or b in sealed:
                    continue
                if any(marks[p] != "." or p in sealed
                       for p in ((a + j) % 4 for j in range(1, k))):
                    continue
                incoming, outgoing = marks[a] == "+", marks[b] == "-"
                if not tilted and (incoming or outgoing):
                    continue
                if (incoming and a >= 2) or (outgoing and b < 2):
                    continue
                end = marks.copy()
                closed = sealed.copy()
                for port, sign in ((a, "+"), (b, "-")):
                    if end[port] == ".":
                        end[port] = sign
                    else:
                        end[port] = "."
                        closed.add(port)
                add = incoming + outgoing
                visit(word + (10 * a + b,), end, closed,
                      score + 2 * (k - 2 - add), wrong + add)

    visit((), ["."] * 4, set(), 0, 0)
    return sorted(found)


def frontier():
    # Missing 0 or 3. Any valid stay uses one of 12, 13, 23.
    # Five or more stays already pay at least 4 from k=1 or
    # the repeated crossings at the two one-way end ports.
    for a, b, c in product(range(5), repeat=3):
        if not 1 <= a + b + c <= 4:
            continue
        x, y = a + b, b + c
        bound = 2 * (a + c + x // 2 + y // 2)
        # Missing port 0, end ports 1 and 3, middle port 2.
        # Missing port 3, end ports 0 and 2, middle port 1.
        for first, last, mid in [(3, 1, 1), (1, 3, 1)]:
            assert bound + first * (x % 2) + last * (y % 2) + mid * ((a + c) % 2) >= 4
    for m in range(1, 5):
        assert 2 * (m + 2 * (m // 2)) + 6 * (m % 2) >= 8


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions must be enabled")
    lemmas()
    assert tight(False) == [(3,), (10,), (21,), (32,)]
    assert tight(True) == [(3, 3), (10, 13), (32, 2)]
    frontier()
    print('All local lemmas passed')
