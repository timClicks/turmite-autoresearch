#!/bin/sh
# Stage 4 transfer case. Logs UTC start, HEAD, build exit, dumper sha256/time and exit status into results/transfer.log;
# appends provenance to results/provenance.txt. Dumps stay in the gitignored scratch/.
# usage (repo root): sh experiments/active/2026-12-highway-exact-footprint/scripts/run_transfer.sh
E=experiments/active/2026-12-highway-exact-footprint
LOG=$E/results/transfer.log
mkdir -p "$E/scratch"
: "${CARGO_TARGET_DIR:=target}"
echo "start_utc $(date -u '+%Y-%m-%dT%H:%M:%SZ')" > "$LOG"
echo "head $(git rev-parse HEAD)" >> "$LOG"
cargo build --release --locked --example highway_decider_dump > "$E/scratch/build_dump.txt" 2>&1
bst=$?
echo "build_exit $bst" >> "$LOG"
if [ "$bst" -ne 0 ]; then echo "abort: build failed" >> "$LOG"; exit "$bst"; fi
BIN=$CARGO_TARGET_DIR/release/examples/highway_decider_dump
{
  echo "== transfer run $(date -u '+%Y-%m-%dT%H:%M:%SZ') head $(git rev-parse HEAD)"
  sha256sum "$0" "$E"/scripts/*.py examples/highway_decider_dump.rs \
    experiments/archive/2026-10-highway-decider/scripts/decide.py "$BIN"
  echo "git status --porcelain (incl. untracked under $E):"
  git status --porcelain --untracked-files=all
} >> "$E/results/provenance.txt"
rm -rf "$E/scratch/tdumps"
s=$(date +%s)
timeout 900 "$BIN" RRLLRRLLLRLR 38953574,38965020 118 8192 "$E/scratch/tdumps" >> "$LOG" 2>&1
dst=$?
echo "dumper_exit $dst seconds $(( $(date +%s) - s ))" >> "$LOG"
if [ "$dst" -ne 0 ]; then echo "abort: dumper failed" >> "$LOG"; exit "$dst"; fi
sha256sum "$E"/scratch/tdumps/dump_*.txt | sed 's|  .*/|  |' >> "$LOG"
uv run --frozen python "$E/scripts/transfer.py" "$E/scratch/tdumps" "$E/results/transfer.json" >> "$LOG" 2>&1
st=$?
echo "exit_status $st" >> "$LOG"
echo "end_utc $(date -u '+%Y-%m-%dT%H:%M:%SZ')" >> "$LOG"
exit $st
