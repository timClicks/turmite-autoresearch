"""Branch on feasible turns, allowing the original's read colours to change."""
import hashlib
import json
from collections import Counter
from itertools import combinations

from detours import DIRECTIONS, PORT, RESULTS, ideal, restart, trace


def search(rule, start, study, fixed, saved):
    board, initial = restart(rule, start, saved)
    mark = initial[:2]
    m, j = study["baseline"]["M"]+1, study["baseline"]["split"]
    a = trace(rule, board, initial, j+1)
    site = a[j][0]
    original = "".join(rule[c] for _, _, c in a[:-1])
    phases = {}
    counts = Counter()
    for (q, _, _), turn in zip(a[:-1], original, strict=True):
        phases[q] = {c for c in phases.get(q, range(6)) if rule[(c+counts[q]) % 6] == turn}
        assert board.get(q, 0) in phases[q]
        counts[q] += 1
    phases[mark] = {0}  # The original keeps its recorded mark.
    frozen = sorted(set(phases) - {mark})
    counts.clear()
    path = []
    totals = {stage: Counter() for stage in ("legal", "same_split")}
    exact = {stage: Counter() for stage in totals}
    failures, examples = set(), {}
    mandatory = set(range(m))

    def record(stage, turns):
        visits = [k for k, q in enumerate(path[:m]) if q == site]
        d = len(visits)
        totals[stage][d] += 1
        changes = tuple(q for q in frozen if board.get(q, 0) not in phases[q])
        if not changes:
            exact[stage][d] += 1
        if stage == "same_split" and d != 3:
            failures.add(changes)
        mandatory.intersection_update(visits)
        # Unseen squares cannot matter on this prefix.
        edits, cells = [], {mark: board[mark]}
        for q, allowed in sorted(phases.items()):
            if q == mark:
                continue
            old = board.get(q, 0)
            cells[q] = old if old in allowed else min(allowed)
            if cells[q] != old:
                edits.append((*q, old, cells[q]))
        x = trace(rule, cells, initial, j+1)
        y = trace(rule, cells | {mark: 0}, initial, len(turns))
        assert [r[:2] for r in x] == [r[:2] for r in a]
        assert "".join(rule[c] for _, _, c in y[:-1]) == turns
        assert next(i for i in range(1, m+1) if x[i][:2] == y[i][:2]) == m
        if stage == "same_split":
            assert all(x[i][:2] == y[i][:2] for i in range(m, j+1))
            assert x[j+1][0] != y[j+1][0]
            if d not in examples or len(edits) < len(examples[d]["edits"]):
                examples[d] = dict(edits=edits, turns=turns[:m], visits=visits)

    def walk(p, v, turns):
        i = len(turns)
        q = int(p.real), int(p.imag)
        match = (q, DIRECTIONS.index(v)) == a[i][:2]
        if 0 < i < m and match:
            return
        if i == j+1:
            if not match:
                record("same_split", turns)
            return
        if i >= m and not match:
            return
        if i == m:
            record("legal", turns)
        if i < m and abs(q[0]-a[m][0][0])+abs(q[1]-a[m][0][1]) > m-i:
            return
        prior = phases.get(q)
        path.append(q)
        for turn, rotation in [("L", -1j), ("R", 1j)]:
            allowed = {c for c in (prior or range(6)) if rule[(c+counts[q]) % 6] == turn}
            if allowed:
                phases[q] = allowed
                counts[q] += 1
                walk(p+v*rotation, v*rotation, turns+turn)
                counts[q] -= 1
        path.pop()
        if prior is None:
            del phases[q]
        else:
            phases[q] = prior

    walk(complex(*mark), DIRECTIONS[initial[2]], "")
    assert json.loads(json.dumps(exact)) == {k: fixed["counts"][k] for k in exact}
    # Every competing path must lose at least one permitted starting phase.
    locks = []
    if () not in failures:
        for size in range(len(frozen)+1):
            locks = [lock for lock in combinations(frozen, size)
                     if all(set(lock).intersection(changes) for changes in failures)]
            if locks:
                break
    return dict(counts=totals, mandatory_departures=sorted(mandatory),
                minimum_phase_locks=locks, examples=examples)


if __name__ == "__main__":
    raw = (RESULTS / "fixed_split.json").read_bytes()
    fixed = json.loads(raw)
    study = json.loads((RESULTS / "detours.json").read_bytes())
    saved = json.loads((RESULTS / "single_mark.json").read_bytes())
    result = {"fixed_sha256": hashlib.sha256(raw).hexdigest()}
    for rule, start in [("LLRLRL", (PORT, (0, 0), 0)), ("RLRLLL", ideal())]:
        result[rule] = search(rule, start, study[rule], fixed[rule], saved[rule])
        print(rule, result[rule])
    data = (json.dumps(result, sort_keys=True, indent=2)+"\n").encode()
    out = RESULTS / "turn_constraints.json"
    if out.exists():
        assert out.read_bytes() == data
    else:
        with out.open("xb") as f:
            f.write(data)
