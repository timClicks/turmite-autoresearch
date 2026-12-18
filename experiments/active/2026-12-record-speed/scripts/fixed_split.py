"""Enumerate copy paths, keeping all original reads through the second split."""
import hashlib
import json
from collections import Counter
from itertools import product

from detours import PORT, RESULTS, ideal, restart, trace

STEP = ((0, -1), (1, 0), (0, 1), (-1, 0))


def geometry(initial, first, target):
    """No board restrictions. The last step must enter the correct pose."""
    for choices in product("LR", repeat=len(target)-2):
        x, y, h = initial
        path = []
        for t, turn in enumerate((first, *choices), 1):
            path.append((x, y))
            h = (h + (1 if turn == "R" else -1)) % 4
            dx, dy = STEP[h]
            x, y = x+dx, y+dy
            if ((x, y, h) == target[t]) != (t == len(target)-1):
                break
        else:
            yield path, first+"".join(choices)


def realise(rule, board, frozen, mark, path, turns):
    # Each site contributes an independent constraint on its initial phase.
    words = {}
    for q, turn in zip(path, turns, strict=True):
        words[q] = words.get(q, "") + turn
    edits = []
    for q, word in words.items():
        old = board.get(q, 0)
        phases = [0] if q == mark else [old] if q in frozen else range(len(rule))
        allowed = [c for c in phases if all(rule[(c+i) % len(rule)] == turn
                                             for i, turn in enumerate(word))]
        if not allowed:
            return None
        if q != mark and old not in allowed:
            edits.append((*q, old, allowed[0]))
    return sorted(edits)


def enumerate_paths(rule, start, saved, study):
    base = study["baseline"]
    m, j = base["M"]+1, base["split"]
    board, initial = restart(rule, start, saved)
    mark = initial[:2]
    a = trace(rule, board, initial, j+1)
    assert json.loads(json.dumps(a[:-1])) == study["paths"][0]
    target = [(*q, h) for q, h, _ in a[:m+1]]
    frozen = {q for q, _, _ in a[:-1]}
    site = a[j][0]
    assert site not in [q for q, _, _ in a[:j]]
    after = [q for q, _, _ in a[m:j+1]]
    required = "".join(rule[c] for _, _, c in a[m:j]) + ("L" if rule[a[j][2]] == "R" else "R")
    counts = {name: Counter() for name in ("geometry", "legal", "same_split")}
    examples = {}
    for path, turns in geometry(initial, rule[0], target):
        d = path.count(site)
        counts["geometry"][d] += 1
        edits = realise(rule, board, frozen, mark, path, turns)
        if edits is None:
            continue
        counts["legal"][d] += 1
        keep = realise(rule, board, frozen, mark, path+after, turns+required)
        # All post-reunion reads are on frozen sites. Every realisation agrees.
        assert keep is None or keep == edits
        cells = board | {mark: 0}
        for x, y, old, new in edits:
            assert (x, y) not in frozen and cells.get((x, y), 0) == old
            cells[x, y] = new
        b = trace(rule, cells, initial, j+1)
        assert [q for q, _, _ in b[:m]] == path
        assert "".join(rule[c] for _, _, c in b[:m]) == turns
        assert next(i for i in range(1, m+1) if a[i][:2] == b[i][:2]) == m
        same_split = all(a[i][:2] == b[i][:2] for i in range(m, j+1)) and a[j+1][0] != b[j+1][0]
        assert same_split == (keep is not None)
        if same_split:
            counts["same_split"][d] += 1
            if d not in examples or len(edits) < len(examples[d]["edits"]):
                examples[d] = dict(edits=edits, turns=turns,
                                   visits=[i for i, q in enumerate(path) if q == site])
    actual = "".join(rule[c] for _, _, c in study["paths"][1][:m])
    assert examples[base["D"]]["edits"] == [] and examples[base["D"]]["turns"] == actual
    return dict(counts=counts, examples=examples)


if __name__ == "__main__":
    raw = (RESULTS / "detours.json").read_bytes()
    study = json.loads(raw)
    saved = (RESULTS / "single_mark.json").read_bytes()
    assert hashlib.sha256(saved).hexdigest() == study["sha256"]["single_mark"]
    result = {"detours_sha256": hashlib.sha256(raw).hexdigest()}
    for rule, start in [("LLRLRL", (PORT, (0, 0), 0)), ("RLRLLL", ideal())]:
        result[rule] = enumerate_paths(rule, start, json.loads(saved)[rule], study[rule])
        print(rule, result[rule])
    data = (json.dumps(result, sort_keys=True, indent=2)+"\n").encode()
    out = RESULTS / "fixed_split.json"
    if out.exists():
        assert out.read_bytes() == data
    else:
        with out.open("xb") as f:
            f.write(data)
