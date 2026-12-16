#!/bin/sh
# Post hoc plan-heterogeneity run (review rounds 6-7 of PR #46; descriptive, no prediction). Logs the exact command,
# UTC start, HEAD, sha256 of this script, the Python script and its input, Python version, git status and exit status
# to results/NAME.log.
# usage (from any directory; it changes to the repo root holding this script first): sh experiments/active/2026-12-highway-exact-footprint/scripts/run_plan_heterogeneity.sh [NAME DRAWS SEED]
#   defaults: NAME=posthoc_plan_heterogeneity_r7 DRAWS=20000 SEED=20261214. Outputs: $E/results/NAME.{json,log}.
# Absolute path of this script, taken before the cd so a relative $0 still resolves (review round 9, Minor 1).
SELF=$(cd "$(dirname "$0")" && pwd)/$(basename "$0") || exit 1
ROOT=$(git -C "$(dirname "$SELF")" rev-parse --show-toplevel) || exit 1
cd "$ROOT" || exit 1
E=experiments/active/2026-12-highway-exact-footprint
NAME=${1:-posthoc_plan_heterogeneity_r7}
DRAWS=${2:-20000}
SEED=${3:-20261214}
IN=$E/results/posthoc_n8_failure_timing_r5.json
OUT=$E/results/$NAME.json
LOG=$E/results/$NAME.log
CMD="uv run --frozen python $E/scripts/posthoc_plan_heterogeneity.py $IN $OUT $DRAWS $SEED"
echo "start_utc $(date -u '+%Y-%m-%dT%H:%M:%SZ')" > "$LOG"
echo "head $(git rev-parse HEAD)" >> "$LOG"
echo "invocation sh $0 $* (script $SELF)" >> "$LOG"
echo "args name=$NAME draws=$DRAWS seed=$SEED" >> "$LOG"
echo "outputs json=$OUT log=$LOG" >> "$LOG"
echo "cmd $CMD" >> "$LOG"
if ! sha256sum "$SELF" "$E"/scripts/posthoc_plan_heterogeneity.py "$IN" >> "$LOG"; then
  echo "sha256sum failed; stopping before the run" >> "$LOG"; exit 1
fi
echo "git status --porcelain (incl. untracked under $E):" >> "$LOG"
git status --porcelain --untracked-files=all -- "$E" >> "$LOG"
uv run --frozen python -V >> "$LOG" 2>&1
$CMD >> "$LOG" 2>&1
st=$?
echo "exit_status $st" >> "$LOG"
echo "end_utc $(date -u '+%Y-%m-%dT%H:%M:%SZ')" >> "$LOG"
exit $st
