"""Method B oracle check N8 (review round 3; registered in NOTEBOOK.md, commit 9ffda72): archived certified highways
with n = 8..12 (stratum S) and the archival n = 12 transfer boards (stratum T), brute force with A2's extent horizon.

usage (repo root): uv run --frozen python experiments/active/2026-12-highway-exact-footprint/scripts/oracle_method_b_n8.py TDUMPS_DIR OUT_JSON
Stdlib only. Exit status 1 if N1, N2 or N3 fails (verdict "fail"); 3 if N1 and N2 hold but stratum T was not run
(dump missing or hash differs; verdict "uninformative_T", as registered); 0 on "pass". Wall time is not written to the
JSON (review round 4 of PR #46, Minor 2), so reruns can be compared with cmp; run_n8.sh logs start and end times.
"""
import csv
import hashlib
import json
import random
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hwy  # noqa: E402
from oracle_method_b import add_debris, norm  # noqa: E402
from oracle_method_b_a1 import CSV, PER_RULE, T_MAX  # noqa: E402
from oracle_method_b_a2 import MARGIN, brute_h, k_ext  # noqa: E402

SEED, PER_N, NS = 20261208, 6, range(8, 13)
T_RULE, T_P, T_V, T_ONSET = "RRLLRRLLLRLR", 118, (1, -1), 38953220
T3, T100 = T_ONSET + 3 * T_P, T_ONSET + 100 * T_P
T_SHA = {f"dump_{T3}.txt": "ad39b3b99c552250dc76b21e546ce4786dc1388e45ec49758d1609bcd768f885",
         f"dump_{T100}.txt": "4213ce00e7538887b6ece986d2f7be6ff9ddae3cc682f35b1726051caa6ae47e"}
T2_FIRST = [1982, 16, 94, [-66, -198], 1, 0]


def eligible():
    best = {}
    with open(CSV, newline="") as f:
        for row in csv.DictReader(f):
            if not row["t"] or not row["P"]:
                continue
            n, t = int(row["n"]), int(row["t"])
            if 8 <= n <= 12 and row["ok"] == "True" and row["oracle"] == "True" and t <= T_MAX:
                if row["rule"] not in best or t < best[row["rule"]][0]:
                    best[row["rule"]] = (t, int(row["P"]), (int(row["dx"]), int(row["dy"])))
    return best


def select(best):
    pools, chosen = {}, []
    for n in NS:
        pool = sorted(r for r in best if len(r) == n)
        pools[n] = len(pool)
        chosen += sorted(random.Random(SEED + n).sample(pool, min(PER_N, len(pool))))
    return pools, sorted(chosen)


def compare(rule, D, plan):
    mb = hwy.method_b(rule, D, plan)
    H = (k_ext(D, plan) + MARGIN) * plan["P"]
    fc, fp = brute_h(rule, D, plan, H)
    got = dict(ok_colour=mb["ok_colour"], ok_position=mb["ok_position"],
               first_colour=norm(mb["first_colour"]), first_position=norm(mb["first_position"]))
    want = dict(ok_colour=fc is None, ok_position=fp is None, first_colour=norm(fc), first_position=norm(fp))
    return got, want, H


def cls(g):
    return ("both_ok" if g["ok_colour"] and g["ok_position"] else "colour_refused_position_ok" if g["ok_position"]
            else "position_refused_colour_ok" if g["ok_colour"] else "both_refused")


def main():
    tdir, out = Path(sys.argv[1]), Path(sys.argv[2])
    t0 = time.time()
    rows, dis, n2_fail, skipped = [], [], [], []
    classes = {k: 0 for k in ("both_ok", "colour_refused_position_ok", "both_refused", "position_refused_colour_ok")}
    by_n, plans = {}, {}

    def record(stratum, n, rule, idx, kind, D, plan, ref_board):
        got, want, H = compare(rule, D, plan)
        agree = got == want
        c = cls(got)
        classes[c] += 1
        s = by_n.setdefault(f"{stratum}{n}", {"rules": set(), "boards": 0, "disagreements": 0,
                                              **{k: 0 for k in classes}})
        s["rules"].add(rule)
        s["boards"] += 1
        s[c] += 1
        s["disagreements"] += not agree
        row = [stratum, rule, idx, kind, H, int(got["ok_colour"]), int(got["ok_position"]), int(agree)]
        rows.append(row)
        if not agree:
            dis.append(dict(stratum=stratum, rule=rule, board=idx, kind=kind, H=H, method_b=got, brute=want))
        if ref_board and not got["ok_colour"]:
            n2_fail.append(dict(stratum=stratum, rule=rule, board=idx, kind=kind, method_b=got))
        return got, want

    # Stratum S.
    rng = random.Random(SEED)
    best = eligible()
    pools, chosen = select(best)
    for rule in chosen:
        t, P, v = best[rule]
        C, pose, _ = hwy.run(rule, {}, (0, 0, 0), t)
        plan = hwy.plan_from_board(rule, C, pose, P)
        if not plan["closes"] or plan["v"] != v:
            skipped.append(dict(rule=rule, t=t, P=P, v=list(v), plan_v=list(plan["v"]), closes=plan["closes"]))
            continue
        req, consistent, finite = hwy.required_initial(rule, plan)
        R = dict(req) if (consistent and finite) else None
        plans[rule] = dict(n=len(rule), t=t, P=P, v=list(v), colours_read=len(set(plan["w"])), R_built=R is not None)
        boards = [("C", C)] + ([("R", R)] if R is not None else [])
        for j in range(PER_RULE):
            base_kind = "R" if (R is not None and j % 2 == 1) else "C"
            D, _ = add_debris(rng, rule, R if base_kind == "R" else C, plan)
            boards.append((base_kind + "+debris", D))
        for idx, (kind, D) in enumerate(boards):
            record("S", len(rule), rule, idx, kind, D, plan, kind in ("C", "R"))

    # Stratum T.
    t_info = dict(run=False)
    shas = {k: (hashlib.sha256((tdir / k).read_bytes()).hexdigest() if (tdir / k).exists() else None) for k in T_SHA}
    t_info["dump_sha_ok"] = shas == T_SHA
    n3 = None
    if t_info["dump_sha_ok"]:
        from anchor import load_decide
        decide = load_decide()
        d3, d100 = decide.load(tdir / f"dump_{T3}.txt"), decide.load(tdir / f"dump_{T100}.txt")
        C100, pose100 = d100["cells"], d100["ant"]
        plan100 = hwy.plan_from_board(T_RULE, C100, pose100, T_P)
        C3, pose3 = d3["cells"], d3["ant"]
        plan3 = dict(plan100, a=(pose3[0], pose3[1]), h=pose3[2])
        req, consistent, finite = hwy.required_initial(T_RULE, plan100)
        R = dict(req) if (consistent and finite) else None
        t_info.update(run=True, plan_closes=plan100["closes"], drift=list(plan100["v"]),
                      colours_read=len(set(plan100["w"])), R_built=R is not None)
        record("T", 12, T_RULE, 0, "K100", C100, plan100, True)
        g3, w3 = record("T", 12, T_RULE, 1, "K3", C3, plan3, False)
        n3 = (not g3["ok_colour"] and g3["ok_position"] and g3["first_colour"] == T2_FIRST and g3 == w3)
        t_info["K3"] = dict(method_b=g3, brute=w3)
        idx = 2
        if R is not None:
            record("T", 12, T_RULE, idx, "R", R, plan100, True)
            idx += 1
        trng = random.Random(SEED + 100)
        for _ in range(PER_RULE):
            D, _ = add_debris(trng, T_RULE, C100, plan100)
            record("T", 12, T_RULE, idx, "K100+debris", D, plan100, False)
            idx += 1

    for s in by_n.values():
        s["rules"] = len(s["rules"])
    rules_tested = {n: sum(1 for r, p in plans.items() if p["n"] == n) for n in NS}
    uninformative_n = [n for n in NS if rules_tested[n] < 3]
    n1, n2 = not dis, not n2_fail
    summary = dict(seed=SEED, per_n=PER_N, margin=MARGIN, pools=pools, selected=chosen, skipped=skipped,
                   rules_tested_by_n=rules_tested, uninformative_n=uninformative_n, boards=len(rows),
                   boards_S=sum(r[0] == "S" for r in rows), boards_T=sum(r[0] == "T" for r in rows), classes=classes,
                   N1_zero_disagreements=n1, n_disagreements=len(dis), N2_reference_boards_certified=n2,
                   n_n2_fail=len(n2_fail), N3_K3_reproduced_and_agrees=n3,
                   N4_coverage_S=any(r[0] == "S" and r[5] == 0 and r[6] == 1 for r in rows),
                   N4_no_colour_ok_position_refused=classes["position_refused_colour_ok"] == 0,
                   max_H_ext=max((r[4] for r in rows), default=0), by_stratum_n=by_n, plans=plans, T=t_info)
    # Three-valued verdict (review round 4, Should-fix 3): T not run is "uninformative", as registered, not "fail".
    if not (n1 and n2) or n3 is False:
        verdict, status = "fail", 1
    elif n3 is None:
        verdict, status = "uninformative_T", 3
    else:
        verdict, status = "pass", 0
    summary["verdict"] = verdict
    out.write_text(json.dumps(dict(summary=summary, disagreements=dis[:20], n2_fail=n2_fail[:20],
                                   row_fields=["stratum", "rule", "board", "kind", "H_ext", "ok_colour", "ok_position",
                                               "agree"],
                                   rows=rows), separators=(",", ":")) + "\n")
    print(json.dumps({k: v for k, v in summary.items() if k not in ("plans", "by_stratum_n")}, indent=1))
    print("by_stratum_n", json.dumps(by_n))
    print(f"wall_seconds {time.time() - t0:.1f}", file=sys.stderr)
    sys.exit(status)


if __name__ == "__main__":
    main()
