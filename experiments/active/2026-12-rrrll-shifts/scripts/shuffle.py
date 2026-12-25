"""Randomise read counts within shells, keeping every marked edge fixed."""
import csv
from collections import defaultdict
from pathlib import Path

import numpy as np
from matching import ends, transport


def near(p):
    return {(a+i, b+j) for a, b in ends(*p) for i in (0, 1) for j in (0, 1)}


def panel(rows):
    coordinates = [(int(r["x"]), int(r["y"])) for r in rows]
    index = {p: j for j, p in enumerate(coordinates)}
    counts = np.array([(int(r["reads"]), int(r["crossings"])) for r in rows])
    groups = defaultdict(list)
    links = []
    for j, p in enumerate(coordinates):
        radius = max(max(abs(a), abs(b)) for a, b in ends(*p))
        groups[radius, counts[j, 1] % 2].append(j)
        links.append(sorted(index[q] for q in set().union(*(near(u) for u in near(p))) if q in index))
    return counts, [np.array(groups[k]) for k in sorted(groups)], links


def shortfall(z, links):
    debt, supply = np.flatnonzero(z > 0), np.flatnonzero(z < 0)
    mask = np.zeros((len(debt), len(z)), dtype=bool)
    for i, j in enumerate(debt):
        mask[i, links[j]] = True
    return transport(z[debt], -z[supply], mask[:, supply])[0]


def main():
    path = Path(__file__).resolve().parents[1] / "results"
    rows = defaultdict(list)
    with (path/"sites.csv").open() as stream:
        for r in csv.DictReader(stream):
            if r["rule"] == "RRLLR" and int(r["m"]) >= 18:
                rows[int(r["m"])].append(r)
    assert sorted(rows) == list(range(18, 26))
    panels = {m: panel(rows[m]) for m in sorted(rows)}
    for counts, groups, links in panels.values():
        assert shortfall(5*counts[:, 1] - 2*counts[:, 0], links) == 0

    print("seed,m,unpaid_2")
    for seed in range(2026122501, 2026122533):
        rng = np.random.Generator(np.random.PCG64(seed))
        for m, (counts, groups, links) in panels.items():
            perm = np.arange(len(counts))
            for group in groups:
                perm[group] = rng.permutation(group)
            shuffled = counts[perm]
            assert np.array_equal(shuffled[:, 1] % 2, counts[:, 1] % 2)
            z = 5*shuffled[:, 1] - 2*shuffled[:, 0]
            print(seed, m, shortfall(z, links), sep=",")


if __name__ == "__main__":
    main()
