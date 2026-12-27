"""Score the frozen three-turn forecasts on independent starts."""
from pathlib import Path
from collections import defaultdict
from statistics import mean, stdev
import sys

import polars as pl

P = Path(__file__).resolve().parents[1]
WORDS = ("RLLLRRLRRRLR", "RLRLLLLLLRLR")
H, D, F = ("LLR", "RRL"), ("LRR", "RLL"), ("LRL", "RLR")
OPEN = H + D + F
ALL = OPEN + ("LLL", "RRR")


def read(stage):
    first = {"train": 202612280101, "test": 202612280201, "suffix": 202612280301}[stage]
    groups = {}
    for word in WORDS:
        for seed in range(first, first + 16):
            path = P / "scratch/turns" / stage / f"{word}_{seed}.done"
            data = pl.read_csv(path)
            for band in range(2):
                rows = list(data.filter(pl.col("band") == band).iter_rows(named=True))
                assert rows and all((r["rule"], r["seed"]) == (word, seed) for r in rows)
                assert all(r["turns"] in ALL and r["n"] >= r["w64"] >= r["short"] >= r["long"] >= 0 for r in rows)
                groups[word, seed, band] = rows
    return groups


def check_replay(train):
    old = pl.read_csv(P / "results/opportunities.csv")
    for x in old.filter(pl.col("clock") != "depth").iter_rows(named=True):
        rows = train[x["rule"], x["seed"], x["band"]]
        assert all(r["status"] == "done" and r["steps"] == x["steps"] and r["area"] == x["area"] for r in rows)
        assert sum(r["n"] for r in rows) == x["n"]
        assert sum(r[x["clock"]] for r in rows) == sum(x[k] for k in ["w0", "w1", "w23", "w4"])
        assert sum(r["one_" + x["clock"]] for r in rows) == x["w1"]
    print("Reproduced training data for", len(train), "start-band pairs at both deadlines")


def fit(rows):
    rates = defaultdict(lambda: [0, 0])
    for r in rows:
        t, i = r["turns"], r["stratum"]
        if t in OPEN:
            for key in [(), (i,), (i, t in H), (i, t)]:
                rates[key][0] += r["long"]
                rates[key][1] += r["n"]

    def smooth(key, prior):
        w, n = rates[key]
        return (w + 100 * prior) / (n + 100)

    p = rates[()][0] / rates[()][1]
    table = {}
    for i in range(24):
        base = smooth((i,), p)
        for t in OPEN:
            table[i, t] = (p, base, smooth((i, t in H), base), smooth((i, t), base))
    return table


def score(rows, table):
    loss = [0.] * 4
    total = 0
    for r in rows:
        if r["turns"] not in OPEN:
            continue
        n, w = r["n"], r["long"]
        total += n
        for k, p in enumerate(table[r["stratum"], r["turns"]]):
            loss[k] += w * (1-p)**2 + (n-w) * p**2
    return [x / total for x in loss] if total else [None]*4


def check():
    rows = [dict(stratum=0, turns=t, n=100, long=y)
            for t, y in [("LLR", 100), ("RLL", 0), ("LLL", 0)]]
    table = fit(rows)
    assert table[0, "LLR"] == (0.5, 0.5, 0.75, 0.75)
    assert table[1, "RRL"] == (0.5,)*4
    assert score(rows, table) == [0.25, 0.25, 0.0625, 0.0625]
    for r in rows:
        r["long"] = 50
    assert score(rows, fit(rows)) == [0.25]*4
    print("Known signal, null and empty bins passed")


def save(name, records):
    out = P / "results" / (name + ".csv")
    text = pl.DataFrame(records, infer_schema_length=None).write_csv()
    if out.exists():
        assert out.read_text() == text
    else:
        out.write_bytes(text.encode())


def estimates(train):
    models, weights = {}, []
    for word in WORDS:
        for band in range(2):
            m = fit([r for (w, _, b), rows in train.items() if (w, b) == (word, band) for r in rows])
            models[word, band] = m
            for (i, t), (p, base, miss, full) in m.items():
                weights.append(dict(rule=word, band=band, stratum=i, turns=t,
                                    rate=p, baseline=base, miss=miss, full=full))
    save("turn_weights", weights)
    return models


def evaluate(test, models):
    records = []
    for (word, seed, band), rows in test.items():
        row = {k: rows[0][k] for k in ("rule", "seed", "band", "status", "steps", "area")}
        for t in ALL:
            for k in ("n", "w64", "short", "long"):
                row[f"{t}_{k}"] = sum(r[k] for r in rows if r["turns"] == t)
        row.update(zip(["rate", "baseline", "miss", "full"], score(rows, models[word, band])))
        records.append(row)
    save("turn_test", records)
    return records

def count(row, group, k="n"):
    return sum(row[t+"_"+k] for t in group)


def summary(records):
    def stats(x):
        if len(x)<12:
            return f"unsupported n={len(x)}"
        return f"{mean(x):.7f} +/- {stdev(x):.7f} ({sum(v>0 for v in x)}/{len(x)} positive)"
    for word in WORDS:
        ok = {r["seed"] for r in records if r["rule"] == word}
        ok -= {r["seed"] for r in records if r["rule"] == word
               and (r["status"] != "done" or count(r, OPEN)<1000)}
        for band in range(2):
            subset = [r for r in records if r["rule"]==word and r["band"]==band and r["seed"] in ok]
            print(word, band, "starts", len(subset))
            if len(subset)<12:
                continue
            for g in [ALL, OPEN, H, D+F, D, F, *[(t,) for t in ALL]]:
                a = [r for r in subset if count(r,g)>=100]
                print("/".join(g), sum(count(r,g) for r in subset), len(a),
                      *(round(mean(count(r,g,k)/count(r,g) for r in a),7)
                        for k in ["w64","short","long"] if len(a)>=12))
            for g in (D+F, D):
                a = [r for r in subset if min(count(r,g),count(r,H))>=100]
                print("H minus", g, stats([count(r,H,"long")/count(r,H)-count(r,g,"long")/count(r,g) for r in a]))
            print("loss", *(round(mean(r[k] for r in subset),8) for k in ["rate","baseline","miss","full"]))
            for k in ("miss","full"):
                print(k, "gain", stats([r["baseline"]-r[k] for r in subset]))


if __name__ == "__main__":
    check()
    if sys.argv[1] in ("train","test"):
        train = read("train")
        check_replay(train)
        models = estimates(train)
        if sys.argv[1] == "test":
            summary(evaluate(read("test"), models))
    else:
        assert sys.argv[1] == "check"

