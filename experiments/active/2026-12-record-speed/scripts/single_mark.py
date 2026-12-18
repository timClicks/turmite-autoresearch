"""Isolate one mark selected by the radial intervention. No random choices."""
import hashlib
import json

from erasures import Ant, HERE, PORT, distance, ideal


def pose(ant):
    return (*ant.pos, ant.h)


def test(rule, seed, pos, h, row):
    a = row["start"]
    t = a + row["read_offset"]
    end = t+1+4096
    base = Ant(rule, seed, pos, h)
    # Independent replay by visit counts with complex heading rotations.
    origin = complex(*pos)
    v = (-1j, 1, 1j, -1)[h]
    counts, last = {}, {}
    for i in range(end):
        p = (int(origin.real), int(origin.imag))
        c = (seed.get(p, 0) + counts.get(p, 0)) % len(rule)
        if i == a:
            entry, board = pose(base), base.cells.copy()
        if i == t:
            target, colour, written = p, c, last[p]
            assert written < a and board[p] == c != 0
            assert distance(entry[:2], p) == row["R"]
            assert rule[c] != rule[0]
        counts[p] = counts.get(p, 0)+1
        last[p] = i
        v *= 1j if rule[c] == "R" else -1j
        origin += v
        assert base.step() == (*p, c, (-1j, 1, 1j, -1).index(v))
        assert complex(*base.pos) == origin

    normal = Ant(rule, board, entry[:2], entry[2])
    del board[target]
    altered = Ant(rule, board, entry[:2], entry[2])
    for i in range(a, t):
        assert normal.step() == altered.step()
    assert normal.step()[2] == colour and altered.step()[2] == 0
    assert normal.pos != altered.pos and t-a == row["move_offset"]
    matches = []
    for j in range(1, 4097):
        normal.step()
        altered.step()
        if pose(normal) == pose(altered):
            matches.append(j)
    assert pose(normal) == pose(base)
    return dict(entry_time=a, entry=entry, mark=target, colour=colour,
                last_write=written, changed_update=t, end=end, normal=pose(normal),
                altered=pose(altered), pose_matches=len(matches),
                first_match=matches[0] if matches else None)


if __name__ == "__main__":
    raw = (HERE/"results/erasures.json").read_bytes()
    rows = json.loads(raw)
    result = {"erasures_sha256": hashlib.sha256(raw).hexdigest()}
    for rule, start in [("LLRLRL", (PORT, (0, 0), 0)), ("RLRLLL", ideal())]:
        row, = [r for r in rows[rule]["rows"] if r["m"] == 256 and not r["slope_quarters"]]
        result[rule] = test(rule, *start, row)
        assert result[rule]["end"] < rows[rule]["H"]
    data = (json.dumps(result, indent=2, sort_keys=True)+"\n").encode()
    out = HERE/"results/single_mark.json"
    if out.exists():
        assert out.read_bytes() == data
    else:
        with out.open("xb") as f:
            f.write(data)
    print(data.decode())
