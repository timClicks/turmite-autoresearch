"""Window-weighted comparisons of time available for the first three writes."""
import sys
from statistics import mean, stdev

import numpy as np

from analyze import P, save
from history import RULES, integers

INF = np.iinfo(np.uint64).max
GRIDS = (np.arange(49152, 98304, 1024), np.arange(110592, 221184, 1024))


def weights(rows, grid):
    # One cell can appear in many snapshots, with a different weight each time.
    lo, hi = np.searchsorted(grid, rows[:, :2].astype(np.int64)).T
    def totals(mask):
        return (np.bincount(lo[mask], minlength=len(grid)+1) -
                np.bincount(hi[mask], minlength=len(grid)+1)).cumsum()[:-1]
    sizes = totals(slice(None))
    third = totals(rows[:, 5] != INF)
    if min(sizes) == 0:
        return None
    prefix = np.r_[0, np.cumsum(1 / sizes)] / len(grid)
    w = prefix[hi]-prefix[lo]
    assert abs(w.sum()-1) < 1e-12 and w.min() >= 0
    return w, sizes, third


def common(events, w, other, v):
    # A completion with waiting time W is kept exactly when the other cell
    # has T >= W. Use a left search to retain ties on both integer clocks.
    order = other.argsort(kind="stable")
    survival = np.r_[v[order][::-1].cumsum()[::-1], 0.]
    probabilities = survival[np.searchsorted(other[order], events)]
    return (w[:, None]*probabilities).sum(axis=0)


def compare(rows, w, v):
    def avg(x):
        return float(np.sum(w*x))
    out = {"steps": avg(rows[:, 2]), "units": avg(rows[:, 6])/(1 << 32),
           "fixed": avg(rows[:, 5] <= 1 << 18)}
    for col, name in [(2, "common"), (6, "scaled")]:
        waits = rows[:, col+1:col+4]
        scores = common(waits, w, rows[:, col], v)
        for i in range(3):
            success = avg(waits[:, i] != INF)
            key = "hit"+str(i+1)
            if col == 2:
                out[key] = success
            else:
                assert success == out[key]
            assert -1e-10 <= scores[i] <= success+1e-10
            out[name+str(i+1)] = float(scores[i])
    out["zero"] = 1-out["hit1"]
    out["one"] = out["hit1"]-out["hit2"]
    out["two"] = out["hit2"]-out["hit3"]
    out["extra"] = out["hit3"]-out["common3"]
    return out


def measure(stage, rule, seed):
    path = P/"scratch"/stage/f"{rule}_{seed}"
    spec = path.with_suffix(".done").read_text()
    word, patch, status, steps, area = spec.split(",")
    assert (word, patch) == (rule, str(seed))
    d = dict(rule=rule, seed=seed, status=status, steps=steps, area=area, ok=0)
    if status != "done":
        return d
    rows = np.fromfile(path.with_suffix(".bin"), dtype="<u8").reshape(-1, 10)
    assert (rows[:, 1] > rows[:, 0]).all()
    for col in [2, 6]:
        t = rows[:, col:col+1]
        x = rows[:, col+1:col+4]
        assert ((x == INF) | ((x > 0) & (x <= t))).all()
        assert ((x[:, :-1] < x[:, 1:]) | (x[:, :-1] == INF)).all()
    pairs = [weights(rows, g) for g in GRIDS]
    if None in pairs:
        return d
    if stage == "timecheck":
        prior = P/"scratch/revisit"/path.name
        assert spec == prior.with_suffix(".done").read_text()
        counts = np.array(integers(prior.with_suffix(".csv")))
        for i, expected in [(0, GRIDS), (1, [v[1] for v in pairs]), (4, [v[2] for v in pairs])]:
            np.testing.assert_array_equal(counts[:, i], np.concatenate(expected))
    d["ok"] = 1
    w, v = (p[0] for p in pairs)
    # Avoid sorting cells with no contribution in either window.
    mask = (w+v)>0
    rows, w, v = rows[mask], w[mask], v[mask]
    a, b = compare(rows, w, v), compare(rows, v, w)
    for k in a:
        d[k+"_s"], d[k+"_l"], d[k] = a[k], b[k], a[k]-b[k]
    return d


def check():
    # Two snapshots, one shared cell. T=0, a tie, failures and unequal mass.
    rows = np.array([[1, 3, 4, 1, 3, 4], [1, 2, 0, INF, INF, INF],
                     [2, 3, 5, 2, 4, INF], [2, 3, 6, 1, 2, 5]], dtype="<u8")
    w, sizes, _ = weights(rows, np.array([1, 2]))
    np.testing.assert_array_equal(sizes, [2, 3])
    np.testing.assert_allclose(w, [5/12, 1/4, 1/6, 1/6])
    v = np.array([.3, .1, .2, .4])
    brute = [sum(w[i]*v[j] for i in range(4) for j in range(4)
                 if rows[i, k] <= min(rows[i, 2], rows[j, 2])) for k in [3, 4, 5]]
    np.testing.assert_allclose(common(rows[:, 3:], w, rows[:, 2], v), brute)
    # Identical waiting time, different deadlines. Prefixes erase the full gap.
    assert common(np.array([[4]]), np.ones(1), np.array([3]), np.ones(1))[0] == 0
    assert common(np.array([[4]]), np.ones(1), np.array([4]), np.ones(1))[0] == 1


if __name__ == "__main__":
    check()
    stage = sys.argv[1]
    seeds = {"timecheck": range(202612250201, 202612250203),
             "exposure": range(202612251101, 202612251117)}[stage]
    panel = []
    for rule in RULES:
        rows = [measure(stage, rule, seed) for seed in seeds]
        panel.extend(rows)
        good = [r for r in rows if r["ok"]]
        print(rule, len(good), "supported pairs")
        if stage == "timecheck":
            assert len(good) == 2
        elif len(good) >= 12:
            for k in [k for k in good[0] if k+"_s" in good[0]]:
                x = [r[k] for r in good]
                print(k, *(round(mean(r[k+p] for r in good), 7) for p in ("_s", "_l")),
                      round(mean(x), 7), round(stdev(x), 7), sum(v > 0 for v in x))
    if stage == "exposure":
        save("exposure.csv", panel)
