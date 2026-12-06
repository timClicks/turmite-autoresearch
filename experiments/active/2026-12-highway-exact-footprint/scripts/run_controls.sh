#!/bin/sh
# Stages 2-3 controls. Logs UTC start, HEAD, script and binary sha256, git status and exit status into
# results/controls.log, and appends provenance to results/provenance.txt.
# usage (repo root): sh experiments/active/2026-12-highway-exact-footprint/scripts/run_controls.sh
E=experiments/active/2026-12-highway-exact-footprint
LOG=$E/results/controls.log
mkdir -p "$E/scratch"
: "${CARGO_TARGET_DIR:=target}"
echo "start_utc $(date -u '+%Y-%m-%dT%H:%M:%SZ')" > "$LOG"
echo "head $(git rev-parse HEAD)" >> "$LOG"
cargo build --release --locked --example highway_exact_footprint_trace > "$E/scratch/build.txt" 2>&1
bst=$?
echo "build_exit $bst" >> "$LOG"
if [ "$bst" -ne 0 ]; then echo "abort: build failed" >> "$LOG"; exit "$bst"; fi
BIN=$CARGO_TARGET_DIR/release/examples/highway_exact_footprint_trace
{
  echo "== controls run $(date -u '+%Y-%m-%dT%H:%M:%SZ') head $(git rev-parse HEAD)"
  sha256sum "$0" "$E"/scripts/*.py examples/highway_exact_footprint_trace.rs \
    experiments/archive/2026-10-highway-decider/scripts/decide.py "$BIN"
  echo "git status --porcelain (incl. untracked under $E):"
  git status --porcelain --untracked-files=all
} >> "$E/results/provenance.txt"
uv run --frozen python "$E/scripts/controls.py" "$BIN" "$E/results/controls.json" >> "$LOG" 2>&1
st=$?
echo "exit_status $st" >> "$LOG"
echo "end_utc $(date -u '+%Y-%m-%dT%H:%M:%SZ')" >> "$LOG"
exit $st
