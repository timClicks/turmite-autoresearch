"""Worst possible singleton shortage over all P9 permutations."""
import csv
from collections import Counter, defaultdict
from itertools import permutations, product

import numpy as np
from matching import RESULTS
from shuffle import panel


def optima(z, groups, links):
    group_id = np.empty(len(z), dtype=int)
    order = []
    prefix = []
    for k, g in enumerate(groups):
        group_id[g] = k
        order.append(sorted(g, key=lambda i: (-z[i], i)))
        prefix.append(np.cumsum(np.maximum(0, -z[order[-1]])))
    for i, region in enumerate(links):
        assert i in region
        amounts = Counter(group_id[region])
        # Each group contributes its least possible supply to the region.
        # Its largest z can simultaneously occupy the central slot.
        supply = sum(prefix[k][n-1] for k, n in amounts.items())
        gap = z[order[group_id[i]][0]] - supply
        if gap > 0:
            # Construct a full permutation for an independent feasibility check.
            perm = np.arange(len(z))
            for k in amounts:
                target = sorted(groups[k], key=lambda j: (j != i, j not in region, j))
                perm[target] = order[k]
            assert np.array_equal(np.sort(perm), np.arange(len(z)))
            assert np.array_equal(group_id, group_id[perm])
            assert z[perm[i]] - np.maximum(-z[perm[region]], 0).sum() == gap
        yield max(0, gap)


def check():
    groups = [np.array([0, 2, 4]), np.array([1, 3])]
    z = np.array([2, 0, -4, -1, 1])
    links = [[0, 1, 2], [0, 1], [2, 3], [3, 4, 0], [4, 2, 1, 0]]
    actual = [0]*len(z)
    for choices in product(*(permutations(g) for g in groups)):
        moved = z.copy()
        for g, choice in zip(groups, choices):
            moved[g] = z[list(choice)]
        for i, region in enumerate(links):
            actual[i] = max(actual[i], moved[i] - np.maximum(-moved[region], 0).sum())
    assert list(optima(z, groups, links)) == actual


if __name__ == "__main__":
    check()
    rows = defaultdict(list)
    with (RESULTS/"sites.csv").open() as stream:
        for r in csv.DictReader(stream):
            if r["rule"] == "RRLLR" and int(r["m"]) >= 18:
                rows[int(r["m"])].append(r)
    print("m,a,b,read_sites,possible_centres,worst_gap,x,y")
    for m in range(18, 26):
        counts, groups, links = panel(rows[m])
        for a, b in ((5, 2), (99, 40)):
            gaps = list(optima(a*counts[:, 1]-b*counts[:, 0], groups, links))
            worst = max(gaps)
            site = rows[m][gaps.index(worst)] if worst else dict(x="", y="")
            print(m, a, b, len(gaps), np.count_nonzero(gaps), worst, site["x"], site["y"], sep=",")
