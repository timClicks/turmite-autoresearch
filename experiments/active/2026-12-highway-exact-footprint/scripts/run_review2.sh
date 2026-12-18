#!/bin/sh
# Review-round-2 checks H and L (registered b1d8583). H: oracle_method_b_a2.py -> results/oracle_method_b_a2.{json,log}.
# L: transfer.py on the existing scratch dumps (sha256 checked against results/transfer.log first) ->
# results/transfer_labelled.{json,log}. Appends provenance to results/provenance.txt.
# usage (repo root): sh experiments/active/2026-12-highway-exact-footprint/scripts/run_review2.sh
E=experiments/active/2026-12-highway-exact-footprint
R=$E/results
{
  echo "== review2 H/L run $(date -u '+%Y-%m-%dT%H:%M:%SZ') head $(git rev-parse HEAD)"
  sha256sum "$0" "$E"/scripts/*.py experiments/archive/2026-10-highway-decider/results/decide_all.csv
  echo "git status --porcelain (incl. untracked under $E):"
  git status --porcelain --untracked-files=all
} >> "$R/provenance.txt"
# H
LOG=$R/oracle_method_b_a2.log
echo "start_utc $(date -u '+%Y-%m-%dT%H:%M:%SZ')" > "$LOG"
echo "head $(git rev-parse HEAD)" >> "$LOG"
echo "cmd uv run --frozen python $E/scripts/oracle_method_b_a2.py $R/oracle_method_b_a1.json $R/oracle_method_b_a2.json" >> "$LOG"
sha256sum "$E"/scripts/oracle_method_b_a2.py "$E"/scripts/oracle_method_b_a1.py "$E"/scripts/oracle_method_b.py "$E"/scripts/hwy.py \
  "$R"/oracle_method_b_a1.json experiments/archive/2026-10-highway-decider/results/decide_all.csv >> "$LOG"
uv run --frozen python -c "import sys; print('Python', sys.version.split()[0])" >> "$LOG" 2>&1
s=$(date +%s)
uv run --frozen python "$E/scripts/oracle_method_b_a2.py" "$R/oracle_method_b_a1.json" "$R/oracle_method_b_a2.json" >> "$LOG" 2>&1
echo "exit_status $? seconds $(( $(date +%s) - s ))" >> "$LOG"
echo "end_utc $(date -u '+%Y-%m-%dT%H:%M:%SZ')" >> "$LOG"
# L
LOG=$R/transfer_labelled.log
echo "start_utc $(date -u '+%Y-%m-%dT%H:%M:%SZ')" > "$LOG"
echo "head $(git rev-parse HEAD)" >> "$LOG"
sha256sum "$E"/scratch/tdumps/dump_*.txt | sed 's|  .*/|  |' > "$E/scratch/tdumps.sha"
grep -E '^[0-9a-f]{64}  dump_' "$R/transfer.log" > "$E/scratch/tdumps.expected"
if cmp -s "$E/scratch/tdumps.sha" "$E/scratch/tdumps.expected"; then echo "dumps_match_transfer.log yes" >> "$LOG"; else echo "dumps_match_transfer.log no; abort" >> "$LOG"; exit 1; fi
cat "$E/scratch/tdumps.sha" >> "$LOG"
uv run --frozen python "$E/scripts/transfer.py" "$E/scratch/tdumps" "$R/transfer_labelled.json" > "$E/scratch/transfer_labelled.out" 2>&1
echo "transfer_exit $?" >> "$LOG"
python3 - "$R/transfer.json" "$R/transfer_labelled.json" >> "$LOG" 2>&1 <<'PY'
import json, sys
a, b = (json.load(open(p)) for p in sys.argv[1:3])
lab = b["T2"].pop("verdict_position_aware", None)
print("L1_equal_except_added_key", a == b)
print("verdict_colour_exact", repr(a["T2"]["verdict"]))
print("verdict_position_aware", repr(lab))
PY
echo "end_utc $(date -u '+%Y-%m-%dT%H:%M:%SZ')" >> "$LOG"
