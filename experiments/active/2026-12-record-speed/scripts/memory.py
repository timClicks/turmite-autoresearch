"""Retrospective lower bounds. One tuple (position, symbol written) per update."""
from heapq import heappop, heappush
from typing import NamedTuple


class Cut(NamedTuple):
    count: int
    radius: int
    span: int
    seeds: int
    unresolved: int


def links(trace):
    """Yield (departure, next read, site), with None for a censored end."""
    live = {}
    for t, (p, written) in enumerate(trace):
        if p in live:
            yield live.pop(p), t, p
        if written:
            live[p] = t
    for p, a in live.items():
        yield a, None, p


def cuts(trace, seed=()):
    """Pre-read cuts 0..H-1. Seed = positions with nonzero initial symbols."""
    h = len(trace)
    # At most one link starts per update. Seeds have no known write time.
    ends = [None] * h
    delta = [0] * (h + 1)
    for a, b, _ in links(trace):
        ends[a] = b
        if b is not None:
            delta[a + 1] += 1
            delta[b + 1] -= 1
    waiting = set(seed)
    discoveries = [0] * h
    for t, (p, _) in enumerate(trace):
        if p in waiting:
            waiting.remove(p)
            discoveries[t] = 1

    # The L1 maximum is a maximum of four signed projections. Expire
    # links lazily, retaining the one read exactly at the present cut.
    heaps = [[] for _ in range(5)]
    pending, active, censored = sum(discoveries), 0, 0
    for t, ((x, y), written) in enumerate(trace):
        active += delta[t]
        projections = (x+y, x-y, -x+y, -x-y)
        for heap in heaps:
            while heap and heap[0][1] < t:
                heappop(heap)
        radius = max((u - heap[0][0] for u, heap in zip(projections, heaps)
                      if heap), default=0)
        span = -heaps[4][0][0] if active else 0
        yield Cut(active, radius, span, pending, censored)
        pending -= discoveries[t]
        b = ends[t]
        if b is not None:
            for u, heap in zip(projections, heaps):
                heappush(heap, (u, b))
            heappush(heaps[4], (t-b, b))
        elif written:
            censored += 1
