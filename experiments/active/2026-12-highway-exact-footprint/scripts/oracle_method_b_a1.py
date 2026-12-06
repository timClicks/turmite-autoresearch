"""Method B oracle test, amendment A1 (registered in NOTEBOOK.md, commit 2d290ef): plans from certified highways.

usage (repo root): uv run --frozen python experiments/active/2026-12-highway-exact-footprint/scripts/oracle_method_b_a1.py OUT_JSON
Stdlib only. Rules and times come from the archived decide_all.csv. Exit status 1 on any disagreement or failed
registered prediction.
"""
import csv
import json
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hwy  # noqa: E402
from oracle_method_b import add_debris, brute, norm  # noqa: E402

SEED, PER_RULE, T_MAX = 20261206, 60, 300000
CSV = HERE.parents[3] / "experiments" / "archive" / "2026-10-highway-decider" / "results" / "decide_all.csv"


def certified_rules():
    best = {}
    with open(CSV, newline="") as f:
        for row in csv.DictReader(f):
            if not row["t"] or not row["P"]:  # rows without a time (e.g. no onset found) cannot be certified
                continue
            n, t = int(row["n"]), int(row["t"])
            if 3 <= n <= 7 and row["ok"] == "True" and row["oracle"] == "True" and t <= T_MAX:
                if row["rule"] not in best or t < best[row["rule"]][0]:
                    best[row["rule"]] = (t, int(row["P"]), (int(row["dx"]), int(row["dy"])))
    return sorted(best.items())


def main():
    out = Path(sys.argv[1])
    rng = random.Random(SEED)
    rows, skipped, disagreements, p2_fail = [], [], [], []
    classes = {"both_ok": 0, "colour_refused_position_ok": 0, "both_refused": 0, "position_refused_colour_ok": 0}
    rules = certified_rules()
    for rule, (t, P, v) in rules:
        C, pose, _ = hwy.run(rule, {}, (0, 0, 0), t)
        plan = hwy.plan_from_board(rule, C, pose, P)
        if not plan["closes"] or plan["v"] != v:
            skipped.append(dict(rule=rule, t=t, P=P, v=list(v), plan_v=list(plan["v"]), closes=plan["closes"]))
            continue
        req, consistent, finite = hwy.required_initial(rule, plan)
        R = dict(req) if (consistent and finite) else None
        boards = [("C", C, [])] + ([("R", R, [])] if R is not None else [])
        for j in range(PER_RULE):
            base_kind = "R" if (R is not None and j % 2 == 1) else "C"
            D, placed = add_debris(rng, rule, R if base_kind == "R" else C, plan)
            boards.append((base_kind + "+debris", D, placed))
        for idx, (kind, D, placed) in enumerate(boards):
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
            row = dict(rule=rule, t=t, P=P, v=list(v), board=idx, kind=kind, horizon=H, evals=mb["evals"],
                       R_built=R is not None, debris=placed, method_b=got, brute=want, agree=agree)
            rows.append(row)
            if not agree:
                disagreements.append(row)
            if kind in ("C", "R") and not mb["ok_colour"]:
                p2_fail.append(row)
    p3 = (all(classes[k] > 0 for k in ("both_ok", "colour_refused_position_ok", "both_refused"))
          and classes["position_refused_colour_ok"] == 0)
    by_rule = {}
    for r in rows:
        s = by_rule.setdefault(r["rule"], {"boards": 0, "colour_refused_position_ok": 0, "R_built": r["R_built"]})
        s["boards"] += 1
        s["colour_refused_position_ok"] += (not r["method_b"]["ok_colour"]) and r["method_b"]["ok_position"]
    summary = dict(seed=SEED, rules=len(rules), rules_tested=len(by_rule), skipped=skipped, boards=len(rows),
                   classes=classes, P1_zero_disagreements=not disagreements, n_disagreements=len(disagreements),
                   P2_reference_boards_certified=not p2_fail, n_p2_fail=len(p2_fail), P3_coverage=p3,
                   max_horizon=max(r["horizon"] for r in rows), by_rule=by_rule)
    out.write_text(json.dumps(dict(summary=summary, disagreements=disagreements[:20], p2_fail=p2_fail[:20],
                                   rows=rows), indent=1) + "\n")
    print(json.dumps(summary, indent=1))
    sys.exit(0 if (not disagreements and not p2_fail and p3) else 1)


if __name__ == "__main__":
    main()
