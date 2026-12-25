"""Count exact boundary departures, and check all 12 phases at entry."""
import sys
from statistics import mean, stdev

import numpy as np

from analyze import P, save
from exposure import GRIDS, weights
from history import RULES, integers


def window(rows, rule):
    # Equal mass per snapshot, then condition using joint masses.
    x = (rows[:, 2:] / rows[:, 1:2]).mean(axis=0)
    now, phase_one, high, high_r, low_r = x[:5]
    zero, one = x[5:8], x[8:11]
    phases = x[12:]
    assert len(phases) == len(rule) == 12
    assert abs(sum(phases)-high) < 1e-12
    assert abs(sum(v for v, turn in zip(phases, rule) if turn == "R")-high_r) < 1e-12
    out = dict(zero=sum(zero), one=sum(one), low=1-high, total2=x[11])
    assert out["zero"]+out["one"] <= out["low"]+1e-12
    for name, mass in [("zero", zero), ("one", one)]:
        if sum(mass) >= .01:
            for key, value in zip(("b1", "b2", "other"), mass):
                out[name+"_"+key] = value/sum(mass)
    if high >= .01:
        p = phases/high
        out["tv"] = sum(abs(p-1/12))/2
        out["right"] = high_r/high
        out.update({f"p{i}": v for i, v in enumerate(p)})
    return out


def measure(stage, rule, seed):
    path = P/"scratch"/stage/f"{rule}_{seed}"
    spec = path.with_suffix(".done").read_text()
    word, patch, status, steps, area = spec.split(",")
    assert (word, patch) == (rule, str(seed))
    out = dict(rule=rule, seed=seed, status=status, steps=steps, area=area, ok=0)
    if status != "done":
        return out
    rows = np.array(integers(path.with_suffix(".csv")), dtype=np.int64)
    np.testing.assert_array_equal(rows[:, 0], np.concatenate(GRIDS))
    if min(rows[:, 1]) == 0:
        return out
    assert np.all(rows[:, 14:].sum(axis=1) == rows[:, 4])
    if stage == "boundarycheck":
        prior = P/"scratch/exposure"/path.name
        assert prior.with_suffix(".done").read_text() == spec
        clocks = np.fromfile(prior.with_suffix(".bin"), dtype="<u8").reshape(-1, 10)
        def counts(k):
            changed = clocks.copy()
            changed[:, 5] = clocks[:, k+2]
            return np.concatenate([weights(changed, grid)[2] for grid in GRIDS])
        np.testing.assert_array_equal(rows[:, 1], np.concatenate([weights(clocks, g)[1] for g in GRIDS]))
        np.testing.assert_array_equal(rows[:, 1]-rows[:, 7:10].sum(axis=1), counts(1))
        np.testing.assert_array_equal(rows[:, 10:13].sum(axis=1), counts(1)-counts(2))
        np.testing.assert_array_equal(rows[:, 4], counts(3))
    out["ok"] = 1
    for suffix, batch in [("_s", rows[:48]), ("_l", rows[48:])]:
        out.update({k+suffix: float(v) for k, v in window(batch, rule).items()})
    for key in ["total2", "low"]:
        out[key] = out[key+"_l"]-out[key+"_s"]
    return out


def check():
    # Unequal snapshot sizes with a known uniform high group and two low cells.
    r = [0, 14, 0, 0, 12, 7, 0, 0, 1, 0, 1, 0, 0, 2]+[1]*12
    s = [0, 12, 0, 0, 12, 7, 0]+[0]*7+[1]*12
    d = window(np.array([r, s]), RULES[0])
    assert d["tv"] < 1e-12 and d["zero_b2"] == d["one_b1"] == 1
    assert abs(d["total2"]-1/14) < 1e-12
    assert "one_b1" not in window(np.array([s]), RULES[0])


if __name__ == "__main__":
    check()
    stage = sys.argv[1]
    seeds = {"boundarycheck": range(202612251101, 202612251103),
             "boundary": range(202612251201, 202612251217)}[stage]
    panel = []
    for rule in RULES:
        rows = [measure(stage, rule, s) for s in seeds]
        panel.extend(rows)
        good = [r for r in rows if r["ok"]]
        print(rule, len(good), "supported pairs")
        if stage == "boundarycheck":
            assert len(good) == 2
        elif len(good) >= 12:
            for k in ("zero_b2", "one_b1", "tv", "right", "total2", "low"):
                valid = [r for r in good if k+"_s" in r and k+"_l" in r]
                print(k, len(valid))
                if len(valid) >= 12:
                    for suffix in ["_s", "_l"]+([""] if k in ("total2", "low") else []):
                        x = [r[k+suffix] for r in valid]
                        print(suffix, round(mean(x), 7), round(stdev(x), 7), sum(v > 0 for v in x))
    if stage == "boundary":
        save("boundary.csv", panel)
