"""Post hoc, descriptive (review round 4 of PR #46, question 1; no prediction, changes no verdict): on the N8 boards,
how often do the first colour-exact failure and the first position-only failure fall at the same update?

Reruns N8 exactly (same selection, same RNG streams) by calling oracle_method_b_n8.main with its `compare` wrapped so
that Method B's normalised first failures are kept; checks that the regenerated rows equal the committed
results/oracle_method_b_n8.json rows before tabulating. A position failure is always a colour failure at the same cell
(different turn implies different colour), so first_colour.t <= first_position.t on every board refused both ways.
usage (repo root): uv run --frozen python experiments/active/2026-12-highway-exact-footprint/scripts/posthoc_n8_failure_timing.py TDUMPS_DIR SCRATCH_JSON OUT_JSON
Stdlib only. Exit 1 if the regenerated rows differ from the committed ones (then nothing is tabulated)."""
import collections
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import oracle_method_b_n8 as n8  # noqa: E402

COMMITTED = HERE.parent / "results" / "oracle_method_b_n8.json"


def main():
    tdir, scratch, out = sys.argv[1], sys.argv[2], Path(sys.argv[3])
    seen = []
    orig = n8.compare

    def compare(rule, D, plan):
        got, want, H = orig(rule, D, plan)
        seen.append(got)
        return got, want, H

    n8.compare = compare
    sys.argv = [sys.argv[0], tdir, scratch]
    try:
        n8.main()
    except SystemExit as e:
        status = e.code
    new, old = json.loads(Path(scratch).read_text()), json.loads(COMMITTED.read_text())
    same_rows = new["rows"] == old["rows"] and len(seen) == len(old["rows"])
    res = dict(n8_rerun_status=status, rows_identical_to_committed=same_rows, boards=len(seen))
    if same_rows:
        tab = collections.Counter()
        gaps = collections.defaultdict(list)
        for row, g in zip(old["rows"], seen):
            if g["ok_colour"] or g["ok_position"]:
                continue
            stratum, kind = row[0], ("debris" if "debris" in row[3] else row[3])
            tc, tp = g["first_colour"][0], g["first_position"][0]
            same = tc == tp
            same_cell = g["first_colour"][3] == g["first_position"][3]
            tab[(stratum, kind, "same_update" if same else "colour_earlier", "same_cell" if same_cell else "other_cell")] += 1
            if not same:
                gaps[stratum].append(tp - tc)
        res["both_refused_by"] = {"|".join(k): v for k, v in sorted(tab.items())}
        res["both_refused_total"] = sum(tab.values())
        res["same_update_total"] = sum(v for k, v in tab.items() if k[2] == "same_update")
        res["colour_earlier_gap_updates"] = {s: dict(n=len(v), min=min(v), median=sorted(v)[len(v) // 2], max=max(v))
                                             for s, v in gaps.items() if v}
    out.write_text(json.dumps(res, indent=1, sort_keys=True) + "\n")
    print(json.dumps(res, indent=1, sort_keys=True))
    sys.exit(0 if same_rows else 1)


if __name__ == "__main__":
    main()
