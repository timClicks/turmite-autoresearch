"""Finite counterfactuals for the tilted-cut proof. See README for scope."""
import hashlib
import json
from pathlib import Path

from controls import Ant, OLD, PORT, ROOT, ideal

HERE = Path(__file__).resolve().parents[1]


class Column:
    """Finite-state vertical-cut example from FORWARD-SPEED-REVIEW."""
    def __init__(self, cells, pos, h):
        self.cells, self.pos, self.h = dict(cells), pos, h

    def step(self):
        x, y = self.pos
        c = self.cells.get(self.pos, 0)
        match self.h:
            case "east":
                x, self.h = x+1, "bottom"
            case "bottom":
                self.cells[self.pos] = 1
                x, self.h = x-1, "up"
            case "up":
                y += 1
                if c == 2:
                    self.h = "across"
            case "across":
                x, self.h = x+1, "top"
            case "top":
                self.cells[self.pos] = 2
                y, self.h = y-1, "down"
            case "down":
                if c == 1:
                    x, self.h = x+1, "bottom"
                else:
                    y -= 1
        self.pos = x, y
        return (*self.pos, c, self.h)


def oracle(n):
    # Closed-form path, read, write, independent of the machine states.
    yield (0, 0), 0, 0
    for i in range(1, n+1):
        yield (i, 0), 0, 1
        for y in range(i+2):
            c = 2 if y == i else int(i > 1 and y == 0)
            yield (i-1, y), c, c
        yield (i, i+1), 0, 2
        for y in reversed(range(i+1)):
            yield (i, y), int(y == 0), int(y == 0)


def distance(p, q):
    return abs(p[0]-q[0]) + abs(p[1]-q[1])


def step(machine):
    p, state = machine.pos, machine.h
    c = machine.step()[2]
    return p, state, c, machine.cells.get(p, 0)


def replay(factory, trace, a, b, radius):
    # All fixtures start with the entire half-plane blank. Exterior
    # symbols are immaterial until the first differing move or exit.
    p, state = trace[a][:2]
    cells = {}
    for i in range(a):
        q, _, _, w = trace[i]
        if distance(p, q) <= radius:
            cells[q] = w
    machine = factory(cells, p, state)
    read = None
    for i in range(a, b):
        row = step(machine)
        if row[2] != trace[i][2] and read is None:
            read = i-a
        if machine.pos != trace[i+1][0]:
            return read, i-a
        if read is None:
            assert machine.h == trace[i+1][1]
            assert row == trace[i]
    return read, None


def measure(factory, trace, sign, slope, m):
    def inside(p):
        return 4*sign*p[0] + slope*p[1] >= 4*m

    episodes = []
    start = None
    for i, (p, _, c, _) in enumerate(trace[:-1]):
        if not inside(p):
            if start is not None:
                episodes.append((r, start, i))
                start = None
            continue
        if start is None:
            start, seen, r = i, set(), 0
        if c and p not in seen:
            r = max(r, distance(trace[start][0], p))
        seen.add(p)
    if start is not None:
        episodes.append((r, start, len(trace)-1))
    assert episodes, (sign, slope, m)
    radius, a, b = max(episodes, key=lambda e: e[0])
    read = move = None
    if radius:
        assert replay(factory, trace, a, b, radius) == (None, None)
        read, move = replay(factory, trace, a, b, radius-1)
        assert read is not None and distance(trace[a][0], trace[a+read][0]) == radius
    return dict(slope_quarters=slope, m=m, K=len(episodes), R=radius,
                R2=max(e[0] for e in episodes[:2]), start=a, stop=b,
                censored=inside(trace[b][0]), read_offset=read, move_offset=move)


def run(name, seed, pos, h, length):
    sign = -1 if name == "RLRLLL" else 1
    assert all(4*sign*x+abs(y) < 128 for x, y in [*seed, pos])
    if name == "column":
        factory = Column
        machine = factory(seed, pos, h)
        trace = []
        for expected in oracle(length):
            row = step(machine)
            assert (row[0], *row[2:]) == expected
            trace.append(row)
        assert machine.pos == (length+1, 0)
    else:
        def factory(board, p, heading):
            return Ant(name, board, p, heading)
        machine = factory(seed, pos, h)
        trace = [step(machine) for _ in range(length)]
        if name == "LLRLRL":
            assert trace[735][:2] == ((0, -7), 1)
        else:
            j = 0
            while (t := 108*j*j + 2926*j) < length:
                assert trace[t][:2] == ((-9*j, 6-3*j), 3)
                j += 1
    trace.append((machine.pos, machine.h, None, None))
    rows = [measure(factory, trace, sign, s, m)
            for s in (0, -1, 1) for m in (32, 64, 128, 256)]
    return dict(H=len(trace)-1, rows=rows)


if __name__ == "__main__":
    result = {"column": run("column", {(0, 1): 2}, (0, 0), "east", 384),
              "LLRLRL": run("LLRLRL", PORT, (0, 0), 0, 65536),
              "RLRLLL": run("RLRLLL", *ideal(), 524288)}
    files = [Path(__file__), HERE/"scripts/controls.py", OLD/"scripts/c1_ant.py",
             OLD/"results/canonical_k0.txt", OLD/"lean/Data.lean", OLD/"lean/L4Data.lean"]
    result["sha256_lf"] = {p.relative_to(ROOT).as_posix():
                           hashlib.sha256(p.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
                           for p in files}
    data = (json.dumps(result, sort_keys=True, indent=2)+"\n").encode()
    out = HERE/"results/erasures.json"
    if out.exists():
        assert out.read_bytes() == data
    else:
        with out.open("xb") as f:
            f.write(data)
    print(hashlib.sha256(data).hexdigest())
    for key in ("column", "LLRLRL", "RLRLLL"):
        print(key, result[key]["H"], "s/4 m K R R2 read move censored")
        for row in result[key]["rows"]:
            print(*(row[k] for k in ("slope_quarters", "m", "K", "R", "R2",
                                      "read_offset", "move_offset", "censored")))
