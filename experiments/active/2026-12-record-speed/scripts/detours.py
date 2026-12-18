"""First equal poses and subsequent splits from paired local restarts."""
import hashlib
import json
from collections import Counter

from single_mark import Ant, HERE, PORT, ideal, pose

RESULTS = HERE / "results"
DIRECTIONS = (-1j, 1, 1j, -1)


def trace(rule, cells, start, n):
    """Before each departure, check position, heading and read by visit counting."""
    ant = Ant(rule, cells, start[:2], start[2])
    p, v = complex(*start[:2]), DIRECTIONS[start[2]]
    visits = Counter()
    rows = []
    for _ in range(n):
        q = int(p.real), int(p.imag)
        c = (cells.get(q, 0) + visits[q]) % len(rule)
        visits[q] += 1
        assert pose(ant) == (*q, DIRECTIONS.index(v))
        rows.append((q, ant.h, c))
        v *= 1j if rule[c] == "R" else -1j
        p += v
        assert ant.step() == (*q, c, DIRECTIONS.index(v))
        assert complex(*ant.pos) == p
    return rows + [(ant.pos, ant.h, ant.cells.get(ant.pos, 0))]


def measure(rule, paths):
    a, b = paths
    assert a[0][:2] == b[0][:2] and a[1][0] != b[1][0]
    for i in range(1, len(a)):
        if a[i][:2] == b[i][:2]:
            break
    else:
        return {}
    row = dict(M=i-1, pose=(*a[i][0], a[i][1]))
    for j in range(i, len(a)-1):
        assert a[j][:2] == b[j][:2]
        if rule[a[j][2]] != rule[b[j][2]]:
            site = a[j][0]
            visits = [[k for k in range(i) if path[k][0] == site] for path in paths]
            row.update(S=site, split=j, visits=visits, D=len(visits[1])-len(visits[0]))
            break
    return row


def restart(rule, start, saved):
    cells, p, h = start
    t = saved["changed_update"]
    # The erasure at entry has no effect until its first read.
    prefix = trace(rule, cells, (*p, h), t)
    mark = tuple(saved["mark"])
    assert all(q != mark for q, _, _ in prefix[saved["entry_time"]:t])
    assert prefix[t][0] == mark and prefix[t][2] == saved["colour"]
    board = cells.copy()
    for q, _, c in prefix[:t]:
        board[q] = (c+1) % len(rule)
    return board, (*mark, prefix[t][1])


def study(rule, start, saved, prior):
    board, initial = restart(rule, start, saved)
    mark = initial[:2]

    def run(cells):
        return [trace(rule, b, initial, 64) for b in (cells, cells | {mark: 0})]

    paths = run(board)
    baseline = measure(rule, paths)
    i, j, site = baseline["M"]+1, baseline["split"], baseline["S"]
    assert baseline["M"] == saved["first_match"]
    assert list(baseline["pose"]) == prior["reunion"]
    assert [[k+saved["changed_update"] for k in v] for v in baseline["visits"]] == prior[
        "split_site_visits_before_reunion"]
    assert j+saved["changed_update"] == prior["shared"][-1]["update"]
    assert list(site) == prior["shared"][-1]["site"]
    support = sorted({q for path in paths for q, _, _ in path[:j+1]} - {mark})
    edits = []
    for q in support:
        old = board.get(q, 0)
        for c in range(len(rule)):
            if c != old:
                row = measure(rule, run(board | {q: c}))
                edits.append(dict(edit=(*q, old, c), **row))

    # The baseline site is first read after reunion precisely on the next split.
    assert all(q != site for q, _, _ in paths[0][i:j])
    copy = board | {mark: 0}
    for q, _, c in paths[1][:i]:
        copy[q] = (c+1) % len(rule)
    turns = ""
    for k in range(len(rule)):
        cells = copy | {site: (paths[0][j][2]+k) % len(rule)}
        trial = trace(rule, cells, baseline["pose"], j-i+1)
        assert all(r[:2] == s[:2] for r, s in zip(trial[:-1], paths[0][i:j+1], strict=True))
        turns += rule[trial[-2][2]]

    print(rule, baseline, turns, len(edits))
    for k, (a, b) in enumerate(zip(*paths)):
        if k > j:
            break
        print(k, *[(*q, "NESW"[h], c, rule[c]) for q, h, c in (a, b)])
    print(Counter((r.get("M"), r.get("D")) for r in edits))
    for m17 in (True, False):
        hits = [r for r in edits if "D" in r and (r["M"] == 17) == m17
                and (r["D"] == 3) != m17]
        print(len(hits), sorted(hits, key=lambda r: (r["S"] != site,
              r["pose"] != baseline["pose"]))[:2])
    return dict(baseline=baseline, paths=[p[:j+1] for p in paths], phase_turns=turns, edits=edits)


if __name__ == "__main__":
    inputs = {k: (RESULTS / (k+".json")).read_bytes() for k in ("single_mark", "reunion")}
    result = {"sha256": {k: hashlib.sha256(v).hexdigest() for k, v in inputs.items()}}
    for rule, start in [("LLRLRL", (PORT, (0, 0), 0)), ("RLRLLL", ideal())]:
        result[rule] = study(rule, start, *(json.loads(v)[rule] for v in inputs.values()))
    data = (json.dumps(result, indent=2, sort_keys=True)+"\n").encode()
    out = RESULTS / "detours.json"
    if out.exists():
        assert out.read_bytes() == data
    else:
        with out.open("xb") as f:
            f.write(data)
