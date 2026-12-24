"""Score the registered inequalities exactly. Run from the repository root."""
import csv
from fractions import Fraction
from itertools import groupby
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
RULES = ["RRRLL", "RRLLR", "RLLRR", "LLRRR", "LRRRL"]


def records():
    with (HERE / "results/records.csv").open(encoding="utf-8") as stream:
        rows = csv.DictReader(stream)
        for word, part in groupby(rows, lambda r: r["rule"]):
            last = 0
            for m, (key, group) in enumerate(groupby(part, lambda r: r["m"]), 1):
                assert int(key) == m
                group = list(group)
                t, x, y = (int(group[0][k]) for k in ("t", "x", "y"))
                assert last < t <= 2**28 and max(abs(x), abs(y)) == m
                last = t
                assert all((int(r["t"]), int(r["x"]), int(r["y"])) == (t, x, y)
                           for r in group)
                assert [int(r["k"]) for r in group] == list(range(m + 1))
                h = [int(r["home_tail"]) for r in group]
                b = [int(r["hit_ball"]) for r in group]
                assert t == h[0] and h[-1] == b[0] == 0
                assert h == sorted(h, reverse=True) and b == sorted(b)
                assert all(0 < b[j] <= h[m-j] for j in range(1, m+1))
                yield word, m, t, h, b


def score():
    seen = []
    for word, block in groupby(records(), lambda r: r[0]):
        seen.append(word)
        block = list(block)
        for stride in [1, 4]:
            for name in ["home", "hit"]:
                pairs = []
                for _, m, t, h, b in block:
                    for d in range(stride, m):
                        if name == "home":
                            k, n, den = d, h[d], h[d-stride]
                        else:
                            k = m-d
                            n, den = b[k], b[k+stride]
                        pairs.append((m, t, k, n, den))
                failures = [p for p in pairs if 50*p[3] > 49*p[4]]
                worst = max(pairs, key=lambda p: Fraction(p[3], p[4]))
                yield (word, len(block), name, stride, len(pairs), len(failures),
                       failures[0][0] if failures else "-", *worst)
    assert seen == RULES


if __name__ == "__main__":
    print("rule,records,set,stride,pairs,failures,first_failed_m,worst_m,t,k,numerator,denominator")
    for row in score():
        print(*row, sep=",")

