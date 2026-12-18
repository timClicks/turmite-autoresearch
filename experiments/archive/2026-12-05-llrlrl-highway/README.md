# The blank-start LLRLRL highway

This [working note](../../../research-outputs/working-papers/llrlrl-blank-start/paper.md) certifies permanent exact read-colour period 220 from update 1,076,356,750. The earlier archive's onset was for the positional detector on the mirrored rule RRLRLR. This is an exploratory certificate and independent replay, not a preregistered experiment or a recomputation of the 54-candidate audit.

- [Quick replay](QUICK-REPLAY.md): 25 coloured cells exhibit the exact cycle immediately. Minimality is only across zero-transient phases of this word.
- [Half-plane port](HALF-PLANE-PORT.md): the exact minimum is six cells if a transient is allowed; 29 cells suffice for immediate entry beyond any finite prefix.
- [Scattering](SCATTERING.md): two initially coloured cells switch the minimum port from period 220 to 244 and back, with independently delayable contacts and repeatable slots as short as eight cells per axis.

## Reproduce

From the repository root (C11 compiler and Python ≥3.12 through uv; no third-party Python dependencies):

```sh
exp=experiments/archive/2026-12-05-llrlrl-highway
mkdir -p target/llrlrl
cc -O3 -std=c11 -Wall -Wextra -Werror "$exp/scripts/verify_blank.c" -o target/llrlrl/verify_blank
target/llrlrl/verify_blank > target/llrlrl/blank-start.txt
diff -u "$exp/results/blank-start.txt" target/llrlrl/blank-start.txt
uv run --no-project "$exp/scripts/compare.py"
uv run --no-project "$exp/scripts/check_seed.py"
uv run --no-project "$exp/scripts/verify_port.py"
uv run --no-project "$exp/scripts/verify_transient_port.py"
uv run --no-project "$exp/scripts/verify_scattering.py"
uv run --no-project "$exp/scripts/verify_slots.py"
cc -O3 -std=c11 -Wall -Wextra -Werror "$exp/scripts/enumerate_half_plane.c" -o target/llrlrl/enumerate_half_plane
target/llrlrl/enumerate_half_plane > target/llrlrl/enumerate_half_plane.txt
diff -u "$exp/results/enumerate_half_plane.txt" target/llrlrl/enumerate_half_plane.txt
```

The C check allocates three 8192-square byte arrays. It aborts on any out-of-board read and verifies the last mismatching lag-220 read, the displacement, the least colour period and the full forward footprint. Run the Python verifiers with assertions enabled (the default). They use the committed read word; the C replay independently ties it to the blank initial state.

## Prepared comparison provenance

The seven columns in `compare.py` and the starting pose are a numeric transcription of `llrlrl_widget_n0` and `llrlrl_highway_configuration(0)` from the authors' [simulator source](https://lutfalla.fr/ant/js/highway.js), retrieved December 5, 2026 UTC. Source SHA-256: `b0b026c8d149ef42beef616b80b8d4ec529e0b2a26ef9e53c72015fd1861cdc0`. The [import code](https://lutfalla.fr/ant/js/json_import-export.js) fixes the x-major indexing. The sparse verifier checks the prepared seed's persistence before comparing all 220 cyclic alignments, in forward time. This distinguishes only the online n=0 example, not every known variant. Only the 2024 preprint's negative blank-start observation has been verified, not the corresponding journal text.

## Review

Check the start conventions, rerun the commands, and challenge the induction on the forward footprint. The half-plane experiments use a separate placement argument and establish a sharp six-cell minimum for the stated boundary pose with a transient. This record and its verification code were prepared with AI assistance and await independent human review.

## 2026-12-18 17:34 NZDT · 18a924ea · intent · independent replay

Index 18a924ea, searched LLRLRL, half.plane, first.read and reviewed predicates.
NR-20261205-excursion-linear-scale is a substring hit on other rules and concerns
duration quartiles. NR-20261022-additive-laws-order-blind covers this length but
only additive invariants. No applicable exclusions. Include only LLRLRL north
at (0,0), y <= 0, budget 0..5. Reproduce the archived table exactly using
reference::Ant from scratch for each seed. Fail if any run exceeds 7,922 updates,
a seed is read out of order, or any count or maximum differs. No new search
at budget six. This is verification of known targets, not a blind prediction.

Run `cargo run --release --locked --example llrlrl_highway_replay` at the
repository root. The program compares stdout with results/enumerate_half_plane.txt
internally (normalizing line endings). No random input or new data files.
The [separate six-cell draft](../../../research-outputs/scholarly-articles/six-cell-port/README.md)
gives the ordered-seed coverage proof. Replay revision ae38478c matched the
archived counts and extrema. The infinite-sequence corollary uses the same
finite slot checks with unbounded initial support.

## 2026-12-18 18:11 NZDT · 162f6012 · intent · can the ant supply the switches?

Index 162f6012, all 12 predicates as in the earlier review. Search terms
LLRLRL, first.read, delay schedule, slot, bounded revisit. Hits
NR-20261205-excursion-linear-scale (substring of other rules) and
NR-20261113-leak-handedness-composition-sign (random turn slots) concern
different observables and dynamics. No applicable exclusion.
Check only the previously certified LLRLRL compact pair with stride (8,-8)
and its pure control, from PORT_6 north at the origin. No sweep or new seeds.

Prediction before the check. Even the position trace alone forces two initially
nonzero cells per slow slot. B must turn right immediately. A turns left as
zero would, but I expect a second departure from A in the slot turning right.
Check both via consecutive positions, ignoring the recorded colours. If A
does not force a nonzero cell, retain only the weaker bound. The separate
finite-memory proof for bounded passages uses no trajectory measurements.

### Outcome

[Proof and scope](FINITE-SEED.md). The exact position path through the
prefix and w slow slots among N costs precisely 6 + 2w initially coloured
cells. Every finite-seed design with uniformly bounded passage radius and
fixed nonzero stride is eventually a highway. Aperiodic externally selected
join labels need not be an output of the ant. Unbounded detours remain open.

From the repository root at the commit introducing verify_slot_cost.py,
run `uv run --offline --frozen experiments/archive/2026-12-05-llrlrl-highway/scripts/verify_slot_cost.py`
and compare stdout with [the receipt](results/verify_slot_cost.txt).
The dependency-free script uses CPython 3.12.11 with assertions enabled.
The four rows are deterministic finite checks, with no sampling uncertainty.
Slot composition and the prefix bound use the existing checkers above.

[NR-20261218-bounded-passage-delays](../../../notes/pruning-index/entries/NR-20261218-bounded-passage-delays.md)
records the precise exclusion for aperiodic schedules.

### 18 December 2026 · Allowing arbitrary detours

[Positive upper forward speed forces a highway](FORWARD-SPEED.md) gives
a deductive extension. Even a subsequence with linear net displacement
forces eventual translation from finite support. No new measurements,
classification of individual seeds or sweep. The unresolved timing
question now concerns sublinear progress.
