#!/bin/sh
# Review round 3 of PR #46: check that the Minor 1 (anchor.py) and Minor 3 (run_gate.sh) fixes keep the committed
# outputs and that the new failure paths behave. Not a registered hypothesis test: a robustness check of scripts.
# Runs everything in a throwaway git worktree of HEAD (so no committed log or result is rewritten), offline, with the
# cached pinned witness copied in. Logs UTC start, HEAD and every exit status to results/review3_checks.log and appends
# provenance to results/provenance.txt.
#   R1 run_gate.sh with a given empty CARGO_TARGET_DIR: exit 0; G1 exit 0; anchor_gated.json byte-identical to the
#      frozen results/anchor.json; G1-G3 summary lines identical to the committed results/anchor_gate.log.
#   R2 run_gate.sh again with the same, now populated, CARGO_TARGET_DIR: refuses, exit 2, before any build or run.
#   R3 anchor.py, KE_WITNESS = a well-formed JSON that is not Ke's (results/controls.json): exit 1, output written,
#      sha_ok false, anchor_pass false.  R4 the same with a missing file: exit 1, output written, sha_ok false, missing.
#      R5 the same with a non-JSON file: exit 1, output written, sha_ok false.
#   R6 run_gate.sh with no CARGO_TARGET_DIR (mktemp -d build) and a non-Ke witness at the cached path: G1 exits 1 and
#      results/anchor_gated.json in the worktree is left as committed.
# usage (repo root): sh experiments/active/2026-12-highway-exact-footprint/scripts/check_review3.sh
E=experiments/active/2026-12-highway-exact-footprint
LOG=$E/results/review3_checks.log
ROOT=$(pwd)
echo "start_utc $(date -u '+%Y-%m-%dT%H:%M:%SZ')" > "$LOG"
echo "head $(git rev-parse HEAD)" >> "$LOG"
echo "rustc $(rustc --version)" >> "$LOG"
W=$ROOT/$E/scratch/ke_witness_b3429c2.json
sha256sum "$W" | sed 's|  .*/|  |' >> "$LOG"
WT=$(mktemp -d "${TMPDIR:-/tmp}/hef-review3-wt.XXXXXX")
T1=$(mktemp -d "${TMPDIR:-/tmp}/hef-review3-target.XXXXXX")
git worktree add --detach "$WT/repo" HEAD > /dev/null 2>&1 || { echo "abort: worktree" >> "$LOG"; exit 2; }
cd "$WT/repo" || exit 2
mkdir -p "$E/scratch"; cp "$W" "$E/scratch/ke_witness_b3429c2.json"
fail=0
ok() { if [ "$1" = yes ]; then echo "$2 PASS" >> "$ROOT/$LOG"; else echo "$2 FAIL" >> "$ROOT/$LOG"; fail=1; fi; }
# R1
CARGO_TARGET_DIR="$T1" sh "$E/scripts/run_gate.sh" > "$WT/r1.out" 2>&1; r1=$?
echo "R1_exit $r1" >> "$ROOT/$LOG"
grep -E '^(build_exit|G[123]_|  anchor_pass)' "$E/results/anchor_gate.log" > "$WT/r1.lines"
grep -E '^(build_exit|G[123]_|  anchor_pass)' "$ROOT/$E/results/anchor_gate.log" > "$WT/c.lines"
sed 's/^/  R1 log: /' "$WT/r1.lines" >> "$ROOT/$LOG"
sha256sum "$T1/release/examples/highway_exact_footprint_trace" | sed 's|  .*/|  |' >> "$ROOT/$LOG"
[ "$r1" -eq 0 ] && grep -q '^G1_exit 0$' "$WT/r1.lines" && cmp -s "$E/results/anchor_gated.json" "$ROOT/$E/results/anchor.json" \
  && cmp -s "$WT/r1.lines" "$WT/c.lines" && R1=yes || R1=no
ok $R1 "R1 gate rerun: G1 pass, anchor_gated.json byte-identical to anchor.json, G1-G3 log lines identical to committed"
# R2
mv "$E/results/anchor_gate.log" "$WT/r1.gate.log"
CARGO_TARGET_DIR="$T1" sh "$E/scripts/run_gate.sh" > "$WT/r2.out" 2>&1; r2=$?
echo "R2_exit $r2 ($(head -c 120 "$WT/r2.out"))" >> "$ROOT/$LOG"
[ "$r2" -eq 2 ] && [ ! -e "$E/results/anchor_gate.log" ] && R2=yes || R2=no
ok $R2 "R2 populated CARGO_TARGET_DIR refused (exit 2, nothing run)"
BIN=$T1/release/examples/highway_exact_footprint_trace
summ() { python3 -c "import json,sys; r=json.load(open(sys.argv[1])); print('  anchor_pass', r['anchor_pass'], 'ke_witness', r['ke_witness'])" "$1"; }
anc() { ANCHOR_OFFLINE=1 KE_WITNESS="$1" uv run --frozen python "$E/scripts/anchor.py" "$BIN" "$2" > "$2.out" 2>&1; }
# R3-R5
printf 'not json {\n' > "$WT/garbage.txt"
for c in "R3 $E/results/controls.json" "R4 $WT/does_not_exist.json" "R5 $WT/garbage.txt"; do
  set -- $c; rm -f "$WT/$1.json"
  anc "$2" "$WT/$1.json"; st=$?
  echo "$1_exit $st" >> "$ROOT/$LOG"
  if [ -s "$WT/$1.json" ]; then summ "$WT/$1.json" >> "$ROOT/$LOG" 2>&1; fi
  [ "$st" -eq 1 ] && [ -s "$WT/$1.json" ] && python3 -c "import json,sys; r=json.load(open(sys.argv[1])); w=r['ke_witness']; sys.exit(0 if (w['sha_ok'] is False and r['anchor_pass'] is False and (sys.argv[2]!='R4' or 'missing' in w)) else 1)" "$WT/$1.json" "$1" && v=yes || v=no
  ok $v "$1 failed gate recorded (exit 1, JSON written, sha_ok false)"
done
# R6
cp "$E/results/controls.json" "$E/scratch/ke_witness_b3429c2.json"
env -u CARGO_TARGET_DIR sh "$E/scripts/run_gate.sh" > "$WT/r6.out" 2>&1; r6=$?
echo "R6_exit $r6" >> "$ROOT/$LOG"
grep -E '^(build_exit|G1_)' "$E/results/anchor_gate.log" | sed 's/^/  R6 log: /' >> "$ROOT/$LOG"
T6=$(sed -n 's|^.*  \(/.*\)/release/examples/highway_exact_footprint_trace$|\1|p' "$E/results/provenance.txt" | tail -1)
echo "  R6 build dir $T6" >> "$ROOT/$LOG"
grep -q '^G1_exit 1$' "$E/results/anchor_gate.log" && grep -q '^G1_failed' "$E/results/anchor_gate.log" \
  && git diff --quiet HEAD -- "$E/results/anchor_gated.json" && case "$T6" in "${TMPDIR:-/tmp}"/hef-gate-target.*) true;; *) false;; esac && R6=yes || R6=no
ok $R6 "R6 default mktemp build; failing G1 leaves results/anchor_gated.json as committed"
cd "$ROOT" || exit 2
{
  echo "== review3 checks $(date -u '+%Y-%m-%dT%H:%M:%SZ') head $(git rev-parse HEAD)"
  sha256sum "$0" "$E"/scripts/anchor.py "$E"/scripts/run_gate.sh "$E"/scripts/hwy.py examples/highway_exact_footprint_trace.rs "$BIN" "$W"
  echo "git status --porcelain (incl. untracked under $E):"
  git status --porcelain --untracked-files=all
} >> "$E/results/provenance.txt"
git worktree remove --force "$WT/repo"; rm -rf "$WT" "$T1"; [ -n "$T6" ] && rm -rf "$T6"
echo "overall $( [ $fail -eq 0 ] && echo PASS || echo FAIL )" >> "$LOG"
echo "exit $fail" >> "$LOG"
echo "end_utc $(date -u '+%Y-%m-%dT%H:%M:%SZ')" >> "$LOG"
exit $fail
