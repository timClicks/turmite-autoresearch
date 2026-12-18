"""Revision 3 time-weighted duration quantiles and registered collapse scores."""
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import csv
import json
import math
import random
import statistics as st

EXP = Path(__file__).resolve().parents[1]
RES = EXP / "results"
SEEDS = range(2026120401, 2026120405)


def save(path, obj):
    path.write_text(json.dumps(obj, sort_keys=True, indent=2, allow_nan=False) + "\n",
                    encoding="utf-8", newline="\n")


def quantiles(counts, exposure):
    mass = sum(t * n for t, n in counts.items())
    missing = exposure - mass
    assert 0 <= missing <= exposure
    # An unknown duration can lie anywhere in [1, infinity]. Integral ranks
    # avoid a floating-point comparison at an exact quartile.
    def durations(targets):
        out = []
        seen = 0
        for t, n in sorted(counts.items()):
            seen += t * n
            while len(out) < 3 and targets[len(out)] <= seen:
                out.append(max(1, t) if targets[len(out)] > 0 else 1)
        return out + [None] * (3 - len(out))

    ranks = [(i * exposure + 3) // 4 for i in (1, 2, 3)]
    return [durations([(i * mass + 3) // 4 for i in (1, 2, 3)]),
            durations([r - missing for r in ranks]), durations(ranks)]


def scores(rows, compact):
    keep = [w for w in rows if not w["escaped"] and w["n"] >= 200
            and w["L"] >= 4 and w["missing"] <= 0.10 * w["exposure"]]
    base = {"retained": len(keep), "available": len(rows)}
    if len(keep) < 4:
        return base
    span = lambda xs: max(xs) / min(xs)
    base["L_span"] = span([w["L"] for w in keep])
    if base["L_span"] < 2:
        return base
    if compact:
        base["area_span"] = span([w["area"] for w in keep])
        base["median_compactness"] = st.median(w["area"] / w["perimeter"]**2 for w in keep)
        if base["area_span"] < 4 or base["median_compactness"] < 0.04:
            return base
    for power in (1, 2):
        point, lower, upper = [], [], []
        for a, b in combinations(keep, 2):
            offset = power * math.log2(a["L"] / b["L"])
            for qa, qb in zip(zip(*a["quantiles"]), zip(*b["quantiles"])):
                def diff(x, y):
                    return math.log2(x / y) - offset
                lo, hi = diff(qa[1], qb[2]), diff(qa[2], qb[1])
                point.append(abs(diff(qa[0], qb[0])))
                lower.append(max(lo, -hi, 0))
                upper.append(max(abs(lo), abs(hi)))
        base[str(power)] = [st.mean(x) for x in (point, lower, upper)]
    return base


def panel(by_seed, compact=False):
    seeds = {str(s): scores(rows, compact) for s, rows in sorted(by_seed.items())}
    out = {"seeds": seeds, "verdict": "insufficient support"}
    if any("1" not in v for v in seeds.values()):
        return out
    out["verdict"] = "unresolved"
    for p in ("1", "2"):
        values = [s[p] for s in seeds.values()]
        out[p] = [st.mean(x) for x in zip(*values)]
        out["sd_" + p] = st.stdev(v[0] for v in values)
    for p, other in [("1", "2"), ("2", "1")]:
        n = sum(s[p][0] < s[other][0] for s in seeds.values())
        if out[other][1] > 0 and out[p][2] <= 0.75 * out[other][1] and 4*n >= 3*len(seeds):
            out["verdict"] = p
    return out


def synthetic():
    # One long event outweighs three one-step events. Adding two unknown
    # steps leaves the first quartile ambiguous and fixes the other two.
    assert quantiles({1: 3, 8: 1}, 13) == [[1, 8, 8], [1, 8, 8], [8, 8, 8]]
    out = {}
    for p in (1, 2, 1.5):
        samples = {}
        for seed in SEEDS:
            rng = random.Random(seed)
            rows = []
            for width in (8, 12, 16, 24, 32, 48, 64):
                counts = Counter()
                total = 0
                for block in range(1, 4001):
                    tau = 1 if rng.random() < 0.90 else round(width**p * (1 + rng.random()))
                    total += tau * 5
                    if block % 100:
                        counts[tau] += 5
                mass = sum(t*n for t, n in counts.items())
                rows.append(dict(L=width, n=sum(counts.values()), escaped=False, exposure=total,
                                 missing=total-mass, quantiles=quantiles(counts, total)))
            samples[seed] = rows
        out[str(p)] = panel(samples)
    out["pass"] = [out[p]["verdict"] for p in ("1", "2", "1.5")] == ["1", "2", "unresolved"]
    return out


def summarize(windows, exact, spec, band=(16, 24)):
    with windows.open() as f:
        wins = {int(w["k"]): w for w in csv.DictReader(f)}
    h = defaultdict(Counter)
    exposure = {}
    with exact.open() as f:
        for r in csv.DictReader(f):
            assert r["spec"] == spec
            key = int(r["k"]), int(r["centre"])
            t, n = int(r["tau"]), int(r["count_or_exposure"])
            if t:
                h[key][t] += n
            else:
                exposure[key] = n
    classes = {"boundary": 0, "centre": 1} if spec.startswith("idla:") else {"boundary": 0}
    result = {}
    for name, cls in classes.items():
        rows = []
        for k, w in sorted(wins.items()):
            if not band[0] <= k <= band[1]:
                continue
            counts = h[k, cls]
            total = exposure[k, cls]
            area, perimeter = int(w["area"]), int(w["perimeter"])
            mass = sum(t*n for t, n in counts.items())
            assert w["spec"] == spec and exposure[k, 0]+exposure[k, 1] == int(w["interior_steps"])
            rows.append(dict(k=k, L=area/perimeter, area=area, perimeter=perimeter,
                             escaped=w["escaped"] == "true", n=sum(counts.values()), exposure=total,
                             missing=total-mass, quantiles=quantiles(counts, total)))
        result[name] = rows
    return result

