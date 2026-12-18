#!/usr/bin/env bash
# Check the archive without changing it or replacing its saved build logs.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
parent=$(cd "$here/.." && pwd)
archive="$parent/../../archive/2026-10-rlrlll-macro-transition/lean"
mkdir -p "$parent/scratch"
build=$(mktemp -d "$parent/scratch/joins.XXXXXX")
echo "Fresh build in $build"
cp "$archive"/*.lean "$archive"/{lakefile.toml,lake-manifest.json,lean-toolchain} "$here/RecordJoins.lean" "$build/"
cd "$build"
lake env lean --version
lake build >build.log 2>&1 || { tail -60 build.log; exit 1; }
lake env lean Check.lean >archive.log
lake env lean RecordJoins.lean | tee joins.log
if grep -E 'sorryAx|Lean.ofReduceBool|error:|declaration uses .sorry.' archive.log joins.log; then
    exit 1
fi
for name in triple_pose cycle_prefix row_witness row_tables; do
    grep -Eq "^'Sweeper[.]$name' (does not depend on any axioms|depends on axioms: \[(propext|Classical[.]choice|Quot[.]sound)(, (propext|Classical[.]choice|Quot[.]sound))*\])$" joins.log
done
