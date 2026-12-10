"""Method B oracle test, amendment A2 (registered in NOTEBOOK.md, commit b1d8583): A1's boards, brute-force horizon
from the board's extent along the drift instead of Method B's breakpoints.

usage (repo root): uv run --frozen python experiments/active/2026-12-highway-exact-footprint/scripts/oracle_method_b_a2.py A1_JSON OUT_JSON
Stdlib only. Rebuilds the 1,116 A1 boards (same CSV selection, seed, debris generator and order), checks them against the
committed A1 rows (H0), reruns brute force for H_ext = (k_ext + 40) P updates (H1) and checks H_ext >= the A1 horizon (H2).
k_ext uses only the board, the plan's offsets and the drift; it does not call hwy._thresholds or Method B.
Exit status 1 on any failed prediction.
"""
import json
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hwy  # noqa: E402
from oracle_method_b import add_debris, norm  # noqa: E402
from oracle_method_b_a1 import PER_RULE, SEED, certified_rules  # noqa: E402

MARGIN = 40


def cdiv(a, b):
    return -(-a // b)


def k_ext(D, plan):
    a, v = plan["a"], plan["v"]
    vv = v[0] * v[0] + v[1] * v[1]
    rho = [ri[0] * v[0] + ri[1] * v[1] for ri in plan["r"]]
    lo, hi = min(rho), max(rho)
    proj = [(z[0] - a[0]) * v[0] + (z[1] - a[1]) * v[1] for z, c in D.items() if c]
    board = max(0, cdiv(max(proj) - lo, vv)) if proj else 0
    return board + cdiv(hi - lo, vv)


def brute_h(rule, D, plan, H):
    """As oracle_method_b.brute, but for a given horizon H."""
    P = plan["P"]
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
    return fc, fp


def main():
    a1 = json.loads(Path(sys.argv[1]).read_text())["rows"]
    out = Path(sys.argv[2])
    rng = random.Random(SEED)
    rows, h0_fail, h1_fail, h2_fail = [], [], [], []
    n = 0
    for rule, (t, P, v) in certified_rules():
        C, pose, _ = hwy.run(rule, {}, (0, 0, 0), t)
        plan = hwy.plan_from_board(rule, C, pose, P)
        if not plan["closes"] or plan["v"] != v:
            h0_fail.append(dict(rule=rule, reason="plan does not close as in A1"))
            continue
        req, consistent, finite = hwy.required_initial(rule, plan)
        R = dict(req) if (consistent and finite) else None
        boards = [("C", C, [])] + ([("R", R, [])] if R is not None else [])
        for j in range(PER_RULE):
            base_kind = "R" if (R is not None and j % 2 == 1) else "C"
            D, placed = add_debris(rng, rule, R if base_kind == "R" else C, plan)
            boards.append((base_kind + "+debris", D, placed))
        for idx, (kind, D, placed) in enumerate(boards):
            ref = a1[n] if n < len(a1) else None
            n += 1
            same_board = (ref is not None and ref["rule"] == rule and ref["board"] == idx and ref["kind"] == kind
                          and json.loads(json.dumps(placed)) == ref["debris"])
            if not same_board:
                h0_fail.append(dict(rule=rule, board=idx, kind=kind))
                continue
            ke = k_ext(D, plan)
            H = (ke + MARGIN) * P
            fc, fp = brute_h(rule, D, plan, H)
            want = dict(ok_colour=fc is None, ok_position=fp is None, first_colour=norm(fc), first_position=norm(fp))
            agree_b = want == ref["method_b"]
            same_as_a1 = want == ref["brute"]
            h2 = H >= ref["horizon"]
            row = dict(rule=rule, board=idx, kind=kind, k_ext=ke, H_ext=H, H_a1=ref["horizon"], agree_method_b=agree_b,
                       same_as_a1_brute=same_as_a1, H2=h2)
            rows.append(row)
            if not (agree_b and same_as_a1):
                h1_fail.append(dict(row, brute_ext=want, method_b=ref["method_b"], brute_a1=ref["brute"]))
            if not h2:
                h2_fail.append(row)
    if n != len(a1):
        h0_fail.append(dict(reason=f"board count {n} != A1 rows {len(a1)}"))
    summary = dict(seed=SEED, margin=MARGIN, boards=len(rows), a1_rows=len(a1), H0_boards_reproduce_a1=not h0_fail,
                   n_h0_fail=len(h0_fail), H1_zero_disagreements=(not h0_fail and not h1_fail), n_h1_fail=len(h1_fail),
                   H2_horizon_not_shorter=not h2_fail, n_h2_fail=len(h2_fail),
                   max_H_ext=max((r["H_ext"] for r in rows), default=0),
                   max_H_a1=max((r["H_a1"] for r in rows), default=0),
                   min_ratio_H_ext_over_H_a1=min((r["H_ext"] / r["H_a1"] for r in rows), default=None))
    out.write_text(json.dumps(dict(summary=summary, h0_fail=h0_fail[:20], h1_fail=h1_fail[:20], h2_fail=h2_fail[:20],
                                   rows=rows), indent=1) + "\n")
    print(json.dumps(summary, indent=1))
    sys.exit(0 if (not h0_fail and not h1_fail and not h2_fail) else 1)


if __name__ == "__main__":
    main()
