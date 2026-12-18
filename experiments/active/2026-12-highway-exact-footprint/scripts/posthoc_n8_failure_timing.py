"""Post hoc, descriptive (review round 4 of PR #46, question 1; no prediction, changes no verdict): on the N8 boards,
how often do the first colour-exact failure and the first position-only failure fall at the same update?

Reruns N8 exactly (same selection, same RNG streams) by calling oracle_method_b_n8.main with its `compare` wrapped so
that Method B's normalised first failures are kept; checks that the regenerated rows equal the committed
results/oracle_method_b_n8.json rows before tabulating. A position failure is always a colour failure at the same cell
(different turn implies different colour), so first_colour.t <= first_position.t on every board refused both ways.

Review round 5 (2026-12-10), Minor 1: if the N8 rerun exits 3 (stratum T not run: dumps absent or hash differs), only
the S rows are compared with the committed S rows and tabulated, T is recorded as "not run", and this script exits 3.
Minor 2: the gap `median` is now statistics.median (the mean of the two middle values when n is even); the value the
round-4 version reported (sorted(v)[len(v) // 2], the upper median) is kept as `upper_median`.
Review round 5 question (also post hoc, descriptive, no prediction): `colour_earlier_other_cell_by_plan` counts, per
(stratum, rule) plan, the both-refused boards and those where colour-exact fails first at a different cell.

usage (repo root): uv run --frozen python experiments/active/2026-12-highway-exact-footprint/scripts/posthoc_n8_failure_timing.py TDUMPS_DIR SCRATCH_JSON OUT_JSON
(or via scripts/run_posthoc_n8.sh, which logs the command and provenance). Stdlib only. Exit 0 if all rows match and
were tabulated; 3 if T was not run and the S rows match (S tabulated); 1 if the compared rows differ or the N8 rerun
failed otherwise (then nothing is tabulated)."""
import collections
import json
import statistics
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
    status = 0
    try:
        n8.main()
    except SystemExit as e:
        status = e.code
    new, old = json.loads(Path(scratch).read_text()), json.loads(COMMITTED.read_text())
    if status == 3:
        strata = ("S",)
        ref = [r for r in old["rows"] if r[0] == "S"]
    else:
        strata = ("S", "T")
        ref = old["rows"]
    same_rows = status in (0, 3) and new["rows"] == ref and len(seen) == len(ref)
    res = dict(n8_rerun_status=status, rows_identical_to_committed=same_rows, boards=len(seen),
               strata_compared=list(strata), T="run" if "T" in strata else "not run")
    if same_rows:
        tab = collections.Counter()
        gaps = collections.defaultdict(list)
        plan_all = collections.Counter()
        plan_other = collections.Counter()
        for row, g in zip(ref, seen):
            if g["ok_colour"] or g["ok_position"]:
                continue
            stratum, kind = row[0], ("debris" if "debris" in row[3] else row[3])
            tc, tp = g["first_colour"][0], g["first_position"][0]
            same = tc == tp
            same_cell = g["first_colour"][3] == g["first_position"][3]
            tab[(stratum, kind, "same_update" if same else "colour_earlier", "same_cell" if same_cell else "other_cell")] += 1
            plan_all[(stratum, row[1])] += 1
            if not same and not same_cell:
                plan_other[(stratum, row[1])] += 1
            if not same:
                gaps[stratum].append(tp - tc)
        res["both_refused_by"] = {"|".join(k): v for k, v in sorted(tab.items())}
        res["both_refused_total"] = sum(tab.values())
        res["same_update_total"] = sum(v for k, v in tab.items() if k[2] == "same_update")
        res["colour_earlier_gap_updates"] = {
            s: dict(n=len(v), min=min(v), median=statistics.median(v), upper_median=sorted(v)[len(v) // 2], max=max(v))
            for s, v in sorted(gaps.items()) if v}
        plans = old["summary"]["plans"]
        res["colour_earlier_other_cell_by_plan"] = [
            dict(stratum=s, rule=r, n=len(r), colours_read=(plans[r]["colours_read"] if s == "S"
                                                             else old["summary"]["T"]["colours_read"]),
                 both_refused=plan_all[(s, r)], colour_earlier_other_cell=plan_other[(s, r)])
            for (s, r) in sorted(plan_all)]
    out.write_text(json.dumps(res, indent=1, sort_keys=True) + "\n")
    print(json.dumps(res, indent=1, sort_keys=True))
    sys.exit((0 if status == 0 else 3) if same_rows else 1)


if __name__ == "__main__":
    main()
