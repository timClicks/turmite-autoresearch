# Six cells to launch a highway

[Six-page review draft](main.pdf) · [Typst source](main.typ) · [experiment](../../../experiments/archive/2026-12-05-llrlrl-highway/README.md)

Read after the [blank-start note](../../working-papers/llrlrl-blank-start/paper.md).
This draft is unpublished. No authorship or release date has been assigned.
The blank-start computation is used to identify a word. The launch and timing
proofs can be checked without rerunning the billion-step trajectory.

## Review path

1. Trace Figure 1 against PORT_6 in verify_transient_port.py. Test the lag
   mismatch before onset and compare the whole translated sweep.
2. Try to construct a missing child in §2. In particular, distinguish a zero
   on a first read from a zero produced by wraparound. Confirm that an exit
   at exactly 7,922 is accepted and another interior read would fail.
3. Check both restored boards against the union of future footprints and
   inspect the failed unguarded case. The short template sees only 221 reads
   of the intermediate word. Its indefinite continuation with only A added
   follows from verify_scattering.py.
4. Check the velocity corollary as a deduction for infinite support. The density
   can fail to converge only in a program with infinitely many ones.

5. Read [the finite-seed argument](../../../experiments/archive/2026-12-05-llrlrl-highway/FINITE-SEED.md)
   at 4030fe6fb70da53cdcaaf002d6647bc09794555f. Distinguish a prescribed
   position trace from freely redesigned passages. Recheck the convexity
   step and the assumption that an observer has only finite internal state.

## Reproduce from repository root

The archived results and C implementation are pinned at
bf01c746c1fd3fe000bcd4bb0fb805ed3eef3a81. The second enumeration is at
ae38478ca420cd2fd74adf8e9de4e1c3cf9082a2. It uses a different traversal and
the existing sparse reference walker. Both implementations share the
first-read argument. Independent human review is still needed.

```sh
cargo test --release --locked --example llrlrl_highway_replay
cargo run --release --locked --example llrlrl_highway_replay
exp=experiments/archive/2026-12-05-llrlrl-highway
for name in verify_port verify_transient_port verify_scattering verify_slots verify_slot_cost; do
  uv run --frozen "$exp/scripts/$name.py" > "target/$name.txt" || exit 1
  diff --strip-trailing-cr "$exp/results/$name.txt" "target/$name.txt" || exit 1
done
```

See the experiment README for the original C commands. The Python checks
use only the standard library and require enabled assertions. Build with
Typst 0.14.2 using its Python binding in an isolated tool environment.

```sh
uv run --no-project --with typst==0.14.2 python -c "import typst; p='research-outputs/scholarly-articles/six-cell-port/main'; typst.compile(p+'.typ', output=p+'.pdf')"
```

Windows review build used CPython 3.12.11 and PyMuPDF 1.26.7 for page
inspection. Neither tool is a project dependency. PDF metadata may differ.
