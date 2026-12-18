# Lab notebook

2026-12-05 UTC, post-hoc record. The archived late-highway ledger identified the mirrored rule as a board-size positive control. Independent blank replays in JavaScript and C were followed by an exact translated-footprint certificate. The C run uses the literal LLRLRL rule with an all-zero 8192-square board and never hits the boundary. The earlier positional onset is not substituted for the exact colour onset.

A sparse Python comparison then reconstructed the authors' online n=0 seed. A separate exact first-read calculation extracted two small fixtures; the half-plane fixture was checked over one full period and embedded in a three-cell example with 100 additional periods. The 29-cell bound applies to the selected six-colour highway and is not optimality evidence. No search over arbitrary seeds, new census sweep, or alteration of the linked historical detector is part of this record.

Validation environment: GCC 14.2.0 and CPython 3.12.16 on Linux x86-64; uv 0.13.9. This is an isolated replay against the model convention; no Rust, census or blog build is needed for the checks above.

2026-12-05 UTC · observation and interpretation · base 93f5016. Independently checked the last-row reduction from a realized translating highway to a finite forward-only launch patch. Added the prepared phase-115 port to the existing example and reproduced its shared prefix, exact certificate, and later divergence. This is separate from the blank-start manuscript. The witness is constructive, not a minimum or a literature priority claim.

2026-12-06 UTC · exploratory follow-on · base 35beb5c. A deletion search over subsets of known forward-only seeds supplied the 19-cell transient witness; this search is not exhaustive. Independently replayed its exact persistence and the five-cell extremal witness with a sparse simulator. Reimplemented and reran the exhaustive first-read search through five initially coloured cells; all branches exited, with neither a coordinate nor a step guard reached. The bracket applies only to the north-facing boundary-pose half-plane problem. The blank-start manuscript is unchanged.

2026-12-06 UTC · exploratory follow-on · base d687cc3. A local search started from the 19-cell fixture and tested deletions, recolourings and nearby relocations. A separate sparse replay certified the 13-cell fixture's exact phase and verified its placement beyond the same prefix. The five-cell exclusion is unchanged. Retained the 19-cell witness for its earlier onset and the separate 29-cell immediate-entry example.

2026-12-06 UTC · exploratory follow-on · base 78ecf01. A beam search seeded by the longest five-cell exit added colours on first visits. Independently replayed two eight-cell starts; the sweep certificates give least read-colour periods 420 and 492 and verify the same placement prefix. This tightens only the bound for any outgoing highway. The 220 target and the exhaustive exclusion through five are unchanged.

2026-12-06 UTC · sharp bound · base 5305833. Extended the C search experimentally to budget six and 100,000 updates, logging the choices at the first guard. The first unresolved branch hit the time guard at (908,−910) with six coloured cells. The independent sparse verifier replayed that concrete start, proved the same blank-start word at phase 0 from update 735 by exact swept-colour equality, and checked the rotated placement. The exhaustive exclusion through five and this witness establish the six-cell minimum for both questions. No complete enumeration at six was attempted or needed. The blank-start manuscript is unchanged.

2026-12-06 UTC · exploratory scattering follow-on · base fa1dc80. Replayed two single-cell contacts from the minimum port, computed their exact outgoing sweep certificates, and checked the enlarged incoming interfaces using one period immediately before each contact. Independently simulated four pairs of added delays and matched every read and pose through the final certifying period. The blank-start manuscript and minimum-cell argument are unchanged.

2026-12-06 UTC · composable slots · base 8772e11. Checked both slot maps on a shared forward region, excluded premature contact with later slots, and replayed 12 mixed slots and a 100-period tail. The unguarded shorter shift fails both the colour check and a direct two-slot replay. The blank-start manuscript and six-cell threshold remain unchanged.

2026-12-06 UTC · compact slot variants · base 68e5055. Moved the second cell back by 99 or 100 periods of the intermediate highway. Reproduced both compact interfaces, the same mixed sequence and the failed unguarded repeats. The larger compact witness includes a full period of the slow word before the second contact; the smaller one does not.

2026-12-06 UTC · review decision · base aa27709. Keep the published claim scoped to the literal blank-start rule, retain the half-plane and scattering checks as separate follow-ons, and reject verifier runs that disable Python assertions. Link the reproduction archive from the homepage without changing the registered transfer case.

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

2026-12-18 17:36 NZDT · 18a924ea · observation. The example test reproduced
the extremal exit. The release replay matched all six rows, including the
7,922 maximum. Rust 1.99.1, Windows x64. Ran uv run --frozen on verify_port.py,
verify_transient_port.py, verify_scattering.py and verify_slots.py (dependency-free
inline metadata, uv warns that script locks are absent, CPython 3.12.11).
Each stdout matched its archived results file line for line. No data replaced.

2026-12-18 17:36 NZDT · 18a924ea · interpretation. The same forward exclusions
work at every finite prefix of an infinite slot sequence. Derive velocities
separately from the finite-support claim. No measurement involved.

2026-12-18 17:43 NZDT · ae38478c · decision. Prepared the separate review
draft and blog reflection. The shortest slot contains only 221 slow reads.
The two progressions share a diagonal but are disjoint modulo eight.
Full cargo test --release --locked -j 3 passed (PROPTEST_RNG_SEED=20261023).
Validated notebook and matched saved stdout in a clean nbclient kernel
under uv run --frozen. Used an isolated uv environment after default setup
stalled. Built and inspected the five-page PDF. No C rerun this session,
no new sweep or classification. Leave publication and human audit pending.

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

2026-12-18 18:11:49 NZDT · e2cc8e2b · observation. The position-only test
passed. Pure LLR at both sites forces zero. Slow LRLR forces 1 at A,
and R permits 2 or 4 at B. Consecutive positions give these constraints
without relying on the simulation's reported colours. Combine with the
prefix exit bound to count six more cells. No assertion of unique colours.

2026-12-18 18:13 NZDT · e2cc8e2b · interpretation. Repeated the registered
check with exact local colour sets asserted, same output. A bounded passage
radius suffices by convexity at a join, even without a time cap. Aperiodic
motion requires distant nonzero sites awaiting rereads at every late cut.
These are deductions. The future-dependent radius cannot be certified small
from a truncated replay. No unbounded-detour seed was tested.

2026-12-18 18:16 NZDT · 4030fe6f · decision. All five verify_*.py outputs
matched their receipts line by line using uv run --offline --frozen
(CPython 3.12.11, no inline dependencies, script lock warning). Notebook
validated and both code outputs matched in a fresh nbclient kernel. Repeated
PROPTEST_RNG_SEED=20261023 cargo test --release --locked -j 3, the example
test and full ordered-seed replay per README. All passed. Added the bounded
case to the draft and NR-20261218-bounded-passage-delays. Keep unbounded
detours open. No new classification, broad search or publication.

2026-12-18 19:48 NZDT · 68aaee2e · intent. Test the unbounded-detour
loophole by deduction. Assume positive lower projected speed at all late
times. Try tilted cuts to control widely separated entries. The bounded
passage signature does not decide this. No sweep or new measurement.

2026-12-18 19:49 NZDT · 68aaee2e · interpretation. The exceptional tilts
are interval endpoints over countably many finite restarts. This controls
distant marks even with unbounded spacing along a cut. Strengthen the
lower-speed argument to limsup by stopping at distant records and keeping
cuts in the middle portion. The last observed episode has diverging length,
so the uniform finite-exit bound must make it permanent.

2026-12-18 19:50 NZDT · 55539dcb · decision. Retain the limsup proof.
The last observed entry must be permanent because the exit bound applies
to the full isolated trajectory. No uniform computable bound claimed.
PROPTEST_RNG_SEED=20261023 cargo test --release --locked -j 3 passed.
Notebook JSON parsed, only Markdown changed. Project uv could not replace
the Unix environment on Windows. Used SHA-256 of LF bytes with matching
Git blob ID. No trace runs. Leave sublinear retrieval open.

2026-12-18 19:55 NZDT · f8bdbfd8 · interpretation. Independent AI review
of 55539dcb found no gap. Added an explicit vertical-cut counterexample
to naive separation, the referee's uniform minimum argument and a
literature comparison in FORWARD-SPEED-REVIEW.md. Checked the separate
record-depth argument in §§1–2 of the concurrent investigation. No
equivalent published implication located, priority unresolved. Deductive
review only, no simulations or changes to executable code.

2026-12-18 20:25 NZDT · 5c186b71 · decision. A separate adversarial
review of the tilted proof at 0199dbc8 found no counterexample and
suggested exposing marks by a finite tree. Adopted this as the main
proof and retained the original by permalink. A second agent reviewed
the finite tree independently. Only inside writes matter and finite
exit bounds include equality cases at the threshold. An additional
consequence is finiteness of the fast traces for each fixed positive
threshold. See the record-speed review for the effective proof. Pure
deduction, no new measurements.
