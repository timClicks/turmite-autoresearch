"""Check the replay and separate the two steps of the contraction."""
import csv
from itertools import groupby
from score import HERE, RULES


def comparisons():
    with (HERE / "results/edges.csv").open() as extra, (HERE / "results/records.csv").open() as orig:
        rows = list(csv.DictReader(extra))
        for old, new in zip(csv.DictReader(orig), rows, strict=True):
            assert all(new[k] == v for k, v in old.items())
    for (word, m), block in groupby(rows, lambda r: (r["rule"], int(r["m"]))):
        block = list(block)
        for k in range(1, m):
            for name, key, step in [("home", "home_tail", -1), ("hit", "hit_ball", 1)]:
                r = block[k]
                v, u = int(r[key]), int(block[k+step][key])
                i, c = int(r[name+"_reads"]), int(r[name+"_cross"])
                assert c <= i <= u and v <= i and 50*v <= 49*u
                yield word, name, m, int(r["t"]), k, v, u, i, c


def summary():
    rows = list(comparisons())
    for word in RULES:
        for name in ["home", "hit"]:
            pairs = [r[2:] for r in rows if r[:2] == (word, name)]
            first = sum(5*c > 2*i for m, t, k, v, u, i, c in pairs)
            middle = sum(5*c > 2*u for m, t, k, v, u, i, c in pairs)
            last = sum(20*v > 49*c for m, t, k, v, u, i, c in pairs)
            worst = max(pairs, key=lambda r: 5*r[-1] - 2*r[-3])
            yield word, name, len(pairs), first, middle, last, *worst


if __name__ == "__main__":
    print("rule,set,pairs,incident_fail,expanded_fail,stay_fail,max_expanded_excess_m,t,k,V,U,I,C")
    for row in summary():
        print(*row, sep=",")
