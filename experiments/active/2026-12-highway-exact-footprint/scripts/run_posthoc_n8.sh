#!/bin/sh
# Post hoc N8 failure-timing table (review rounds 4-5 of PR #46; descriptive, no prediction). Mirrors run_n8.sh: logs
# the exact command, its arguments and output locations, UTC start, HEAD, sha256 of this script and its inputs, Python
# version, git status and exit status to results/NAME.log.
# usage (repo root): sh experiments/active/2026-12-highway-exact-footprint/scripts/run_posthoc_n8.sh [TDUMPS_DIR] [NAME]
#   TDUMPS_DIR defaults to $E/scratch/tdumps (gitignored; if absent the script tabulates S only and exits 3);
#   NAME defaults to posthoc_n8_failure_timing_r5. Outputs: $E/results/NAME.json, $E/results/NAME.log, and the N8
#   rerun JSON at $E/scratch/NAME.n8_rerun.json (gitignored).
E=experiments/active/2026-12-highway-exact-footprint
TDUMPS=${1:-$E/scratch/tdumps}
NAME=${2:-posthoc_n8_failure_timing_r5}
LOG=$E/results/$NAME.log
OUT=$E/results/$NAME.json
SCRATCH=$E/scratch/$NAME.n8_rerun.json
mkdir -p "$E/scratch"
CMD="uv run --frozen python $E/scripts/posthoc_n8_failure_timing.py $TDUMPS $SCRATCH $OUT"
echo "start_utc $(date -u '+%Y-%m-%dT%H:%M:%SZ')" > "$LOG"
echo "head $(git rev-parse HEAD)" >> "$LOG"
echo "invocation sh $0 $*" >> "$LOG"
echo "args tdumps_dir=$TDUMPS name=$NAME" >> "$LOG"
echo "outputs json=$OUT log=$LOG n8_rerun_json=$SCRATCH" >> "$LOG"
echo "cmd $CMD" >> "$LOG"
sha256sum "$0" "$E"/scripts/posthoc_n8_failure_timing.py "$E"/scripts/oracle_method_b_n8.py \
  "$E"/scripts/oracle_method_b_a2.py "$E"/scripts/oracle_method_b_a1.py "$E"/scripts/oracle_method_b.py \
  "$E"/scripts/hwy.py "$E"/results/oracle_method_b_n8.json >> "$LOG"
if ls "$TDUMPS"/*.txt >/dev/null 2>&1; then sha256sum "$TDUMPS"/*.txt >> "$LOG"; else echo "tdumps absent: $TDUMPS" >> "$LOG"; fi
echo "git status --porcelain (incl. untracked under $E):" >> "$LOG"
git status --porcelain --untracked-files=all -- "$E" >> "$LOG"
uv run --frozen python -V >> "$LOG" 2>&1
$CMD > "$E/scratch/$NAME.stdout" 2>> "$LOG"
st=$?
echo "stdout $E/scratch/$NAME.stdout (N8 rerun summary, then the table also written to $OUT)" >> "$LOG"
echo "exit_status $st" >> "$LOG"
echo "end_utc $(date -u '+%Y-%m-%dT%H:%M:%SZ')" >> "$LOG"
exit $st
