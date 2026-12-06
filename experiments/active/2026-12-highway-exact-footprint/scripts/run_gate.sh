#!/bin/sh
# Review-round-2 check G (registered b1d8583): anchor gated on Ke's witness, offline. G1 cached witness, G2 tampered
# copy, G3 missing file. Logs UTC start, HEAD, build exit, binary sha256 and each exit status into results/anchor_gate.log;
# appends provenance to results/provenance.txt. G1's output is copied to results/anchor_gated.json; G2/G3 stay in scratch/.
# usage (repo root, fresh CARGO_TARGET_DIR): sh experiments/active/2026-12-highway-exact-footprint/scripts/run_gate.sh
E=experiments/active/2026-12-highway-exact-footprint
LOG=$E/results/anchor_gate.log
S=$E/scratch/gate
mkdir -p "$S"
: "${CARGO_TARGET_DIR:=target}"
echo "start_utc $(date -u '+%Y-%m-%dT%H:%M:%SZ')" > "$LOG"
echo "head $(git rev-parse HEAD)" >> "$LOG"
cargo build --release --locked --example highway_exact_footprint_trace > "$S/build.txt" 2>&1
bst=$?
echo "build_exit $bst" >> "$LOG"
if [ "$bst" -ne 0 ]; then echo "abort: build failed" >> "$LOG"; exit "$bst"; fi
BIN=$CARGO_TARGET_DIR/release/examples/highway_exact_footprint_trace
W=$E/scratch/ke_witness_b3429c2.json
{
  echo "== anchor gate run $(date -u '+%Y-%m-%dT%H:%M:%SZ') head $(git rev-parse HEAD)"
  sha256sum "$0" "$E"/scripts/anchor.py "$E"/scripts/hwy.py examples/highway_exact_footprint_trace.rs \
    experiments/archive/2026-10-highway-decider/scripts/decide.py "$BIN" "$W"
  echo "git status --porcelain (incl. untracked under $E):"
  git status --porcelain --untracked-files=all
} >> "$E/results/provenance.txt"
sha256sum "$BIN" "$W" | sed 's|  .*/|  |' >> "$LOG"
summ() { python3 -c "import json,sys; r=json.load(open(sys.argv[1])); w=r['ke_witness']; print('  anchor_pass', r['anchor_pass'], 'ke_witness', w, 'A1-A5 ok', [r[k]['ok'] for k in ['A1_launch','A2_tail','A3_initial','A4_decider','A5_exact182']])" "$1" >> "$LOG" 2>&1; }
# G1: cached pinned witness, offline.
ANCHOR_OFFLINE=1 KE_WITNESS="$W" uv run --frozen python "$E/scripts/anchor.py" "$BIN" "$S/g1.json" > "$S/g1.out" 2>&1
echo "G1_exit $?" >> "$LOG"; summ "$S/g1.json"
if cmp -s "$S/g1.json" "$E/results/anchor.json"; then echo "G1_byte_identical_to_anchor.json yes" >> "$LOG"; else echo "G1_byte_identical_to_anchor.json no" >> "$LOG"; fi
cp "$S/g1.json" "$E/results/anchor_gated.json"
# G2: tampered copy (one trailing newline appended), offline.
cp "$W" "$S/witness_tampered.json"; printf '\n' >> "$S/witness_tampered.json"
ANCHOR_OFFLINE=1 KE_WITNESS="$S/witness_tampered.json" uv run --frozen python "$E/scripts/anchor.py" "$BIN" "$S/g2.json" > "$S/g2.out" 2>&1
echo "G2_exit $?" >> "$LOG"; summ "$S/g2.json"
# G3: missing witness, offline (no network access possible on this path).
rm -f "$S/g3.json"
ANCHOR_OFFLINE=1 KE_WITNESS="$S/does_not_exist.json" uv run --frozen python "$E/scripts/anchor.py" "$BIN" "$S/g3.json" > "$S/g3.out" 2>&1
echo "G3_exit $?" >> "$LOG"; summ "$S/g3.json"
echo "end_utc $(date -u '+%Y-%m-%dT%H:%M:%SZ')" >> "$LOG"
