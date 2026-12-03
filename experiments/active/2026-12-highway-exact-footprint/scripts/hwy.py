"""Exact read-footprint checks for a translated periodic ant plan (stdlib only; no import from src/).

Repository frame: x right, y down; heading 0 = N (0,-1), 1 = E, 2 = S, 3 = W. Colour c turns by rule[c]
(R = +1, L = +3), becomes (c + 1) mod n, then the ant steps. Boards are dicts {(x, y): colour}, colour 0 absent.

Method A (relative; first-difference coupling, as in Ke v0.2.1 Lemma 4) and Method B (direct; Ke's Lemma 5 finite
breakpoint test, generalised from toggle parity to colour-clock arithmetic mod n) are described in ../README.md.
"""
DIRS = [(0, -1), (1, 0), (0, 1), (-1, 0)]


def turn_of(rule, c):
    return 1 if rule[c] == "R" else 3


def run(rule, board, pose, steps):
    """Plain ant. Returns (board_after, pose_after, trace) with trace[t] = (x, y, h, read colour) before update t."""
    n = len(rule)
    b = dict(board)
    x, y, h = pose
    trace = []
    for _ in range(steps):
        c = b.get((x, y), 0)
        trace.append((x, y, h, c))
        h = (h + turn_of(rule, c)) & 3
        c2 = (c + 1) % n
        if c2:
            b[(x, y)] = c2
        else:
            b.pop((x, y), None)
        x += DIRS[h][0]
        y += DIRS[h][1]
    return b, (x, y, h), trace


def plan_from_board(rule, board, pose, P):
    """First period from `pose`: offsets r[i] (relative to the start cell), declared read colours w[i], headings,
    end pose and drift. The plan is a hypothesis until certified."""
    _, end, tr = run(rule, board, pose, P)
    a = (pose[0], pose[1])
    r = [(x - a[0], y - a[1]) for (x, y, _, _) in tr]
    w = [c for (_, _, _, c) in tr]
    hs = [h for (_, _, h, _) in tr]
    v = (end[0] - a[0], end[1] - a[1])
    return dict(a=a, h=pose[2], r=r, w=w, heads=hs, v=v, P=P, closes=(end[2] == pose[2]))


def solve_k(d, v):
    """Integer k with d == k * v (v != (0, 0)), or None."""
    if v[0] != 0:
        if d[0] % v[0]:
            return None
        k = d[0] // v[0]
    else:
        if v[1] == 0 or d[1] % v[1]:
            return None
        k = d[1] // v[1]
    return k if (k * v[0], k * v[1]) == tuple(d) else None


def on_footprint(z, plan):
    """All (k, i) with z == a + r[i] + k v, k >= 0."""
    a, v = plan["a"], plan["v"]
    out = []
    for i, ri in enumerate(plan["r"]):
        k = solve_k((z[0] - a[0] - ri[0], z[1] - a[1] - ri[1]), v)
        if k is not None and k >= 0:
            out.append((k, i))
    return out


def method_a(C0, D, plan):
    """Relative check against a reference board C0 already certified for `plan` at the same pose. Returns
    dict(ok, witness=(time offset k*P+i, k, i, cell) of the earliest differing read, ndiff)."""
    P = plan["P"]
    diff = [z for z in set(C0) | set(D) if C0.get(z, 0) != D.get(z, 0)]
    best = None
    for z in diff:
        for k, i in on_footprint(z, plan):
            t = k * P + i
            if best is None or t < best[0]:
                best = (t, k, i, z)
    return dict(ok=best is None, witness=best, ndiff=len(diff))


def _thresholds(plan):
    r, v = plan["r"], plan["v"]
    th = []
    for i, ri in enumerate(r):
        s_list = []
        for j, rj in enumerate(r):
            s = solve_k((rj[0] - ri[0], rj[1] - ri[1]), v)
            if s is not None and (s > 0 or (s == 0 and j < i)):
                s_list.append(s)
        th.append(sorted(s_list))
    return th


def method_b(rule, D, plan):
    """Direct all-future check that, from board D at the plan's pose, the ant follows the translated plan forever.
    Returns dict with colour-exact and position-only verdicts, earliest failures (t, k, i, cell, got, want),
    number of breakpoint evaluations, and the required non-zero initial cells on the footprint."""
    n, P, v, a = len(rule), plan["P"], plan["v"], plan["a"]
    if not plan["closes"] or v == (0, 0):
        return dict(ok_colour=False, ok_position=False, reason="plan does not close with non-zero drift")
    th = _thresholds(plan)
    # Index non-zero cells by the line invariant v_y*x - v_x*y (constant along every ray q + k v); a speed-up only:
    # the candidate cells for phase i are exactly those with the same invariant as q_i.
    by_line = {}
    for z, c in D.items():
        if c:
            by_line.setdefault(v[1] * z[0] - v[0] * z[1], []).append(z)
    evals = 0
    first_c = first_p = None
    for i, ri in enumerate(plan["r"]):
        qi = (a[0] + ri[0], a[1] + ri[1])
        hits = []
        for z in by_line.get(v[1] * qi[0] - v[0] * qi[1], []):
            k = solve_k((z[0] - qi[0], z[1] - qi[1]), v)
            if k is not None and k >= 0:
                hits.append(k)
        bps = sorted({0} | set(th[i]) | set(hits) | {k + 1 for k in hits})
        for k in bps:
            evals += 1
            N = sum(1 for s in th[i] if s <= k)
            cell = (qi[0] + k * v[0], qi[1] + k * v[1])
            got = (D.get(cell, 0) + N) % n
            want = plan["w"][i]
            t = k * P + i
            if got != want and (first_c is None or t < first_c[0]):
                first_c = (t, k, i, cell, got, want)
            if turn_of(rule, got) != turn_of(rule, want) and (first_p is None or t < first_p[0]):
                first_p = (t, k, i, cell, got, want)
    return dict(ok_colour=first_c is None, ok_position=first_p is None, first_colour=first_c, first_position=first_p,
                evals=evals)


def required_initial(rule, plan):
    """Initial colours the plan forces on its footprint (Jillhewar / Ke K_182 analogue): {cell: colour != 0}.
    Returns (required, consistent, finite) where `finite` is False if some phase needs a non-zero colour on its
    whole tail (no finite-support realisation)."""
    n, P, v, a = len(rule), plan["P"], plan["v"], plan["a"]
    th = _thresholds(plan)
    first = {}  # cell -> (t, needed initial)
    consistent, finite = True, True
    visits = {}
    kmax = max((max(t) for t in th if t), default=0) + 1  # every term is constant for k >= kmax
    for i, ri in enumerate(plan["r"]):
        for k in range(kmax + 1):
            N = sum(1 for s in th[i] if s <= k)
            need = (plan["w"][i] - N) % n
            cell = (a[0] + ri[0] + k * v[0], a[1] + ri[1] + k * v[1])
            visits.setdefault(cell, []).append((k * P + i, N, need))
            if k == kmax and need != 0:
                finite = False
    req = {}
    for cell, vs in visits.items():
        needs = {need for (_, _, need) in vs}
        if len(needs) > 1:
            consistent = False
        need = min(vs)[2]
        if need:
            req[cell] = need
    return req, consistent, finite
