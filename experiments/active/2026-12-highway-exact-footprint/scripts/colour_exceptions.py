"""Exact colours on a translated pose path. Epochs and phases start at zero.

Inputs use hwy's sparse finite boards and heading convention. A certificate
contains the eventual word and a sorted list of [epoch, phase, actual colour].
The caller supplies the claim (rule, board, pose, period and drift).
"""
from collections import defaultdict

import hwy


def generate(rule, board, pose, period):
    """Infer the stable word from one lap. Raise ValueError if the pose path fails."""
    _, end, trace = hwy.run(rule, board, pose, period)
    dx, dy = end[0] - pose[0], end[1] - pose[1]
    if not period or end[2] != pose[2] or (dx, dy) == (0, 0):
        raise ValueError("need a closing heading and nonzero drift")

    def split(x, y):
        # The remainder distinguishes separate rays even for nonprimitive drift.
        m = x // dx if dx else y // dy
        return (x - m * dx, y - m * dy), m

    groups = defaultdict(list)
    for i, (x, y, _, _) in enumerate(trace):
        base, m = split(x, y)
        groups[base].append((-m, i))
    marks = defaultdict(dict)
    for (x, y), c in board.items():
        base, m = split(x, y)
        if c and base in groups:
            marks[base][m] = c

    word = [0] * period
    exceptions = []
    for base, visits in groups.items():
        # At site base + s*v the visits are ordered by (s-m, i), skipping
        # negative epochs. Only a prefix can be missing. Beyond max m the
        # colour on blank ground is just the rank in this list modulo n.
        visits.sort()
        last_start = -visits[0][0]
        for rank, (_, i) in enumerate(visits):
            word[i] = rank % len(rule)
            if rule[word[i]] != rule[trace[i][3]]:
                raise ValueError("eventual turn changes the path")
        for s in sorted(set(range(-visits[-1][0], last_start)) | marks[base].keys()):
            c = marks[base].get(s, 0)
            for minus_m, i in visits:
                k = s + minus_m
                if k < 0:
                    continue
                if c != word[i]:
                    if rule[c] != rule[word[i]]:
                        raise ValueError("exception changes the path")
                    exceptions.append([k, i, c])
                c = (c + 1) % len(rule)
    return dict(word=word, exceptions=sorted(exceptions))


def verify(rule, board, pose, period, drift, certificate):
    """Check a supplied certificate without generating one or trusting any trace."""
    if type(certificate) is not dict or certificate.keys() != {"word", "exceptions"}:
        return False
    word, edits = certificate["word"], certificate["exceptions"]
    if (not isinstance(word, list) or len(word) != period or period <= 0
            or any(type(c) is not int or not 0 <= c < len(rule) for c in word)
            or not isinstance(edits, list)
            or any(type(e) is not list or len(e) != 3 or any(type(t) is not int for t in e)
                   for e in edits)):
        return False

    # Rebuild the proposed path from the unmodified word, including its seam.
    x, y, h = pose
    offsets = []
    for c in word:
        offsets.append((x - pose[0], y - pose[1]))
        h = (h + hwy.turn_of(rule, c)) % 4
        x += hwy.DIRS[h][0]
        y += hwy.DIRS[h][1]
    v = (x - pose[0], y - pose[1])
    if h != pose[2] or v == (0, 0) or v != tuple(drift):
        return False
    plan = dict(a=pose[:2], r=offsets, v=v, w=word, P=period, closes=True)
    required, consistent, finite = hwy.required_initial(rule, plan)
    if not (consistent and finite and hwy.method_b(rule, required, plan)["ok_colour"]):
        return False

    # Each prior write adds one on BOTH boards. The initial difference
    # survives every revisit, until a different turn breaks the coupling.
    def line(x, y):
        return v[1] * x - v[0] * y

    lines = {line(pose[0] + u, pose[1] + w) for u, w in offsets}
    expected = []
    for z in board.keys() | required.keys():
        if line(*z) not in lines:
            continue
        delta = (board.get(z, 0) - required.get(z, 0)) % len(rule)
        if delta:
            for k, i in hwy.on_footprint(z, plan):
                actual = (word[i] + delta) % len(rule)
                if rule[actual] != rule[word[i]]:
                    return False
                expected.append([k, i, actual])
    return edits == sorted(expected)
