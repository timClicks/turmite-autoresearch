"""Stage 4: the single archival transfer case, RRLLRRLLLRLR (P = 118, v = (1, -1)), registered in ../README.md (55f37e5).

usage (repo root): uv run --frozen python experiments/active/2026-12-highway-exact-footprint/scripts/transfer.py DUMPDIR OUT_JSON
DUMPDIR holds dump_38953574.txt (K = 3, candidate) and dump_38965020.txt (K = 100, positive comparison) written by the
unchanged examples/highway_decider_dump.rs (grid 8192).
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hwy  # noqa: E402
from anchor import load_decide  # noqa: E402

RULE, P, V, ONSET = "RRLLRRLLLRLR", 118, (1, -1), 38953220
T3, T100 = ONSET + 3 * P, ONSET + 100 * P
STRIP = (-49, -215)


def main():
    dd, out_json = Path(sys.argv[1]), Path(sys.argv[2])
    decide = load_decide()
    d3, d100 = decide.load(dd / f"dump_{T3}.txt"), decide.load(dd / f"dump_{T100}.txt")
    res = dict(rule=RULE, P=P, v=list(V), onset=ONSET, t3=T3, t100=T100, n3=len(d3["cells"]), n100=len(d100["cells"]))
    # T0: archived rows reproduced.
    r3, r100 = decide.decide(d3, P, V), decide.decide(d100, P, V)
    res["T0"] = dict(K3=dict(ok=r3["ok"], clause=r3.get("clause"), detail=r3.get("detail"), oracle=r3["oracle"], W=r3["W"]),
                     K100=dict(ok=r100["ok"], clause=r100.get("clause"), oracle=r100["oracle"], W=r100["W"]))
    res["T0"]["ok"] = (not r3["ok"] and r3.get("clause") == "d" and r3.get("detail") == "strip cell (-49, -215) = 1"
                       and r3["oracle"] and r100["ok"] and r100["oracle"])
    # T1: reference plan from the K = 100 board.
    C100, pose100 = d100["cells"], d100["ant"]
    plan100 = hwy.plan_from_board(RULE, C100, pose100, P)
    b100 = hwy.method_b(RULE, C100, plan100)
    res["T1"] = dict(plan_closes=plan100["closes"], drift=list(plan100["v"]), method_b_colour=b100["ok_colour"],
                     method_b_position=b100["ok_position"], first=b100["first_colour"], evals=b100["evals"],
                     decider=r100["ok"])
    res["T1"]["ok"] = plan100["closes"] and plan100["v"] == V and b100["ok_colour"] and r100["ok"]
    # T2: candidate K = 3 with the K = 100 plan moved back 97 periods.
    C3, pose3 = d3["cells"], d3["ant"]
    exp_pose = (pose100[0] - 97 * V[0], pose100[1] - 97 * V[1], pose100[2])
    plan3 = dict(plan100, a=(pose3[0], pose3[1]), h=pose3[2])
    own3 = hwy.plan_from_board(RULE, C3, pose3, P)
    b3 = hwy.method_b(RULE, C3, plan3)
    hits = hwy.on_footprint(STRIP, plan3)
    res["T2"] = dict(pose3=list(pose3), expected_pose=list(exp_pose), pose_ok=tuple(pose3) == exp_pose,
                     own_first_period_equals_plan=(own3["r"] == plan100["r"] and own3["w"] == plan100["w"]),
                     method_b_colour=b3["ok_colour"], method_b_position=b3["ok_position"], first_colour=b3["first_colour"],
                     first_position=b3["first_position"], evals=b3["evals"], strip_cell=list(STRIP),
                     strip_cell_colour=C3.get(STRIP, 0), strip_cell_footprint_hits=hits)
    res["T2"]["verdict"] = ("certified; strip cell off the footprint (unrelated cell inside the bounding strip)"
                            if b3["ok_colour"] and not hits else
                            ("witness: true obstruction" if not b3["ok_colour"] else "certified although strip cell on footprint"))
    # Position-aware label (added 2026-12-07, registered b1d8583); "verdict" above is chosen from colour-exact only.
    res["T2"]["verdict_position_aware"] = (
        ("certified; strip cell off the footprint (unrelated cell inside the bounding strip)" if not hits else
         "certified although strip cell on footprint") if b3["ok_colour"] else
        ("colour word refused; motion certified (position-only)" if b3["ok_position"] else
         "witness: true obstruction (motion refused)"))
    res["T2"]["prediction_held"] = tuple(pose3) == exp_pose and b3["ok_colour"] and not hits
    # T-oracle: Python ant from K = 3 for 97 periods reproduces the K = 100 dump exactly.
    after, pose_after, _ = hwy.run(RULE, C3, pose3, 97 * P)
    res["T_oracle"] = dict(pose_equal=tuple(pose_after) == tuple(pose100), cells_equal=after == C100)
    res["T_oracle"]["ok"] = res["T_oracle"]["pose_equal"] and res["T_oracle"]["cells_equal"]
    out_json.write_text(json.dumps(res, indent=1, default=list) + "\n")
    for k in ["T0", "T1", "T2", "T_oracle"]:
        print(k, {kk: vv for kk, vv in res[k].items() if kk not in ("W",)})
    return 0 if (res["T0"]["ok"] and res["T1"]["ok"] and res["T_oracle"]["ok"]) else 1


if __name__ == "__main__":
    sys.exit(main())
