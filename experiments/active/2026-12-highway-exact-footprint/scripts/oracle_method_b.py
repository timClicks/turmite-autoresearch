"""Seeded oracle test for Method B's position-only and n > 2 paths (registered in NOTEBOOK.md, commit a609987).

usage (repo root): uv run --frozen python experiments/active/2026-12-highway-exact-footprint/scripts/oracle_method_b.py OUT_JSON
Stdlib only. Compares hwy.method_b against brute-force hwy.run on random multicolour rules with turn-sharing letters,
random closing plans, planted required boards, and debris on and off the footprint. Exit status 1 on any disagreement
or failed registered prediction.
"""
import json
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hwy  # noqa: E402

SEED, CASES = 20261206, 400


def draw_rule(rng):
    while True:
        n = rng.choice([3, 4, 5])
        rule = "".join(rng.choice("LR") for _ in range(n))
        if "L" in rule and "R" in rule:
            return rule


def draw_plan(rng, rule):
    n = len(rule)
    while True:
        B = {}
        for x in range(-6, 7):
            for y in range(-6, 7):
                if rng.random() < 0.3:
                    B[(x, y)] = rng.randrange(1, n)
        h, P = rng.randrange(4), rng.randint(8, 40)
        plan = hwy.plan_from_board(rule, B, (0, 0, h), P)
        if plan["closes"] and plan["v"] != (0, 0):
            return B, plan


def add_debris(rng, rule, base, plan):
    n, a, v = len(rule), plan["a"], plan["v"]
    D = dict(base)
    m = rng.randint(1, 6)
    placed = []
    for j in range(m):
        if j % 2 == 0:  # on the footprint
            i, k = rng.randrange(plan["P"]), rng.randint(0, 12)
            z = (a[0] + plan["r"][i][0] + k * v[0], a[1] + plan["r"][i][1] + k * v[1])
        else:  # off the footprint (rejection sample in a box around the start)
            while True:
                z = (rng.randint(-30, 30), rng.randint(-30, 30))
                if not hwy.on_footprint(z, plan):
                    break
        D[z] = rng.randrange(1, n)
        placed.append((list(z), bool(hwy.on_footprint(z, plan))))
    return D, placed


def k_breakpoint(D, plan):
    th = hwy._thresholds(plan)
    kmax = max((max(t) for t in th if t), default=0)
    for z, c in D.items():
        if c:
            for k, _ in hwy.on_footprint(z, plan):
                kmax = max(kmax, k + 1)
    return kmax


def brute(rule, D, plan):
    P = plan["P"]
    H = (k_breakpoint(D, plan) + 3) * P
    pose = (plan["a"][0], plan["a"][1], plan["h"])
    _, _, tr = hwy.run(rule, D, pose, H)
    fc = fp = None
    for t, (x, y, _, c) in enumerate(tr):
        k, i = divmod(t, P)
        want = plan["w"][i]
        if fc is None and c != want:
            fc = (t, k, i, (x, y), c, want)
        if hwy.turn_of(rule, c) != hwy.turn_of(rule, want):
            fp = (t, k, i, (x, y), c, want)
            break
    return fc, fp, H


def norm(f):
    return None if f is None else [f[0], f[1], f[2], list(f[3]), f[4], f[5]]


def main():
    out = Path(sys.argv[1])
    rng = random.Random(SEED)
    rows, disagreements, p2_fail = [], [], []
    classes = {"both_ok": 0, "colour_refused_position_ok": 0, "both_refused": 0, "position_refused_colour_ok": 0}
    rules_seen = set()
    for case in range(CASES):
        rule = draw_rule(rng)
        rules_seen.add(rule)
        B, plan = draw_plan(rng, rule)
        req, consistent, finite = hwy.required_initial(rule, plan)
        boards = []
        if consistent and finite:
            boards.append(("required", dict(req), []))
        base = dict(req) if (consistent and finite) else B
        D, placed = add_debris(rng, rule, base, plan)
        boards.append(("required+debris" if (consistent and finite) else "B+debris", D, placed))
        for kind, D, placed in boards:
            mb = hwy.method_b(rule, D, plan)
            fc, fp, H = brute(rule, D, plan)
            got = dict(ok_colour=mb["ok_colour"], ok_position=mb["ok_position"],
                       first_colour=norm(mb["first_colour"]), first_position=norm(mb["first_position"]))
            want = dict(ok_colour=fc is None, ok_position=fp is None, first_colour=norm(fc), first_position=norm(fp))
            agree = got == want
            key = ("both_ok" if got["ok_colour"] and got["ok_position"] else
                   "colour_refused_position_ok" if got["ok_position"] else
                   "position_refused_colour_ok" if got["ok_colour"] else "both_refused")
            classes[key] += 1
            row = dict(case=case, rule=rule, P=plan["P"], v=list(plan["v"]), kind=kind, horizon=H, evals=mb["evals"],
                       debris=placed, method_b=got, brute=want, agree=agree)
            rows.append(row)
            if not agree:
                disagreements.append(row)
            if kind == "required" and not mb["ok_colour"]:
                p2_fail.append(row)
    n_required = sum(1 for r in rows if r["kind"] == "required")
    p3 = all(classes[k] > 0 for k in ("both_ok", "colour_refused_position_ok", "both_refused"))
    summary = dict(seed=SEED, cases=CASES, boards=len(rows), required_boards=n_required, distinct_rules=len(rules_seen),
                   classes=classes, P1_zero_disagreements=not disagreements, n_disagreements=len(disagreements),
                   P2_required_certified=not p2_fail, n_p2_fail=len(p2_fail), P3_coverage=p3,
                   max_horizon=max(r["horizon"] for r in rows))
    out.write_text(json.dumps(dict(summary=summary, disagreements=disagreements[:20], p2_fail=p2_fail[:20],
                                   rows=rows), indent=1) + "\n")
    print(json.dumps(summary, indent=1))
    sys.exit(0 if (not disagreements and not p2_fail and p3) else 1)


if __name__ == "__main__":
    main()
