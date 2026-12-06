"""Stages 2-3: controls C0-C3 at the common checkpoint t* (registered in ../README.md, registration 55f37e5).

usage (repo root): uv run --frozen python experiments/active/2026-12-highway-exact-footprint/scripts/controls.py TRACE_BIN OUT_JSON
Reads t* from the committed results/anchor.json. Every edit is a single-cell flip c -> (c+1) mod n of C0.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(HERE))
import hwy  # noqa: E402
from anchor import HEAD, KE_SEED, phi, load_decide, rust_trace  # noqa: E402

RULE, P, V = "RL", 104, (2, -2)
H_REPLAY = 10  # registered replay horizon (periods)


def decider_on(decide, binary, board, pose):
    rust_trace(binary, RULE, board, pose, 0, dumps=[0], P=P)
    r = decide.decide(decide.load(EXP / "scratch" / "dumps" / "dump_0.txt"), P, V)
    return dict(ok=r["ok"], clause=r.get("clause", ""), detail=r.get("detail", ""), W=r.get("W"), oracle=r["oracle"])


def first_diff(t0, t1):
    for t, (a, b) in enumerate(zip(t0, t1)):
        if tuple(a) != tuple(b):
            return t, list(a), list(b)
    return None


def main():
    binary, out_json = sys.argv[1], Path(sys.argv[2])
    anchor = json.loads((EXP / "results" / "anchor.json").read_text())
    t_star = anchor["A4_decider"]["t_star"]
    W = anchor["A4_decider"]["rows"][[r["t"] for r in anchor["A4_decider"]["rows"]].index(t_star)]["W"]
    seed = {phi(p): 1 for p in KE_SEED}
    C0, pose, _ = hwy.run(RULE, seed, (0, 0, HEAD["E"]), t_star)
    plan = hwy.plan_from_board(RULE, C0, pose, P)
    assert plan["v"] == V and plan["closes"]
    a = plan["a"]
    decide = load_decide()
    res = dict(t_star=t_star, pose=list(pose), W=W, H_replay_periods=H_REPLAY)
    b0 = hwy.method_b(RULE, C0, plan)
    res["C0_reference_certified"] = dict(decider=decider_on(decide, binary, C0, pose), method_b=b0["ok_colour"])

    def flip(z):
        D = dict(C0)
        c = (C0.get(z, 0) + 1) % len(RULE)
        if c:
            D[z] = c
        else:
            D.pop(z, None)
        return D

    # Frozen edit selections.
    z_c1 = (a[0] - 50 * V[0], a[1] - 50 * V[1])
    z_c2 = (a[0] + plan["r"][0][0] + 50 * V[0], a[1] + plan["r"][0][1] + 50 * V[1])
    x0, x1, y0, y1 = W
    cand = []
    for x in range(x0 + 20 * V[0], x1 + 20 * V[0] + 1):
        for y in range(y0 + 20 * V[1], y1 + 20 * V[1] + 1):
            z = (x, y)
            if not (x0 <= x <= x1 and y0 <= y <= y1) and not hwy.on_footprint(z, plan) and C0.get(z, 0) == 0:
                cand.append(z)
    z_c3 = min(cand) if cand else None
    res["C3_candidates"] = len(cand)

    cases = [("C0", None), ("C1", z_c1), ("C2", z_c2), ("C3", z_c3)]
    for name, z in cases:
        if name == "C3" and z is None:
            res[name] = dict(ok=False, reason="empty candidate set")
            continue
        D = C0 if z is None else flip(z)
        dec = decider_on(decide, binary, D, pose)
        ma = hwy.method_a(C0, D, plan)
        mb = hwy.method_b(RULE, D, plan)
        a_w = ma["witness"]
        b_w = mb["first_colour"]
        agree = (ma["ok"] == mb["ok_colour"]) and (a_w is None or (b_w is not None and a_w[0] == b_w[0] and a_w[3] == b_w[3]))
        row = dict(edit=list(z) if z else None, footprint_hits=hwy.on_footprint(z, plan) if z else [],
                   decider=dec, method_a=dict(ok=ma["ok"], witness=a_w), method_b=dict(ok_colour=mb["ok_colour"],
                   ok_position=mb["ok_position"], first=b_w, evals=mb["evals"]), a_b_agree=agree)
        if name in ("C1", "C3"):
            n_rep = 30 * P
        elif name == "C2":
            n_rep = ((a_w[0] if a_w else 50 * P) + 2 * P)
        else:
            n_rep = 0
        if n_rep:
            tr0, _ = rust_trace(binary, RULE, C0, pose, n_rep)
            tr1, _ = rust_trace(binary, RULE, D, pose, n_rep)
            fd = first_diff(tr0, tr1)
            row["oracle"] = dict(replay_updates=n_rep, first_diff=fd,
                                 identical_within_H=fd is None or fd[0] >= H_REPLAY * P)
        if name == "C0":
            row["ok"] = dec["ok"] and ma["ok"] and mb["ok_colour"] and agree
        elif name == "C1":
            row["ok"] = dec["ok"] and ma["ok"] and mb["ok_colour"] and agree and row["oracle"]["first_diff"] is None
        elif name == "C2":
            kw = a_w[1] if a_w else None
            row["ok"] = (not dec["ok"] and dec["clause"] == "d" and not ma["ok"] and not mb["ok_colour"] and agree
                         and 40 <= kw <= 50 and row["oracle"]["identical_within_H"]
                         and row["oracle"]["first_diff"] is not None and row["oracle"]["first_diff"][0] == a_w[0])
        else:
            row["ok"] = (not dec["ok"] and dec["clause"] == "d" and ma["ok"] and mb["ok_colour"] and agree
                         and row["oracle"]["first_diff"] is None)
        res[name] = row
    res["controls_pass"] = all(res[c]["ok"] for c in ["C0", "C1", "C2", "C3"]) and res["C0_reference_certified"]["decider"]["ok"] \
        and res["C0_reference_certified"]["method_b"]
    res["improvement_shown_C3"] = res["C3"]["ok"]
    out_json.write_text(json.dumps(res, indent=1, default=list) + "\n")
    for c in ["C0", "C1", "C2", "C3"]:
        r = res[c]
        print(c, "ok=" + str(r["ok"]), "edit=" + str(r.get("edit")), "decider=" + str(r.get("decider", {}).get("ok")),
              r.get("decider", {}).get("clause", ""), "A=" + str(r.get("method_a", {}).get("ok")),
              "B=" + str(r.get("method_b", {}).get("ok_colour")), "witness=" + str(r.get("method_a", {}).get("witness")),
              "oracle_first_diff=" + str(r.get("oracle", {}).get("first_diff")))
    print("controls_pass", res["controls_pass"], "improvement_shown_C3", res["improvement_shown_C3"])
    return 0 if res["controls_pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
