# Highway persistence after a finite launch: priority decision

**2026-12-04 NZDT.** Scheduling and feasibility only. This is not a registration,
and no experiment, contest search, or confirmation is authorised by this note.

## First: a bounded follow-up to Hao Ke

[Ke's v0.2.1 preprint](https://doi.org/10.5281/zenodo.23675974) proves that, with
the classic two-colour ant facing inward at a white half-plane boundary, four
black cells suffice to launch the period-104 highway permanently; three cannot
keep it inside indefinitely. The four-cell minimum is specific to that launch
problem. It neither contradicts the project's 12-cell finite-window transplant
for a particular onset nor proves that transplant minimal. Ke also certifies
compositions of scattering events, so a plain collision example is not itself
an extension. His Lemmas 4 and 5 already use first differing reads and an exact
finite breakpoint test for an infinite translated word. Reproducing that test
on the classic port is calibration, not novelty. Ke also credits Jillhewar’s
chronological-visit criterion, so do not claim the exact-footprint idea as new. The
[updated artifact](https://github.com/kehao95/langtons-ant-core/blob/b3429c25c33519c14f58f0a7171a857092bbd4cc/four_cell_port/README.md)
also lists rectangle shielding and entrance-time results; those have their own
pose and background assumptions and are not targets of this pilot.

Our [highway preconditions study](../experiments/archive/2026-10-highway-preconditions/README.md)
measured the nonblank cells read over a finite horizon, while the
[translated-cycler decider](../experiments/archive/2026-10-highway-decider/README.md)
already has a proof of persistence under a sufficient blank-rectangle-strip
condition and an ahead-of-strip mutation control. The next question is whether
the **exact** read footprint of a certified highway can recover cases rejected
by that conservative strip condition. The intended extension is to the project's
multicolour rules and archived census, not a new proof of the two-colour case.

1. **Reproduce the anchor.** Pin Ke's version, map coordinates, heading and update
   convention to this repository, and independently reproduce the four-cell
   launch, including the first 182 updates and a period-104 reference tail.
   Validate the full initial colouring, not just a local crop. Obtain an
   accepted baseline persistence certificate at a documented checkpoint; use
   a later checkpoint if the rectangle check cannot certify step 182, without
   changing the launch-time claim.
2. **Separate a finite match from exact persistence.** If the certified reference
   reads offsets in sequence `r[i]` in its first period, all later read
   positions have the form `r[i] + k*v`. Compare two finite-support boards at
   the same ant pose and heading. Agreement of initial colours at every
   reference read position gives identical reads and writes by induction.
   For each changed initial cell, solve for integer `k >= 0` in both
   coordinates rather than replaying arbitrarily many periods. A hit yields
   the first different colour read at `k*P+i` (zero-based within the tail).
   This is a witness against the exact reference trace for classic RL, not
   evidence that no later highway can form. For an independent check without
   an already-certified reference board, generalise Ke's toggle parity to
   colour-clock arithmetic modulo the rule length: at each phase, add the
   number of prior visits to the initial colour and compare against the
   declared read colour. Check the finite epoch breakpoints (each prior-visit
   threshold, initial nonzero hit and its successor), including the final
   constant interval. A changed colour need not change the turn in rules
   whose colours share a turn, so separate exact colour-word failure from
   failure of a position-only claim.
3. **Use controls with different jobs.** The unchanged baseline and an
   off-footprint edit should retain the certificate; an on-footprint edit
   beyond the finite replay horizon should give a specific first-hit witness
   and fail exact persistence from the common checkpoint. To demonstrate a
   gain over the old checker, require a separately chosen edit **inside the
   swept rectangle but outside the exact read footprint**. The old checker
   should refuse that board, the new check should certify it. The far-off edit
   alone does not show that the new check is sharper.

4. **One archival transfer case only.** If the controls pass, check the
   documented `RRLLRRLLLRLR` case (P = 118), whose rectangle strip fails at
   K = 3, 10 and 30 and passes at K = 100. Freeze K = 3 as the candidate and
   use K = 100 as the positive comparison. The [pinned receipt](https://github.com/timClicks/turmite-autoresearch/blob/a9dfa4db41fd804621538207b652c955bd8db982/experiments/archive/2026-10-highway-decider/results/decide_all.csv)
   records an onset at 38,953,220 updates, drift (1, -1), and the strip cell
   (-49, -215) in the dump's y-down frame. Plan at most two snapshot checks;
   if untracked dumps cannot be recovered or regenerated within the registered
   budget, record that blocker. Compare the exact colour word, record the
   first incompatible read if any, and distinguish a true obstruction
   from an unrelated cell inside the bounding strip. Do not select a different
   case merely to obtain a positive result.

Stop after a written argument and a reproducible pass/fail table on the port,
controls and this one archival case, or a documented blocker. Before running,
repeat the pruning-index preflight at the chosen revision and register the
exact cases, expected outputs, oracle comparison and compute limit. The port and deliberately planted edits are calibration cases,
not held-out confirmation. If the controls do not establish an improvement over the existing checker, do not
start the transfer case. No new census, scattering search, minimum claim,
proof of entry from blank, or generality claim is in scope.

## Second: Ant Escape after the contest

[Ant Escape](https://infinitesearchspace.com/contests/antescape) is a different
system: a four-colour straight/right/reverse/left rule in a finite square,
scored by time to first exit from a chosen entry row. An infinite-plane RL
highway certificate is not a result about this objective.

Defer contest-specific design, search, solver development, scoring experiments,
and submissions. After the advertised 31 January 2027 close, first verify
that the organisers have released attributable grids and the rules for reuse.
Then consider a small, reproducible comparison of published trajectories, not
a leaderboard campaign. Freeze the scoring convention, inputs, question and
stop condition before analysis. If data or reuse terms are unavailable, keep
the track parked.

## Existing work

Review and preserve the existing record independently of this change. No
confirmation runs, reserved starts, new Q33 measurements, or revived excursions
are authorised here. Keep the previous boundary-access programme as the
fallback queue, with its original registrations, exclusions and gates intact.

## Outcome of the first chunk (appended 2026-12-04 NZDT)

Registered and run in [`experiments/active/2026-12-highway-exact-footprint/`](../experiments/active/2026-12-highway-exact-footprint/README.md)
(registration `55f37e5`, PR #46). Steps 1-3 passed as registered: the port is reproduced (including Ke's 13-cell required
set and 170 breakpoint evaluations), the old checker first certifies it at update 286, and the in-strip, off-footprint edit
(C3) is refused by the strip checker and certified by the exact test. Step 4: the K = 3 prediction (blocking cell off the
footprint) failed. The cell is read on a fresh ray whose six debris reads are turn-neutral, so the position-only test
certifies the motion from K = 3 while the colour-exact test against the K = 100 word does not. Stopped there; the census
is untouched.

## 2026-12-06 follow-on, separate from the registered plan

The [LLRLRL reproduction archive](../experiments/archive/2026-12-05-llrlrl-highway/README.md)
certifies the blank-start period-220 word. Its separate half-plane experiment
establishes a six-cell launch threshold for this boundary pose with a transient.
These are post-hoc checks on a six-colour rule, not completion of the classical
port and registered archival transfer above. They do not change the transfer
case, its stopping rule, or the separate Ant Escape plan.

## 2026-12-18 · verification of the six-cell follow-on

The [draft and replay commands](../research-outputs/scholarly-articles/six-cell-port/README.md)
separate the boundary minimum from the blank-start observation. At ae38478c,
`cargo run --release --locked --example llrlrl_highway_replay` with the sparse
reference ant reproduced [all six exit rows](../experiments/archive/2026-12-05-llrlrl-highway/results/enumerate_half_plane.txt).
The [slot certificates](../experiments/archive/2026-12-05-llrlrl-highway/results/verify_slots.txt)
also imply velocities (8,−8)/(880+72ρ) for an infinite program of density ρ.
Finite programs have the ordinary limiting velocity. No change to the registered transfer.

## 2026-12-18 · finite seeds and bounded passages

The [finite-seed proof](../experiments/archive/2026-12-05-llrlrl-highway/FINITE-SEED.md)
at 4030fe6fb70da53cdcaaf002d6647bc09794555f establishes two limits.
The compact position trace with its prefix requires 6 + 2w initially
coloured cells for w delays. Run
`uv run --offline --frozen experiments/archive/2026-12-05-llrlrl-highway/scripts/verify_slot_cost.py`
for [the four local constraints](../experiments/archive/2026-12-05-llrlrl-highway/results/verify_slot_cost.txt).
Even redesigned bounded passages between fixed-stride targets force an
eventual highway from any finite seed. See
[NR-20261218-bounded-passage-delays](pruning-index/entries/NR-20261218-bounded-passage-delays.md).
The remaining question is whether LLRLRL can use unbounded detours to
carry timing information from distant nonzero writes and return to the
successive targets. A finite prefix cannot settle this.

## 2026-12-18 · Unbounded detours at positive speed

The [tilted cut argument](../experiments/archive/2026-12-05-llrlrl-highway/FORWARD-SPEED.md)
at 55539dcb closes the positive-speed part of the preceding question.
Even a subsequence with linear net displacement forces eventual translation.
A generic direction chosen for all finite restarts keeps distant marks from
interrupting a long excursion along a cut. No new measurement is involved.
Can LLRLRL retrieve increasingly old writes during sublinear escape?
See [the exclusion](pruning-index/entries/NR-20261218-positive-speed-retrieval.md).

## 2026-12-29 · Oliver Boersma’s formalisation

Oliver Boersma [proved the speed dichotomy in Lean](https://github.com/oliverboersma/langtons-ant-4x4/blob/5596abe20bf15174450d7d2b05ef32931a3fd680/lean/Steady.lean#L627-L655),
crediting T. S. McNamara for the theorem and the idea of the
[record proof](https://github.com/timClicks/turmite-autoresearch/blob/30d5b4c089c6920c792343a62fd3c00f849d7e11/experiments/active/2026-12-record-speed/PROOF.md). This is a second implementation
of the record argument. The tilted-cut proof above takes a different route.

One deterministic finite-state head reads and rewrites its current
site on a finite-alphabet grid of fixed finite dimension. The starting
field is constant outside a finite set. Each coordinate changes by at
most one per step. Positive limsup displacement/time forces eventual
repetition of the state and read symbol with a fixed nonzero translation
of the head each period. The whole wake need never repeat. The
[velocity theorem](https://github.com/oliverboersma/langtons-ant-4x4/blob/5596abe20bf15174450d7d2b05ef32931a3fd680/lean/Steady.lean#L686-L695) gives a rational limit,
zero exactly in the absence of a highway.

[Local replay and running-radius corollary](https://github.com/timClicks/turmite-autoresearch/blob/30d5b4c089c6920c792343a62fd3c00f849d7e11/experiments/active/2026-12-record-speed/REFEREES.md#lean-replay)
and [external replay](https://github.com/nasqret/langton/issues/1#issuecomment-8133209858).
The proof gives no onset time for a particular seed. See the
[next proof targets](open-questions-hypotheses.md#proof-priorities).

## 2026-12-29 · When the motion repeats before the colours

The [finite exception check](https://github.com/timClicks/turmite-autoresearch/blob/ff3f7c1e6f0ddc01e1b58753cd2d55e9101110e3/experiments/active/2026-12-highway-exact-footprint/README.md#why-a-finite-list-suffices)
answers the second follow-up from ACTIVE. On a finite-support board,
group the visits in one period by offsets differing by whole drift
vectors. Far along each group every new cell receives the full ordered
list of visits. Its read colours are the ranks modulo the number of
colours. Nearer cells may begin with a shorter list or with old marks.
Checking the turn at every substitution certifies all reads.

For the single RRLLRRLLLRLR transfer from K=3, the
[certificate](https://github.com/timClicks/turmite-autoresearch/blob/ff3f7c1e6f0ddc01e1b58753cd2d55e9101110e3/experiments/active/2026-12-highway-exact-footprint/results/exceptions/certificate.json)
gives six substitutions at phase 94. The last occurs at update 38,957,562
and the strict lag-118 read suffix starts one move later. T2 still fails.
This is a fixed-board check, with no harness claim for perturbed starts
or estimate of frequency. The [recipe and controls](https://github.com/timClicks/turmite-autoresearch/blob/ff3f7c1e6f0ddc01e1b58753cd2d55e9101110e3/experiments/active/2026-12-highway-exact-footprint/README.md#replay-and-outcome--29-december-2026)
use `uv run --frozen experiments/active/2026-12-highway-exact-footprint/scripts/check_exceptions.py "$CARGO_TARGET_DIR/release/examples/highway_decider_dump"`.
The census remains unregistered.

## 2026-12-29 · The 571 paired highway checks

The later [registration](https://github.com/timClicks/turmite-autoresearch/blob/a290612a8f8a143c3f76a8cc344c2e7cd9aef31d/experiments/active/2026-12-highway-exact-footprint/README.md#census-comparison-registration)
and [execution](https://github.com/timClicks/turmite-autoresearch/blob/a290612a8f8a143c3f76a8cc344c2e7cd9aef31d/experiments/active/2026-12-highway-exact-footprint/results/census/provenance.txt) cover every
confirmed_v2 highway from the old rectangle study. For the full
[recipe](https://github.com/timClicks/turmite-autoresearch/blob/a290612a8f8a143c3f76a8cc344c2e7cd9aef31d/experiments/active/2026-12-highway-exact-footprint/README.md#census-reproduction), use a fresh release build
of highway_decider_dump and run
`uv run --frozen experiments/active/2026-12-highway-exact-footprint/scripts/census.py "$CARGO_TARGET_DIR/release/examples/highway_decider_dump" --workers 3`.

At the recorded onset all 571 position sequences repeat under
translation, with a different initial heading. The first move fixes
that mismatch. One period later, the [paired counts](https://github.com/timClicks/turmite-autoresearch/blob/a290612a8f8a143c3f76a8cc344c2e7cd9aef31d/experiments/active/2026-12-highway-exact-footprint/results/census/paired.csv)
give 53 rectangle refusals, all certified in pose. Of these, 49 already
repeat the colours. Four need [exceptions](https://github.com/timClicks/turmite-autoresearch/blob/a290612a8f8a143c3f76a8cc344c2e7cd9aef31d/experiments/active/2026-12-highway-exact-footprint/results/census/exceptions.csv).
All but the original transfer become strict by the second checkpoint.
The transfer contributes 36 of the 39 exception-bearing refusal pairs.
The 35-period pilot gain from K=3 and the 37-period gain from K=1 are
consistent. Both predictions held without this transfer. See the
[per-rule checks](https://github.com/timClicks/turmite-autoresearch/blob/a290612a8f8a143c3f76a8cc344c2e7cd9aef31d/experiments/active/2026-12-highway-exact-footprint/results/census/rules.csv).

All four exceptional plans read their entire alphabet. The
[joint table](https://github.com/timClicks/turmite-autoresearch/blob/a290612a8f8a143c3f76a8cc344c2e7cd9aef31d/experiments/active/2026-12-highway-exact-footprint/results/census/strata.csv) also has 351 full-alphabet
plans with no such exceptions, and correlated rule lengths and coverage.
Can a partial-alphabet blank-start highway need a turn-preserving
exception at K=1? This remains open. No classifications across starts,
harness runs, further registrations or exclusions.
