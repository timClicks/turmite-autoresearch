"""Report paired changes from the per-start third-arrival counts."""
from pathlib import Path
from statistics import mean, stdev

import polars as pl

P = Path(__file__).resolve().parents[1]
WORDS = ("RLLLRRLRRRLR", "RLRLLLLLLRLR")


def measures(row):
    n = row["n"]
    w0, w1, w23, w4, h0, h1, h23, h4 = (
        row[p + k] for p in "wh" for k in ["0", "1", "23", "4"]
    )
    resolved = n - row["already"] - row["pending"]
    wait = w0 + w1 + w23 + w4
    assert wait + h0 + h1 + h23 + h4 == resolved
    assert row["miss_wait"] >= w1 + 2*w23 + 4*w4
    assert row["miss_hit"] >= h1 + 2*h23 + 4*h4
    assert resolved > w0
    return dict(wait=wait/resolved, zero=w0/resolved, one=w1/resolved,
                repeated=(w23+w4)/resolved, four=w4/resolved,
                first=h0/(resolved-w0), missed=(row["miss_wait"]+row["miss_hit"])/resolved,
                already=row["already"]/n, pending=row["pending"]/n)


def main():
    data = pl.read_csv(P / "results/opportunities.csv")
    assert data.height == data.unique(["rule", "seed", "band", "clock"]).height == 192
    for word in WORDS:
        rows = data.filter(pl.col("rule") == word)
        print(word, rows.select("seed", "status", "steps", "area").unique().sort("seed"))
        assert sorted(rows["seed"].unique()) == list(range(202612280101,202612280117))
        supported = rows.group_by("seed").agg(
            ((pl.col("status") == "done") & (pl.col("n") >= 1000)).all().alias("ok")
        ).filter("ok")["seed"].to_list()
        print("supported", len(supported))
        assert len(supported) >= 12, "inconclusive"
        for clock in ["long", "short", "depth"]:
            selection = rows.filter((pl.col("clock") == clock) & pl.col("seed").is_in(supported))
            bands = []
            for b in range(2):
                t = selection.filter(pl.col("band") == b).sort("seed")
                print(clock, b, "total/min n, already, pending, misses waiting/hit",
                      t["n"].sum(), t["n"].min(), *(t[k].sum() for k in
                      ["already", "pending", "miss_wait", "miss_hit"]))
                if clock != "depth":
                    assert t["pending"].sum() == t["already"].sum() == 0
                bands.append([measures(r) for r in t.iter_rows(named=True)])
            print("key     small    large    change   SD   positive")
            changes = {}
            for key in bands[0][0]:
                s, l = [[row[key] for row in band] for band in bands]
                diff = [y-x for x,y in zip(s,l,strict=True)]
                changes[key] = mean(diff)
                print(key, *(round(v,7) for v in (mean(s),mean(l),mean(diff),stdev(diff))),
                      sum(x > 0 for x in diff))
            if changes["wait"] > 0:
                print("repeated share", changes["repeated"]/changes["wait"])


if __name__ == "__main__":
    main()
