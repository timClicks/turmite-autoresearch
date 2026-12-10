"""Review response for PR #46: old checker (decide.py, unchanged) at every K = 3..100 on RRLLRRLLLRLR.

usage (repo root): uv run --frozen python experiments/active/2026-12-highway-exact-footprint/scripts/scan_k.py BIN SCRATCH OUT_JSON
BIN is the unchanged examples/highway_decider_dump; dumps go to SCRATCH (gitignored), grid 8192.
Registered in NOTEBOOK.md (2026-12-06 14:30) before the first run.
"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from anchor import load_decide  # noqa: E402

RULE, P, V, ONSET = "RRLLRRLLLRLR", 118, (1, -1), 38953220
KS = range(3, 101)


def main():
    binp, scratch, out_json = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3])
    times = [ONSET + k * P for k in KS]
    scratch.mkdir(parents=True, exist_ok=True)
    r = subprocess.run([binp, RULE, ",".join(map(str, times)), str(P), "8192", str(scratch)])
    if r.returncode != 0:
        print("dumper_exit", r.returncode)
        return r.returncode
    decide = load_decide()
    rows = []
    for k, t in zip(KS, times):
        d = decide.load(scratch / f"dump_{t}.txt")
        res = decide.decide(d, P, V)
        rows.append(dict(K=k, t=t, ok=res["ok"], clause=res.get("clause"), detail=res.get("detail"), oracle=res["oracle"]))
        print(k, t, res["ok"], res.get("clause"), res.get("detail"), res["oracle"])
    acc = [row["K"] for row in rows if row["ok"]]
    first = acc[0] if acc else None
    summary = dict(rule=RULE, P=P, onset=ONSET, first_accept_K=first,
                   accepts_every_K_from_first=bool(acc) and acc == list(range(first, 101)),
                   all_oracle=all(row["oracle"] for row in rows),
                   gain_periods_vs_position_only_K3=(first - 3) if first else None)
    out_json.write_text(json.dumps(dict(summary=summary, rows=rows), indent=1) + "\n")
    print("summary", summary)
    return 0


if __name__ == "__main__":
    sys.exit(main())
