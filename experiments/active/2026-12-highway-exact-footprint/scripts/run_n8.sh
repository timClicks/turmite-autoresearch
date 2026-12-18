#!/bin/sh
# Review-round-3 check N8 (registered 9ffda72). Logs UTC start, HEAD, inputs' sha256, Python version and exit status to
# results/oracle_method_b_n8.log; appends provenance to results/provenance.txt.
# usage (repo root): sh experiments/active/2026-12-highway-exact-footprint/scripts/run_n8.sh
E=experiments/active/2026-12-highway-exact-footprint
LOG=$E/results/oracle_method_b_n8.log
OUT=$E/results/oracle_method_b_n8.json
CMD="uv run --frozen python $E/scripts/oracle_method_b_n8.py $E/scratch/tdumps $OUT"
echo "start_utc $(date -u '+%Y-%m-%dT%H:%M:%SZ')" > "$LOG"
echo "head $(git rev-parse HEAD)" >> "$LOG"
echo "cmd $CMD" >> "$LOG"
sha256sum "$0" "$E"/scripts/oracle_method_b_n8.py "$E"/scripts/oracle_method_b_a2.py "$E"/scripts/oracle_method_b_a1.py \
  "$E"/scripts/oracle_method_b.py "$E"/scripts/hwy.py experiments/archive/2026-10-highway-decider/scripts/decide.py \
  experiments/archive/2026-10-highway-decider/results/decide_all.csv "$E"/scratch/tdumps/*.txt >> "$LOG"
{
  echo "== N8 run $(date -u '+%Y-%m-%dT%H:%M:%SZ') head $(git rev-parse HEAD)"
  sha256sum "$0" "$E"/scripts/oracle_method_b_n8.py "$E"/scripts/hwy.py
  echo "git status --porcelain (incl. untracked under $E):"
  git status --porcelain --untracked-files=all
} >> "$E/results/provenance.txt"
uv run --frozen python -V >> "$LOG" 2>&1
$CMD >> "$LOG" 2>&1
st=$?
echo "exit_status $st" >> "$LOG"
echo "end_utc $(date -u '+%Y-%m-%dT%H:%M:%SZ')" >> "$LOG"
exit $st
