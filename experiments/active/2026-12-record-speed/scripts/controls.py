"""Run from repo root under uv. Emit deterministic JSON, never replace data."""
import ast
import hashlib
import json
import random
import sys
from pathlib import Path

from memory import Cut, cuts, links

if not __debug__:
    raise SystemExit("Assertions required")
ROOT = Path(__file__).resolve().parents[4]
OLD = ROOT / "experiments/archive/2026-10-rlrlll-macro-transition"
sys.path.insert(0, str(OLD / "scripts"))
from c1_ant import Ant, parse_canonical, start_state

PORT = {(0, 0): 2, (1, -1): 2, (1, -2): 3, (-1, -4): 4, (-3, -7): 3, (-2, -1): 1}
WORD = "01101001"
PROGRAM = PORT.copy()
for j, bit in enumerate(WORD):
    if bit == "1":
        PROGRAM[197+8*j, -211-8*j] = 1
        PROGRAM[202+8*j, -216-8*j] = 2


def brute(trace, seed, t):
    past, future = {}, {}
    for a, (p, w) in enumerate(trace[:t]):
        past[p] = (a, w)
    for b in reversed(range(t, len(trace))):
        future[trace[b][0]] = b
    x, y = trace[t][0]
    ds, gaps, unresolved = [], [], 0
    for p, (a, w) in past.items():
        if w and p in future:
            ds.append(abs(p[0]-x) + abs(p[1]-y))
            gaps.append(future[p]-a)
        elif w:
            unresolved += 1
    return Cut(len(ds), max(ds, default=0), max(gaps, default=0),
               len((set(seed) - past.keys()) & future.keys()), unresolved)


def calibrate():
    rng = random.Random(20261218)
    line = [((i, 0), 1) for i in range(17)]
    back = line + line[-2::-1]
    assert list(cuts(back))[16] == Cut(16, 16, 32, 0, 0)
    assert list(cuts(line))[16] == Cut(0, 0, 0, 0, 16)
    paths = [line, back, [((0, 0), w) for w in (1, 0, 1, 0)]]
    for _ in range(64):
        x = y = 0
        path = []
        for _ in range(80):
            path.append(((x, y), rng.randrange(3)))
            dx, dy = rng.choice([(1, 0), (-1, 0), (0, 1), (0, -1)])
            x, y = x+dx, y+dy
        paths.append(path)
    seed = {(0, 0), (2, 0), (0, -1), (15, 15)}
    for path in paths:
        full = list(cuts(path, seed))
        for length in (len(path)//2, len(path)):
            for i, c in enumerate(cuts(path[:length], seed)):
                assert c == brute(path[:length], seed, i)
                assert all(a <= b for a, b in zip(c[:4], full[i][:4]))
                assert c.unresolved >= full[i].unresolved
    return len(paths)


def ideal():
    cells, pos, h = start_state(parse_canonical()[0], 2)
    # Get the literal rows used in Lean's initial0 0, dropping blank padding.
    def rows(file, name):
        source = (OLD / "lean" / file).read_text(encoding="utf8")
        raw = source.split("def " + name + " :", 1)[1].split(":=", 1)[1].strip()
        return ast.literal_eval(raw[:raw.index("]]")+2] if raw.startswith("[[")
                                else raw[:raw.index("]")+1])
    grid = (rows("L4Data.lean", "top0") + [rows("Data.lean", "bulk0")]*2
            + rows("L4Data.lean", "bottom0"))
    assert (pos, h) == ((0, 6), 3)
    assert cells == {(i-3, j): c for j, row in enumerate(grid)
                     for i, c in enumerate(row) if c}
    return cells, pos, h


def run(name, seed, pos, heading, length, window):
    sweep = name == "sweeper"
    ant = Ant("RLRLLL" if sweep else "LLRLRL", seed, pos, heading)
    trace, poses = [], []
    for _ in range(length):
        poses.append((*ant.pos, ant.h))
        x, y, c, _ = ant.step()
        trace.append(((x, y), (c+1) % 6))
    poses.append((*ant.pos, ant.h))
    if not sweep:
        assert poses[735] == (0, -7, 1) and poses[955] == (2, -9, 1)
        for j in range(len(WORD)+1):
            w = WORD[:j].count("1") if name == "program" else 0
            assert poses[22621+880*j+72*w] == (197+8*j, -208-8*j, 1)
    full = list(cuts(trace, seed))
    half = list(cuts(trace[:length//2], seed))
    a, b = window
    block = full[a:b]
    report = {
        "H": length, "window": window, "initial_support": len(seed),
        "complete_links": sum(end is not None for _, end, _ in links(trace)),
        "unresolved_writes_at_H": sum(end is None for _, end, _ in links(trace)),
        "unread_seed_at_H": len(seed)-full[0].seeds,
        "overlap_pair_cuts": sum(c.count*(c.count-1)//2 for c in block),
    }
    for k, field in enumerate(Cut._fields[:3]):
        values = [c[k] for c in block]
        report[field] = dict(min=min(values), max=max(values), total=sum(values),
                             raised_vs_half=sum(full[i][k] > half[i][k] for i in range(a, b)))
    if sweep:
        joins = []
        j = 0
        while (t := 108*j*j+2926*j) <= length:
            joins.append([t, *poses[t]])
            j += 1
        report["triple_joins"] = joins
        report["match"] = all(row[1:] == [-9*j, 6-3*j, 3] for j, row in enumerate(joins))
    else:
        report["seed_at_entry"] = full[22621].seeds
        report["lag220_mismatches"] = sum(full[i][:3] != full[i+220][:3] for i in range(a, b))
        report["half_disagreements"] = sum(full[i][:3] != half[i][:3] for i in range(a, b))
    return report


def main():
    n = calibrate()
    seed, pos, h = ideal()
    reports = {"synthetic_passed": n}
    for name, cells in (("pure", PORT), ("program", PROGRAM)):
        reports[name] = run(name, cells, (0, 0), 0, 65536, (23000, 24000))
    reports["sweeper"] = run("sweeper", seed, pos, h, 131072, (32768, 65536))
    inputs = [Path(__file__), Path(__file__).with_name("memory.py"), OLD / "scripts/c1_ant.py",
              OLD / "results/canonical_k0.txt", OLD / "lean/Data.lean", OLD / "lean/L4Data.lean"]
    reports["sha256_lf"] = {p.relative_to(ROOT).as_posix():
                            hashlib.sha256(p.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
                            for p in inputs}
    data = (json.dumps(reports, indent=2, sort_keys=True) + "\n").encode()
    out = Path(__file__).resolve().parents[1] / "results/controls.json"
    out.parent.mkdir(exist_ok=True)
    if out.exists():
        assert out.read_bytes() == data, "reproduction mismatch"
    else:
        out.write_bytes(data)
    print(data.decode())


if __name__ == "__main__":
    main()
