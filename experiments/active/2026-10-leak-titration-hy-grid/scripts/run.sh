#!/bin/sh
# usage (repo root): RAYON_NUM_THREADS=5 sh experiments/active/2026-10-leak-titration-hy-grid/scripts/run.sh [OUTDIR]
# Runs every chunk results/specs/<base>_<ef>.txt through `probe 29 32768` into OUTDIR/probe/<chunk>.csv,
# writing OUTDIR/probe/<chunk>.done after each, so a rerun skips finished chunks and yields the same bytes.
# OUTDIR defaults to the committed results/. Builds probe into a fresh target dir (stale-build trap, AGENTS.md)
# and records provenance (commit, dirty count, rustc, binary sha256) once per invocation.
set -eu
S=experiments/active/2026-10-leak-titration-hy-grid/results
D=${1:-$S}
mkdir -p "$D/probe"
T=$(mktemp -d "$HOME/leak-target.XXXXXX")
CARGO_TARGET_DIR="$T" cargo build --release --locked --bin probe
P="$T/release/probe"
{
  echo "invocation $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "commit $(git rev-parse HEAD)"
  echo "dirty $(git status --porcelain --untracked-files=no | wc -l) tracked files"
  echo "rustc $(rustc --version)"
  echo "probe_sha256 $(sha256sum "$P" | cut -d' ' -f1)"
  echo "specs_sha256 $(sha256sum "$S/specs.txt" | cut -d' ' -f1)"
  echo "command probe 29 32768 < $S/specs/CHUNK.txt > $D/probe/CHUNK.csv"
  echo "RAYON_NUM_THREADS ${RAYON_NUM_THREADS:-unset}"
} >> "$D/provenance.txt"
for f in "$S"/specs/*.txt; do
  c=$(basename "$f" .txt)
  if [ -e "$D/probe/$c.done" ]; then continue; fi
  echo "chunk $c start $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$D/provenance.txt"
  "$P" 29 32768 < "$f" > "$D/probe/$c.csv" 2> "$D/probe/$c.log"
  echo "chunk $c end $(date -u +%Y-%m-%dT%H:%M:%SZ) csv_sha256 $(sha256sum "$D/probe/$c.csv" | cut -d' ' -f1)" >> "$D/provenance.txt"
  touch "$D/probe/$c.done"
done
echo "all chunks done $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$D/provenance.txt"
rm -rf "$T"
