"""Paired turn history. Preserve one row per window, start, sample and strip."""
import csv
import sys
from statistics import mean, stdev

from analyze import P, save, split
from predict import RULES


def integers(path):
    with path.open() as f:
        return [list(map(int, row)) for row in csv.reader(f)]


def check_prior(path, launches):
    old = P / "scratch/joint" / path.name
    assert old.with_suffix(".done").read_text().split(",")[:5] == path.with_suffix(".done").read_text().split(",")
    with old.with_suffix(".csv").open() as f:
        trip = 0
        trips = []
        for row in csv.DictReader(f):
            trip += int(row["first"])
            trips.append(trip)
    prev = None
    for r, ref in zip(launches, integers(old.with_suffix(".forks")), strict=True):
        assert r[2:4] == ref[1:3]
        assert [r[0], *r[4:6], *r[14:16]] == ref[-5:]
        pair = (r[1], trips[ref[0]])
        if prev is not None:
            assert (prev[0] == pair[0]) == (prev[1] == pair[1])
        prev = pair


def fractions(row, strip):
    start = 4 + 10 * strip
    n, now, e1, e9, e17, e25, e33, touched, lr, rl = row[start:start+10]
    assert n > 0 and 0 <= lr + rl <= touched <= n
    assert now == (e33 if strip else e25) + lr - rl
    assert all(0 <= v <= n for v in row[start+1:start+10])
    values = dict(now=now, e1=e1, e9=e9, e17=e17, e25=e25,
                  touched=touched, lr=lr, rl=rl, net=lr-rl)
    if strip:
        values["e33"] = e33
    return {k: v/n for k, v in values.items()}


def measure(stage, rule, seed):
    path = P / "scratch" / stage / f"{rule}_{seed}"
    word, patch, status, steps, area = path.with_suffix(".done").read_text().split(",")
    assert (rule, str(seed)) == (word, patch)
    rows = integers(path.with_suffix(".csv"))
    launches = [r for r in rows if r[2]]
    if stage == "historycheck":
        check_prior(path, launches)
    windows = [(49152, 98304), (110592, 221184)]
    measured = []
    ok = status == "done"
    for w, (lo, hi) in enumerate(windows):
        raw = [r for r in rows if lo <= r[0] < hi]
        valid = [r for r in raw if r[4] and r[14]]
        launches = [r for r in valid if r[2]]
        first = [g[0] for g in split(launches, lambda r: r[1]).values()]
        grid = [r for r in valid if not r[2]]
        if status == "done":
            assert [r[0] for r in raw if not r[2]] == list(range(lo, hi, 1024))
        ok &= len(first) >= 10 and len(launches) >= 100 and len(grid) > 0
        for sample, batch in [("launch", launches), ("first", first), ("area", grid)]:
            for strip in (0, 1):
                d = dict(rule=rule, seed=seed, status=status, steps=steps, area=area,
                         window=w, gaps=len(raw)-len(valid), sample=sample,
                         depth=25+8*strip, n=len(batch))
                values = [fractions(r, strip) for r in batch]
                if values:
                    d.update({k: mean(v[k] for v in values) for k in values[0]})
                measured.append(d)
    return [dict(d, ok=int(ok)) for d in measured]


def report(rows):
    valid = [r for r in rows if r["ok"]]
    print("launches", sum(r["n"] for r in valid if r["depth"] == 25 and r["sample"] == "launch"),
          "gaps", sum(r["gaps"] for r in rows[::6]))
    for label, group in split(valid, lambda r: (r["rule"], r["sample"], r["depth"])).items():
        pairs = list(split(group, lambda r: r["seed"]).values())
        print(label, len(pairs))
        for key in ("e1", "e9", "e17", "e25", "e33", "now", "net", "touched", "lr", "rl"):
            if key not in group[0]:
                continue
            diff = [a[key]-b[key] for a, b in pairs]
            print(key, *(round(mean(p[i][key] for p in pairs), 6) for i in (0, 1)),
                  round(mean(diff), 6), round(stdev(diff), 6) if len(diff) > 1 else None,
                  sum(v > 0 for v in diff))


if __name__ == "__main__":
    stage = sys.argv[1]
    seeds = {"historycheck": range(202612245301, 202612245303),
             "history": range(202612250101, 202612250117)}[stage]
    rows = [r for rule in RULES for seed in seeds for r in measure(stage, rule, seed)]
    if stage == "historycheck":
        assert all(r["ok"] and not r["gaps"] for r in rows)
        print("Validated launches", sum(r["n"] for r in rows[::6]))
    else:
        report(rows)
        save("history.csv", rows)

