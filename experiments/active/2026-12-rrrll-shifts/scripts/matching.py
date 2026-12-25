"""Exact local transport of signed crossing excess at face records."""
import csv
from itertools import groupby
from pathlib import Path

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import breadth_first_order, maximum_flow

RESULTS = Path(__file__).resolve().parents[1] / "results"


def ends(x, y):
    if (x+y) % 2:
        return (x-1, y), (x, y-1)
    return (x-1, y-1), (x, y)


def incidence(sites, centre):
    # Each accessible face is labelled by its NW corner.
    return np.abs(sites - centre).max(axis=2)


def verify_record(word, m, t, sites, reads, left, old):
    assert reads.sum() == t and (reads > 0).all()
    q, rem = divmod(reads, 5)
    assert np.array_equal(2*q + np.maximum(rem-(3 if word == "RRRLL" else 2), 0), left)
    if (word, m) not in old:
        assert word == "RRLLR" and t > 2**28
        return
    block = old[word, m]
    assert len(block) == m+1
    home = incidence(sites, (0, 0)).max(axis=1)
    hit = incidence(sites, (int(block[0]["x"]), int(block[0]["y"]))).min(axis=1)
    for k, row in enumerate(block):
        assert t == int(row["t"]) and k == int(row["k"])
        for name, mask in (("home", home >= k), ("hit", hit <= k)):
            assert reads[mask].sum() == int(row[name + "_reads"])
            assert left[mask].sum() == int(row[name + "_cross"])


def transport(need, give, links):
    """Return unpaid units and the source side of an accompanying min cut."""
    n, m = len(need), len(give)
    src, sink = n+m, n+m+1
    i, j = np.nonzero(links)
    total = int(need.sum())
    cap = np.r_[need, np.full(len(i), total+1), np.minimum(give, total)]
    u = np.r_[np.full(n, src), i, np.arange(n, n+m)]
    v = np.r_[np.arange(n), n+j, np.full(m, sink)]
    graph = csr_matrix((cap, (u, v)), shape=(sink+1, sink+1))
    answer = maximum_flow(graph, src, sink)
    residual = graph - answer.flow
    residual.eliminate_zeros()
    assert (residual.data > 0).all()
    net = np.ravel(answer.flow.sum(axis=1))
    paid = int(answer.flow_value)
    assert not net[:src].any() and (net[src], net[sink]) == (paid, -paid)
    cut = np.zeros(sink+1, dtype=bool)
    cut[breadth_first_order(residual, src, return_predecessors=False)] = True
    # An unsatisfied group and its entire neighbourhood certify optimality.
    subset = cut[:n]
    neighbours = links[subset].any(axis=0)
    assert not cut[sink] and need[subset].sum()-give[neighbours].sum() == total-paid
    return total-paid, subset


def analyse(sites, balance):
    debt, slack = balance > 0, balance < 0
    need, give = balance[debt], -balance[slack]
    demand, supply = int(need.sum()), int(give.sum())
    if not demand:
        return 0, 0, supply, 0, 0, 0, ""
    left, right = sites[debt], sites[slack]
    # Edge distance = one plus the nearest distance between endpoints.
    dist = np.full((len(need), len(give)), 10**6)
    for a in range(2):
        for b in range(2):
            delta = left[:, None, a, :] - right[None, :, b, :]
            np.minimum(dist, 1 + np.abs(delta).max(axis=2), out=dist)
    missing = []
    witness = ""
    for r in range(1, max(2, int(dist.max(initial=0)))+1):
        gap, cut = transport(need, give, dist <= r)
        missing.append(gap)
        if r == 1 and gap:
            # Recover site coordinates from the two diagonal faces.
            xy = left[cut].max(axis=1)
            witness = "|".join(f"{x}:{y}" for x, y in xy)
        if gap == 0:
            return len(need), demand, supply, missing[0], gap if r == 1 else missing[1], r, witness
    assert demand > supply
    return len(need), demand, supply, missing[0], missing[1], -1, witness


def records():
    key = lambda row: (row["rule"], int(row["m"]))
    with (RESULTS/"edges.csv").open() as stream:
        old = {k: list(g) for k, g in groupby(csv.DictReader(stream), key)}
    with (RESULTS/"sites.csv").open() as stream:
        for (word, m), group in groupby(csv.DictReader(stream), key):
            rows = list(group)
            t, = {int(row["t"]) for row in rows}
            coords = [(int(row["x"]), int(row["y"])) for row in rows]
            assert len(coords) == len(set(coords))
            sites = np.array([ends(*p) for p in coords], dtype=np.int64)
            reads = np.array([int(row["reads"]) for row in rows], dtype=np.int64)
            left = np.array([int(row["crossings"]) for row in rows], dtype=np.int64)
            verify_record(word, m, t, sites, reads, left, old)
            for a, b in ((5, 2), (99, 40)):
                yield word, m, t, a, b, *analyse(sites, a*left-b*reads)


def self_test():
    # Check all 2x3 graphs against the definition of the maximum Hall deficit.
    need, give = np.array([3, 2]), np.array([2, 1, 3])
    for bits in range(64):
        links = np.array([bool(bits & 1 << k) for k in range(6)]).reshape(2, 3)
        deficits = []
        for choice in range(4):
            selected = [i for i in range(2) if choice & 1 << i]
            available = set(j for i in selected for j in range(3) if links[i,j])
            deficits.append(sum(need[i] for i in selected)-sum(give[j] for j in available))
        assert transport(need, give, links)[0] == max(deficits)
    start = (0, 0)
    visited, front = {start}, {start}
    for r in range(1, 5):
        front = {(x+i, y+j) for p in front for x, y in ends(*p)
                 for i in (0, 1) for j in (0, 1)} - visited
        visited |= front
        for p in sorted(front):
            s = np.array([ends(*start), ends(*p)])
            assert analyse(s, np.array([1, -1]))[5] == r


if __name__ == "__main__":
    self_test()
    print("rule,m,t,a,b,sites_in_debt,demand,supply,unpaid_1,unpaid_2,radius,cut_1")
    for row in records():
        print(*row, sep=",")
