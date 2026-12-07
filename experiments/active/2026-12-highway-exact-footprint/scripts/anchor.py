"""Stage 1 (anchor): reproduce Hao Ke's four-cell port in the repository frame and certify it.

usage: uv run --frozen python scripts/anchor.py TRACE_BIN OUT_JSON
Registered checks A1-A5 in ../README.md (registration 55f37e5). Ke's data (v0.2.1 / artifact b3429c2,
four_cell_port/evidence/witness.json) are embedded below as comparison targets only and cross-checked against the
pinned witness.json fetched into ../scratch/.
"""
import hashlib
import importlib.util
import json
import os
import subprocess
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(HERE))
import hwy  # noqa: E402

DECIDE = ROOT / "experiments/archive/2026-10-highway-decider/scripts/decide.py"
WITNESS_URL = ("https://raw.githubusercontent.com/kehao95/langtons-ant-core/"
               "b3429c25c33519c14f58f0a7171a857092bbd4cc/four_cell_port/evidence/witness.json")
WITNESS_SHA = "440ef4aff3be11f8ecc315fc29fbf3e71ad96148a125c3e76237ede80f9b4556"

# Ke's frame (y up). Comparison targets only.
KE_SEED = [(0, -1), (1, 1), (1, 3), (2, 2)]
KE_END = ((5, 1), "E")
KE_B182 = [(0, -2), (0, 0), (0, 1), (0, 2), (0, 3), (1, -2), (1, -1), (1, 0), (1, 1), (2, 0), (2, 1), (2, 5), (3, 0),
           (3, 2), (4, -2), (4, -1), (4, 3), (4, 4), (4, 5), (4, 7), (5, -2), (5, 0), (5, 1), (5, 5), (5, 6), (5, 7),
           (6, -1), (6, 0), (6, 1), (6, 2), (6, 3), (6, 6), (7, 0), (7, 1), (7, 4), (7, 5)]
KE_WORD = ("LRLLRRRRLLRLLRRRRLLRRRRLLRLRRRRLRLLLLRRRRLRRLRRRRLLLLRLRRRRLRRRRLLLLRLRRRRLRLLRRLLLLRRLLRRRRLLRRLRLLRLLR")
KE_K182 = [(4, 3), (4, 4), (5, 1), (5, 5), (5, 6), (5, 7), (6, 1), (6, 2), (6, 3), (6, 6), (7, 1), (7, 4), (7, 5)]
KE_BLANK_ENTRY = 9977
KE_EVALS = 170
HEAD = {"N": 0, "E": 1, "S": 2, "W": 3}


def phi(p):
    """Registered convention map, Ke (y up) -> repository (y down)."""
    return (p[0], -p[1])


def witness_check():
    """Ke's pinned witness.json: $KE_WITNESS if set, else the scratch cache; fetched over the network only when neither
    exists and ANCHOR_OFFLINE is unset. Offline rerun: copy the pinned file (sha256 WITNESS_SHA) to
    ../scratch/ke_witness_b3429c2.json or point KE_WITNESS at it, and set ANCHOR_OFFLINE=1."""
    env = os.environ.get("KE_WITNESS")
    path = Path(env) if env else EXP / "scratch" / "ke_witness_b3429c2.json"
    if not path.exists():
        if env or os.environ.get("ANCHOR_OFFLINE"):
            return dict(sha256=None, sha_ok=False, embedded_equal=False, missing=str(path))
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(urllib.request.urlopen(WITNESS_URL, timeout=60).read())
    raw = path.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    # A wrong sha fails the gate before parsing, so any file (malformed, non-JSON, or another JSON) is recorded as
    # sha_ok false instead of crashing (review round 3 of PR #46, Minor 1).
    if sha != WITNESS_SHA:
        return dict(sha256=sha, sha_ok=False, embedded_equal=False)
    try:
        d = json.loads(raw)
        g = d["gate"]
        same = ([tuple(c) for c in d["seed"]] == KE_SEED
                and sorted(tuple(c) for c in g["black_after_182"]) == sorted(KE_B182)
                and tuple(g["head"]) == KE_END[0] and g["heading"] == KE_END[1] and d["reference"]["word"] == KE_WORD
                and sorted(tuple(c) for c in g["canonical_tail"]["minimal_seed"]) == sorted(KE_K182)
                and g["updates_before_tail"] == 182 and d["reference"]["blank_entry"] == KE_BLANK_ENTRY)
    except (ValueError, KeyError, TypeError) as e:
        return dict(sha256=sha, sha_ok=True, embedded_equal=False, parse_error=f"{type(e).__name__}: {e}")
    return dict(sha256=sha, sha_ok=True, embedded_equal=same)


def rust_trace(binary, rule, board, pose, steps, dumps=None, P=0):
    scr = EXP / "scratch"
    scr.mkdir(exist_ok=True)
    bf = scr / "board.txt"
    bf.write_text("".join(f"{x} {y} {c}\n" for (x, y), c in sorted(board.items())))
    tf = scr / "trace.txt"
    cmd = [binary, rule, str(bf), str(pose[0]), str(pose[1]), str(pose[2]), str(steps), str(tf)]
    if dumps:
        cmd += [",".join(map(str, dumps)), str(P), str(scr / "dumps")]
    out = subprocess.run(cmd, check=True, capture_output=True, text=True).stdout
    tr = [tuple(int(v) for v in ln.split()[1:]) for ln in tf.read_text().splitlines()]
    return tr, out


def load_decide():
    spec = importlib.util.spec_from_file_location("decide", DECIDE)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    binary, out_json = sys.argv[1], Path(sys.argv[2])
    rule = "RL"
    res = {"rule": rule, "convention": "phi(x,y)=(x,-y); headings N,E,S,W=0..3 in both frames"}
    res["ke_witness"] = witness_check()

    seed = {phi(p): 1 for p in KE_SEED}
    pose0 = (0, 0, HEAD["E"])
    # A3 (initial colouring): exactly four non-zero cells, nothing else.
    res["A3_initial"] = dict(cells=sorted(seed), count=len(seed), ok=len(seed) == 4 and all(c == 1 for c in seed.values()))

    # A1 launch: Python ant vs reference::Ant for 182 updates.
    b182, pose182, tr_py = hwy.run(rule, seed, pose0, 182)
    tr_rs, rs_out = rust_trace(binary, rule, seed, pose0, 182 + 20 * 104)
    want_b = {phi(p) for p in KE_B182}
    want_pose = (*phi(KE_END[0]), HEAD[KE_END[1]])
    res["A1_launch"] = dict(
        traces_equal=[t for t in tr_py] == [tuple(t) for t in tr_rs[:182]],
        pose182=list(pose182), pose_ok=tuple(pose182) == want_pose,
        black182=len(b182), field_equal_full_set=set(b182) == want_b and all(c == 1 for c in b182.values()),
        min_prefix_x=min(t[0] for t in tr_py) if tr_py else None,
        rust_initial=rs_out.splitlines()[0])
    res["A1_launch"]["ok"] = (res["A1_launch"]["traces_equal"] and res["A1_launch"]["pose_ok"]
                              and res["A1_launch"]["field_equal_full_set"] and res["A1_launch"]["min_prefix_x"] >= 0)
    res["A3_initial"]["field182_compared_as_full_set"] = True

    # A2 reference tail.
    plan = hwy.plan_from_board(rule, b182, pose182, 104)
    word = "".join(rule[c] for c in plan["w"])
    xs = [plan["a"][0] + r[0] for r in plan["r"]]
    _, _, tr_blank = hwy.run(rule, {}, (0, 0, 0), KE_BLANK_ENTRY + 104)
    blank_word = "".join(rule[c] for (_, _, _, c) in tr_blank[KE_BLANK_ENTRY:])
    # finite corroboration: reference::Ant from the port follows the periodic plan for 20 periods after 182
    mism = None
    for t in range(182, 182 + 20 * 104):
        k, i = divmod(t - 182, 104)
        x, y, h, c = tr_rs[t]
        exp = (plan["a"][0] + plan["r"][i][0] + k * plan["v"][0], plan["a"][1] + plan["r"][i][1] + k * plan["v"][1],
               plan["heads"][i], plan["w"][i])
        if (x, y, h, c) != exp:
            mism = (t, (x, y, h, c), exp)
            break
    res["A2_tail"] = dict(word=word, word_equals_ke=word == KE_WORD, closes=plan["closes"], drift=list(plan["v"]),
                          drift_ok=plan["v"] == (2, -2), phase_x=[min(xs), max(xs)], phase_x_ok=(min(xs), max(xs)) == (4, 9),
                          blank_word_equals=blank_word == KE_WORD, replay_20_periods_first_mismatch=mism)
    res["A2_tail"]["ok"] = all([word == KE_WORD, plan["closes"], plan["v"] == (2, -2), (min(xs), max(xs)) == (4, 9),
                                blank_word == KE_WORD, mism is None])

    # A4 baseline certificate from the archived decider, unchanged.
    decide = load_decide()
    Ks = [0, 1, 2, 3, 5, 10, 30, 100]
    times = [182 + K * 104 for K in Ks]
    _, _ = rust_trace(binary, rule, seed, pose0, times[-1], dumps=times, P=104)
    a4 = []
    for K, t in zip(Ks, times):
        d = decide.load(EXP / "scratch" / "dumps" / f"dump_{t}.txt")
        r = decide.decide(d, 104, (2, -2))
        a4.append(dict(K=K, t=t, ok=r["ok"], clause=r.get("clause", ""), detail=r.get("detail", ""), W=r.get("W"),
                       oracle=r["oracle"]))
    acc = [x for x in a4 if x["ok"]]
    res["A4_decider"] = dict(decide_sha256=hashlib.sha256(DECIDE.read_bytes()).hexdigest(), rows=a4,
                             t_star=acc[0]["t"] if acc else None, K_star=acc[0]["K"] if acc else None,
                             oracle_all=all(x["oracle"] for x in a4))
    res["A4_decider"]["ok"] = bool(acc) and res["A4_decider"]["oracle_all"]

    # A5 exact certificate at 182 (Method B) and the required-black set.
    mb = hwy.method_b(rule, b182, plan)
    req, consistent, finite = hwy.required_initial(rule, plan)
    want_k = {phi(p) for p in KE_K182}
    res["A5_exact182"] = dict(ok_colour=mb["ok_colour"], ok_position=mb["ok_position"], first_colour=mb["first_colour"],
                              evals=mb["evals"], ke_evals=KE_EVALS, evals_equal=mb["evals"] == KE_EVALS,
                              required=sorted(req), required_count=len(req), required_equals_ke_K182=set(req) == want_k,
                              required_subset_of_board=set(req) <= set(b182), consistent=consistent, finite=finite)
    res["A5_exact182"]["ok"] = mb["ok_colour"] and set(req) == want_k and consistent and finite

    res["anchor_pass"] = (all(res[k]["ok"] for k in ["A1_launch", "A2_tail", "A3_initial", "A4_decider", "A5_exact182"])
                          # gated on Ke's pinned witness since 2026-12-07 (review of PR #46; registered b1d8583)
                          and res["ke_witness"]["sha_ok"] and res["ke_witness"]["embedded_equal"])
    out_json.write_text(json.dumps(res, indent=1, default=list) + "\n")
    for k in ["ke_witness", "A1_launch", "A2_tail", "A3_initial", "A4_decider", "A5_exact182"]:
        v = res[k]
        print(k, "ok=" + str(v.get("ok", v.get("embedded_equal"))))
    print("anchor_pass", res["anchor_pass"])
    return 0 if res["anchor_pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
