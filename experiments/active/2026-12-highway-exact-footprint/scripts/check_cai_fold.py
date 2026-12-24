"""Finite checks for Peiyuan Cai's twelve-square proof, §§2–3 (see README)."""
import json
from collections import defaultdict
from pathlib import Path

from check_rl_certificate import point
from hwy import run

# Segment lengths from the published construction. V and the W_i are
# reconstructed from the first double lap, never read from the second.
COPIES = (6, 4, 8, 6, 3, 6, 4, 6, 5, 5, 7, 6, 5, 6, 4, 6)
BRIDGES = (69, 76, 69, 32, 203, 44, 211, 44, 181, 44, 181, 32, 211, 76, 203, 76)


def fold(p):
    # Work in the paper's north-positive frame.
    x, y = p
    return (x + 4 * ((x < -19) - (x >= 18)),
            y + 4 * ((y < -13) - (y >= 19)))


def preimage(sites):
    return {(x + dx, y + dy) for x, y in sites
            for dx in (-4, 0, 4) for dy in (-4, 0, 4)
            if fold((x + dx, y + dy)) == (x, y)}


def labels(trace, m, words):
    sites = defaultdict(set)
    i = 0
    for segment, (copies, length) in enumerate(zip(COPIES, BRIDGES, strict=True)):
        for _ in range(copies + m):
            x, y, h, _ = trace[i]
            xx, yy, hh, _ = trace[i + 32]
            assert hh == h and sorted([abs(xx - x), abs(yy - y)]) == [0, 4]
            for j, (x, y, _, c) in enumerate(trace[i:i + 32]):
                assert c == words["V"][j]
                sites[segment, "V", j].add((x, -y))
            i += 32
        bridge = trace[i:i + length]
        if m == 0:
            words[segment] = [c for _, _, _, c in bridge]
        for j, (x, y, _, c) in enumerate(bridge):
            assert c == words[segment][j]
            sites[segment, "W", j].add((x, -y))
        i += length
    assert i == len(trace)
    return sites


def check_fold():
    seed = json.loads((Path(__file__).resolve().parents[1] / "fixtures/seed.json").read_text())
    board = {point(p): 1 for p in seed["black"]}
    b0, p0, _ = run("RL", board, (*point(seed["pos"]), seed["heading"]), seed["steps"])
    b1, p1, lap0 = run("RL", b0, p0, 4536)
    _, p2, lap1 = run("RL", b1, p1, 5048)
    assert (p0, p1, p2) == ((33, -4, 1), (37, -4, 1), (41, -4, 1))

    words = {"V": [c for _, _, _, c in lap0[:32]]}
    first = labels(lap0, 0, words)
    second = labels(lap1, 1, words)
    assert (words["V"][6], words[0][6]) == (1, 0)
    assert len(first) == 2264 and first.keys() == second.keys()
    for key in first:
        assert preimage(first[key]) == second[key], key

    # Differences at entry to lap 1 are harmless only if *all* later
    # folds miss the lap-0 footprint, including the eventual fixed points.
    reads = set().union(*first.values())
    diff = {(x, -y) for x, y in b1} ^ preimage({(x, -y) for x, y in b0})
    images = set()
    for p in diff:
        q = fold(p)
        while q not in images:
            images.add(q)
            q = fold(q)
    assert (len(reads), len(diff), len(images)) == (1600, 283, 361)
    assert images.isdisjoint(reads)
    print(f"{len(first)} labels, {len(reads)} sites, {len(diff)} differences, "
          f"{len(images)} images, no intersection")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without Python -O")
    check_fold()
