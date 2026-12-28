# Lab notebook · record speed

### 2026-12-18 19:49 +1300 · 68aaee2e · intent

Audit the six-cell obstruction from 39bad77b. Try to break the rare
excursion proposal by looking at first visits to successive coordinate
levels. A future that wanders behind a record is the difficult case.
No trace measurements yet.

### 2026-12-18 19:49 +1300 · 68aaee2e · decision

Index 68aaee2e76979485c78151d5e44596b434b32671. Listed all files, read
titles and predicates, searched with rg -ni
`LLRLRL|crossing sequence|ballistic|aperiodic|retained radius|square-ring|RLRLLL|RRLL`.
NR-20261218-bounded-passage-delays covers bounded fixed strides. Skip
that search, retain calibration. NR-20261022-additive-laws-order-blind,
NR-20261025-crawler-window-single-letter, NR-20261205-excursion-linear-scale
and NR-20261026-wall-vs-memory-no-wall-porous concern different objectives
(laws, birth cost, boundary durations, noise). No signature for unbounded
passages at positive speed. Proceed with proof and small deterministic
controls only. No sweep. The census lead in Q8 already has a growing-height
RLRLLL model, worth using as a slow control.

### 2026-12-18 19:49 +1300 · 68aaee2e · observation

Default uv cache and then existing .venv inaccessible. Synced frozen
in target/record-env with the checkout's offline cache. Ran
`uv run --frozen experiments/_lib/lawmod.py LLRLRL RLRLLL --family F2`.
Same factors (2,2,2,12,12), as expected. The proof will need no invariant.

### 2026-12-18 19:49 +1300 · 68aaee2e · interpretation

The erasure proof looks sound. At a first record, only the last b levels
could have written in its forward half-plane starting b behind it, beyond
the seed. If a cheap such history repeats, the intervening block must
retreat deeper or pump forever. Charge each retreat only for records
within a scale-dependent distance. Disjoint depth bands should prevent
charging one huge retreat at every scale.

### 2026-12-18 19:51 +1300 · a5d68ed0 · surprise

One retreat of depth d can spoil at most min(M, (d-b) positive part)
starts within its block of M levels. This is exactly the part of the
depth interval in (b,b+M]. Take the next b equal to b+M. This avoids
assuming uniform integrability of the passage durations. For a strip,
feed just the rightward crossings into an initially blank half-plane.

### 2026-12-18 19:51 +1300 · a5d68ed0 · observation

Checked archive L5, in particular lean/{Model,L4Data,Plane,PlaneForever}.lean.
The ideal phase-zero RLRLLL window with m=2 returns after three cycles
with offset (-9,-3), extending the bulk by six. Summing clockQ gives
3034+216j for triple j. This answers the weaker motion question already.
The arbitrary real blank-start apron is outside the proof. Checked Hennie,
Jeandel, Ke, Gajardo et al., Lutfalla and rotor range for scope. No priority claim.

### 2026-12-18 19:54 +1300 · a5d68ed0 · decision

Wrote PROOF.md including the disjoint-depth inequality, crossing bound,
slow counter contrast and autonomous west-record observer for the ideal
sweeper. Registered P1/P2 on the same two rules and synthetic controls.
No new sweep or change of scope. Use the sparse archive and verify the
phase-zero seed literally. No asymptotic classification from finite data.

### 2026-12-18 19:55 +1300 · 3b52751c · decision

Concurrent work appeared during the investigation. Repeated the index
listing and same search (rg -il with the original expression) at
3b52751c9906abc38d11d535c0364a33133ce375. Same hits plus
NR-20261218-positive-speed-retrieval. Its [tilted-cut proof](../../archive/2026-12-05-llrlrl-highway/FORWARD-SPEED.md)
agrees with the record argument in the plane. The review's two-entry
example has unbounded transverse offsets, outside the strip bound.
Skip positive-speed searches. Keep P1/P2 unchanged as finite controls
and examine the stronger rate bound separately.

### 2026-12-18 19:57 +1300 · 3b52751c · observation

PROPTEST_RNG_SEED=20261218 RAYON_NUM_THREADS=4 cargo test --release --locked -j 4
passed (local log target/record-speed-release.log). Added the trace code
and direct scan oracle. No trace outputs yet.

### 2026-12-18 19:57 +1300 · e24c7adc · observation

Ran `uv run --frozen experiments/active/2026-12-record-speed/scripts/controls.py`
on CPython 3.12.11. All 67 synthetic cases and pose/table gates passed.
results/controls.json has 0 vs 730 mismatches and 0 vs 8 waiting seed
cells (P1), all 24 triple poses, minimum witnessed radius 56 vs pure max
15 and 751 increases with longer follow-up (P2). A high unresolved count
persists even on the pure highway. A live-write total alone would mislead.

### 2026-12-18 19:58 +1300 · e24c7adc · interpretation

Post hoc proof lead from the large minimum count. Compare two successive
Lean bulk rows under shift by three. The five forced visit counts sum to
12, exhausting the clock away from O(1) exceptions. With no pending mark,
the two old columns must be finished and the two new ones untouched.
That would give an odd partial row count, impossible away from the head.
Try to turn the finite observation into an all-cuts theorem without a fit.

### 2026-12-18 19:58 +1300 · e24c7adc · observation

The parity argument closes. On m−O(1) common bulk rows the minimum
counts 1,4,4,2,1 exhaust the affine clock up to O(1). An empty row of
pending writes would have 3 or 7 departures so far. Window overlap
also bounds future reads to 16 cycles ahead. Added §7 post hoc.
No new measurements or extrapolation from P2.

### 2026-12-18 20:01 +1300 · b676d441 · observation

Reran controls.py, byte-identical. SHA-256 checked against Git bytes.
First nbclient execution printed all checks and wrote the notebook but
exited 1 without traceback. Fresh kernel with WindowsSelectorEventLoopPolicy
and immediate shutdown exited 0, all cells passed and nbformat validated.
Recorded NR-20261218-record-time for the new rate exclusion. The positive
speed signature already exists. Updated notes, post, guide and atlas.

### 2026-12-18 20:06 +1300 · dd87a8c2 · decision

Windows offline cache lacked nbconvert. Used Ubuntu WSL, uv frozen
offline blog group and RVM Ruby 3.3.5. Ran blog/scripts/experiments.py
--baseurl /turmite-autoresearch then blog/scripts/atlas.py. All 140
experiments covered. Only unavailable source references were in older
tiled-grid-backend and kappa-rule-space records. Production bundle exec
jekyll build --strict_front_matter --baseurl /turmite-autoresearch
--destination ../target/record-site and bundle exec ruby scripts/check.rb
../target/record-site /turmite-autoresearch passed, 338 pages. Checked
the saved outputs and parity discussion in the rendered pages.

### 2026-12-18 20:06 +1300 · dd87a8c2 · question

Close the positive-speed construction search under the proved assumptions.
Keep the instrument active. Can LLRLRL carry a slow autonomous counter,
and can any ant do so with sublinear excursion radius in target index?
No assertion of sharpness in the plane or machine verification of the
new arguments. No Lean rebuild, no large simulations or new classification
claims from a finite horizon.

2026-12-18 20:15 NZDT · 0199dbc858b57dc9b84aeda060002a484edc408d · intent.
Listed entries and reviewed predicates. rg -il
'LLRLRL|RLRLLL|tilted|crossing|retrieval|record.time' notes/pruning-index/entries
matched NR-20261218-record-time, NR-20261218-positive-speed-retrieval,
NR-20261218-bounded-passage-delays and NR-20261205-excursion-linear-scale.
Skip excluded constructions and the unrelated duration panel. Run finite
half-plane erasures on the three named controls only. This directly probes
the separation argument, distinct from counts of live writes at time cuts.

2026-12-18 20:17 NZDT · ef6482dae8fd7dab6c8f19371b02134c5aed6066 · observation.
All 36 radial replay pairs passed and every smaller radius changed a move.
All registered finite predictions held. At level 256 the column control's
first two entries needed 257, 0, 2 cells of radius (s=0,−1/4,+1/4),
while maxima over all entries were 257, 343, 252. Tilting relocates
the long reads to later entries. No rational tilt certified generic.
The two ant traces changed motion immediately on their first differing read.
Repeated the same index search at ef6482da, same four IDs and predicates
as 5427d018. Keep the two ant controls for a finite single-site follow-up,
skip construction searches. No other specifications.

### 2026-12-18 20:17 +1300 · ef6482da · intent

Referee pass on 0199dbc8, separate from the ongoing erasure work. Asked
three independent AI agents to seek counterexamples to the two speed
proofs and the ideal sweeper theorem, one per argument. Scope is deduction
and checking the Lean dependencies. No simulations, fits or new sweep.
Preserve the versions reviewed by pinning them. Work in a fresh directory
under scratch for the kernel check. Inspect the exact first-arrival timing
and whether the row budget can give a sharp radius envelope.

2026-12-18 20:18 NZDT · 4251ef9e · observation. Independent complex
rotation and visit counts matched through times 33341 and 194553.
Single erasures reproduced the first altered move. Both pairs matched
pose again after 17 more updates, yet both differed at +4096. Seven
and eight equal poses respectively. The equal lag was unpredicted.
The same pose need not imply the same local board or future.

2026-12-18 20:21 NZDT · b7d04132 · decision. Both scripts reproduced
exact JSON bytes. PROPTEST_RNG_SEED=20261023 cargo test --release
--locked -j 3 passed. Notebook validated and fresh nbclient execution
matched all outputs including the plot. Initial Windows proactor
shutdown returned an invalid handle after matching outputs. Setting
asyncio.WindowsSelectorEventLoopPolicy before nbclient resolved it.
Keep the pose matches descriptive and longer-term recovery open.

### 2026-12-18 20:25 +1300 · 5c186b71 · interpretation

Three first-round referees found no counterexample to the main theorems.
The sweeper pose citation needs forever with good_ideal. first_arrival
identifies the marked times exactly. Replaced the tilted subsequence
proof with a finite first-read tree and derived a uniform period bound
using a short block beyond the seed. New agents without the conversation
checked each revised argument. The count profile uses tile decomposition
where the coarser theorem uses only the row budget. All are deductions.

### 2026-12-18 20:25 +1300 · 5c186b71 · observation

Fresh WSL Lean 4.35.0 rebuild of the archive passed (14 jobs, existing
deprecation/linter warnings). Two initial shell launches failed before
the build due to a login hook with nounset and an incorrect WSL flag.
The first RecordJoins check accepted the triple pose and row arithmetic
but failed on hi.le in the prefix proof. Replaced by Nat.le_of_lt hi,
then all three passed. Added an explicit phase table check for the
fresh reproducible build. No archive data replaced.

### 2026-12-18 20:28 +1300 · a0a2fb72 · observation

PROPTEST_RNG_SEED=20261218 RAYON_NUM_THREADS=3 cargo test --release
--locked -j 3 passed. The first scripted Lean run accepted all lemmas,
but my audit script exited 1 because row_tables used no axioms and its
message did not match the expected list format. Fixed the checker to
accept the axiom-free case and whitelist the core axioms on the other
three. Repeated LEAN_NUM_THREADS=3 bash experiments/active/2026-12-record-speed/scripts/check_joins.sh
in Ubuntu WSL with Lean 4.35.0. Fresh build and audit passed. No new
empirical classifications, pruning decisions or changes to the two
existing speed signatures. Both exclusions stand.

### 2026-12-18 20:30 +1300 · 8985b5e4 · decision

Close the referee pass. The updated notebook reproduced all five saved
code outputs in a fresh kernel (CPython 3.12.11 under frozen uv).
Regenerated experiment pages and atlas with the frozen blog group,
then ran production Jekyll with --strict_front_matter and base URL
/turmite-autoresearch in WSL. The checker passed all 339 pages.
The two unavailable repository references in the manifest are in
tiled-grid-backend and kappa-rule-space, unrelated to these revisions.
The home page links point at the new proof revision. No change to any
archived results. Human review of the hand proofs remains desirable.

### The square behind the reunion · 2026-12-18 20:34 NZDT

ddcb39d33fe1bddf9f27174fa77dce0468946c21 · intent. Listed the pruning
entries, checked predicates and searched LLRLRL|RLRLLL|reunion|erasure|retrieval|record.time.
NR-20261205-excursion-linear-scale concerns a duration panel.
NR-20261218-bounded-passage-delays, NR-20261218-positive-speed-retrieval
and NR-20261218-record-time exclude asymptotic constructions. Skip those,
run only the two existing single_mark.json replays. No new starts or RNG.

Test the conjecture from the post that both pairs first split again on
the square departed immediately before their first joint pose. Record
every shared departure through the first opposite turns within the
original +4096 window. Restore just the rear square in the altered board
at reunion. Predict this prevents that split through the same update
in both cases. Check by also restoring just the actual split site.

2026-12-18 20:35 NZDT · 11629489 · observation. Both predictions failed
on both pairs. After 2 and 7 shared moves respectively the original
turned right, copy left. Rear repair left those splits unchanged. Repair
at the split site prevented each through the tested move. The copy had
three visits there during the detour against zero for the original in
both cases. Exploratory common feature. Repeated script matched bytes.

2026-12-18 20:37 NZDT · 685890a8 · decision. Retain both failed predictions
and scope NR-20261218-rear-square to these interventions. Fresh notebook
run preserved all earlier outputs. PROPTEST_RNG_SEED=20261023 cargo test
--release --locked -j 3 and Jekyll build and link checks passed.

### 2026-12-18 20:43 NZDT · Detour geometry · intent

36b690083b7912a00409ad495ad7465c967022a3. Listed entries and checked
predicates. `rg -il 'LLRLRL|RLRLLL|reunion|erasure|detour|extra visits|additive laws' notes/pruning-index/entries`
matched NR-20261218-rear-square (skip duplicate rear repairs),
NR-20261022-additive-laws-order-blind (skip mining for differences),
NR-20261205-excursion-linear-scale (different panel),
NR-20261218-bounded-passage-delays, NR-20261218-positive-speed-retrieval
and NR-20261218-record-time (infinite objectives, skip). Run the two
saved first splits and local edits below only. The frozen F2 check
`uv run --frozen --offline experiments/_lib/lawmod.py LLRLRL RLRLLL --family F2`
gave equal factors 2,2,2,12,12. Both split squares start on R,L,R,L
in the cyclic table. The recorded visit gaps 4,4 vs 8,4 already rule
out one identical time-labelled path with that square distinguished.

Hypothesis. The third departure from the eventual split square turns
right and routes the copy into the reunion. Predict for both originals
that the copy takes exactly one more step after that departure to
reach the common pose (count the departure separately). Test whether
that route is compulsory by changing the common board immediately
before the first divergent update. Keep the erased site fixed. Try
each other site read by either ant through the baseline second split,
all five alternative colours, one site at a time. No RNG. Use 64 moves
including the divergent one, one CPU. Check paths against an independent
oracle. Call the offset of first equal pose M (divergent move ends at
+0), the next opposite-turn site S, and the copy minus original
departures at S before reunion D. Censor missing events.

Predict in each neighbourhood at least one M=17 with D≠3 and at
least one D=3 with M≠17, requiring an observed next split in both.
Also check whether witnesses preserve S and the reunion pose. Inspect
the return loops and the simultaneous approach directly. As a control
at the observed reunion set only the copy's S colour to original + k
modulo six, k=0..5. Predict opposite turns for 1,3,4,5 only.
These artificial restarts need not occur on the unmodified runs.

2026-12-18 20:44 NZDT · 885af12b · observation. I overlooked the
absolute times when reading the gaps. The one-more-step conjecture
already fails for RLRLLL in reunion.json (190469 to pose 190474 leaves
four moves after departure) and holds for LLRLRL (29260 to pose 29262).
Count this as a retrospective check. Keep the edit and phase tests
unchanged. The shared .venv had a Linux layout, so I used the existing
Windows target/record-env and target/record-cache for frozen uv.

2026-12-18 20:45 NZDT · a9da60fa · observation. Ran
`uv run --frozen --offline experiments/active/2026-12-record-speed/scripts/detours.py`.
Both registered separations found. Of 105 and 80 edits, 2 and 8 gave
M=17 with D≠3, 2 and 4 gave D=3 with M≠17. No first match in 37 and 17,
a meeting but no next split in 1 and 2. All phase checks gave RLRLLL.
The copy departs S at 8,12,16 vs 1,9,13. In the latter (-274,138)
0→3 keeps those times, pose and S while delaying M by four. The
M=17 counterexamples change which square is read next or its history.
Ask whether fixing the original path and S would force the count.

### 2026-12-18 20:45 NZDT · Holding the next split fixed · intent

f9a082f6f15ca483d4023039743797a375d184e0. Rechecked the 20:43 search
with `|path enumeration` appended. Same six IDs and decisions, no
change in the index. Run a different conditioning test for the same
two pairs only. The one-site examples could simply redirect the heads
to another square. Freeze the original's entire read sequence through
its next split inclusive by freezing all those sites at restart.
Keep the same mark erasure. Allow arbitrary colours elsewhere, common
to both boards, no RNG. Predict for **each** pair that some legal copy
first meets at the identical pose and +17 and first splits again at
the same update and site S, yet visits S just once before reunion.

Enumerate at most 2^17 copy turn choices after the initial forced move
through the reunion. Count distinct paths, with no weight for the
number of boards that realise them. Filter by consistency of successive
reads on each site, first equal pose, then the prescribed common moves
and opposite turn. Compare with the unrestricted count at reunion
before requiring the subsequent split. Replay a realising assignment
for every surviving reunion path with the existing oracle. Report the
fewest changed initial sites among witnesses. These counts are exact
within the stated conditions and give no sampling frequencies.

2026-12-18 20:47 NZDT · e98a1c9e · observation. Ran
`uv run --frozen --offline experiments/active/2026-12-record-speed/scripts/fixed_split.py`.
LLRLRL has 50 legal reunion paths. Of these 42 with one visit and
one with three preserve the split. Minimum three initial site edits
for one visit. RLRLLL has one legal reunion path even before checking
the subsequent split. The sweeper prediction failed. Its copy's
first step lands on S, and the original sees R,L,R on the reunion
square and R,L directly west of the mark. These force much of the
copy's prefix even without the read colours.

### 2026-12-18 20:47 NZDT · Which colours matter? · intent

e98a1c9eee6c839d0a749529d0f0d013805d4181. Repeated the index check
adding `path enumeration|phase constraints` to the 20:43 terms, same
six matches, predicates and decisions. Use the same two searches,
now keep only the original **turns** through the second split and
the same erasure (including mark colour). Allow every common initial
phase consistent with those turns. Predict the RLRLLL copy still has
to visit S at departures 1 and 9, and exactly one path survives the
reunion and next split. Count by visit multiplicity. For each rule
find the smallest subset of the original's read sites (excluding the
mark) whose exact phases force three visits among the paths already
consistent with both events, or explain why none can. Check each
surviving pair with an actual board. Same finite budget, no RNG.

2026-12-18 20:48 NZDT · 2fc74c4d · observation. Ran
`uv run --frozen --offline experiments/active/2026-12-record-speed/scripts/turn_constraints.py`.
Both turn-only predictions held. Two sweeper paths reach the reunion,
both visiting S at 1,9,13. One retains the next split. No extra
phase locks required. For LLRLRL all 50 legal paths can retain both
events and only departure 16 is compulsory at S. Even all original
read colours allow one visit. Independent branching reproduced the
fixed-read counts. Hand check for the sweeper from departure 10
reduces the last approach to three orders of two south and one north.

2026-12-29 06:42 NZDT · 3b9222e · intent. Compare Oliver Boersma’s
[Steady.lean](https://github.com/oliverboersma/langtons-ant-4x4/blob/5596abe20bf15174450d7d2b05ef32931a3fd680/lean/Steady.lean)
with §§1–2, check which conclusions it covers and identify further
proof obligations. No simulations or changes to the registrations.

2026-12-29 06:44 NZDT · cebc851 · observation. Verified Git blob
4222b98c0a8e6dd9df3f23b5cbc180d3b25520e0 at Oliver’s revision above.
`lean +leanprover/lean4:v4.35.0 target/steady/Steady.lean` exited 0.
All five axiom reports list propext, Classical.choice and Quot.sound.
The formal bound is on current coordinates. Check the conversion to
the largest displacement from the initial position through time t.

2026-12-29 06:45 NZDT · cebc851 · observation. Compiled the same source
to Steady.olean and checked [SteadyRadius.lean](scripts/SteadyRadius.lean)
with Lean 4.35.0, using the [replay recipe](REFEREES.md#lean-replay).
`steadyRadius` passed with the same three axioms. This closes the
change of observable for arbitrary initial positions.

2026-12-29 06:49 NZDT · 94d9809 · decision. Prioritise the strip
entry-list proof because the last-entry equality can feed Boersma’s
`certificate` directly. The uniform period bound needs witnesses
retained inside one record block. The memory profile needs the
intermediate tile states. Recorded these distinctions and the separate
open problems in [proof priorities](../../../notes/open-questions-hypotheses.md#proof-priorities).
No new measurements. The locked release suite passed with
`PROPTEST_RNG_SEED=20261229 RAYON_NUM_THREADS=2 cargo test --release --locked -j 2`.
