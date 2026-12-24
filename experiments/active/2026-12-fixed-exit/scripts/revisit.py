"""Partition right turns at entry by the number of earlier interior writes."""
import sys
from math import isclose
from statistics import mean, stdev

from analyze import P, save
from history import RULES, integers


def partition(a, b):
    h, u, v = ((a[k]+b[k])/2 for k in "huv")
    out = dict(mix=(a["h"]-b["h"])*(u-v), high=h*(a["u"]-b["u"]),
               low=(1-h)*(a["v"]-b["v"]))
    assert isclose(sum(out.values()), a["right"]-b["right"], abs_tol=1e-12)
    return out


def window(rows):
    # Ratio of average masses keeps the individual snapshot weights fixed.
    one, h, high, low = (mean(r[i]/r[1] for r in rows) for i in range(3, 7))
    return dict(one=one, h=h, u=high/h, v=low/(1-h), right=high+low)


def measure(stage, rule, seed):
    path = P / "scratch" / stage / f"{rule}_{seed}"
    spec = path.with_suffix(".done").read_text()
    word, patch, status, steps, area = spec.split(",")
    assert (word, patch) == (rule, str(seed))
    rows = integers(path.with_suffix(".csv"))
    if stage == "revisitcheck":
        old = P / "scratch/history" / path.name
        assert spec == old.with_suffix(".done").read_text()
        prior = [r for r in integers(old.with_suffix(".csv")) if not r[2]]
        for r, ref in zip(rows, prior, strict=True):
            assert r[:3] == [ref[0], ref[4], ref[5]] and r[5]+r[6] == ref[9]
    for _, n, now, one, h, high, low in rows:
        assert 0 <= high <= h <= n and 0 <= low <= n-h
        assert 0 <= now <= n and 0 <= one <= n
    grid = [*range(49152, 98304, 1024), *range(110592, 221184, 1024)]
    complete = status == "done" and [r[0] for r in rows] == grid and all(r[1] for r in rows)
    empty = sum(not 0 < r[4] < r[1] for r in rows)
    ok = complete and not empty
    out = dict(rule=rule, seed=seed, status=status, steps=steps, area=area, n=len(rows),
               ok=int(ok), empty=empty)
    if complete:
        for k, batch in enumerate([rows[:48], rows[48:]]):
            out[f"right{k}"] = mean((r[5]+r[6])/r[1] for r in batch)
            out[f"h{k}"] = mean(r[4]/r[1] for r in batch)
        out["right"] = out["right0"]-out["right1"]
    if ok:
        a, b = window(rows[:48]), window(rows[48:])
        for k in a:
            out[k+"0"], out[k+"1"], out[k] = a[k], b[k], a[k]-b[k]
        out.update(partition(a, b))
    return out


def check():
    # Unequal sizes, same contribution per snapshot.
    a = window([[0, 4, 0, 4, 1, 1, 0], [0, 12, 0, 6, 9, 0, 3]])
    assert a == dict(one=.75, h=.5, u=.25, v=.25, right=.25)
    b = dict(h=.25, u=.75, v=.25, right=.375)
    assert partition(a, b) == dict(mix=.0625, high=-.1875, low=0)


if __name__ == "__main__":
    check()
    stage = sys.argv[1]
    seeds = {"revisitcheck": range(202612250101, 202612250103),
             "revisit": range(202612250201, 202612250217)}[stage]
    panel = []
    for rule in RULES:
        rows = [measure(stage, rule, s) for s in seeds]
        panel.extend(rows)
        good = [r for r in rows if r["ok"]]
        print(rule, len(good), "pairs", sum(r["n"] for r in good), "snapshots")
        if stage == "revisitcheck":
            assert all("right" in r for r in rows)
            print("Empty groups", [r["empty"] for r in rows])
        elif len(good) >= 12:
            for key in list(good[0])[7:]:
                d = [r[key] for r in good]
                print(key, round(mean(d), 7), round(stdev(d), 7), sum(x > 0 for x in d))
        else:
            d = [r["right"] for r in rows if "right" in r]
            if len(d) >= 2:
                print("Descriptive only", len(d), mean(d), stdev(d), "empty", sum(r["empty"] for r in rows))
    if stage == "revisit":
        save("revisit.csv", panel)

