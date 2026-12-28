# Can a finite ant sustain aperiodic drift?

**29 December 2026.** Oliver Boersma formalised the positive-speed
theorem in [Steady.lean](https://github.com/oliverboersma/langtons-ant-4x4/blob/5596abe20bf15174450d7d2b05ef32931a3fd680/lean/Steady.lean).
It takes only a positive limsup of displacement divided by time to
force a highway. His proof also gives a rational limiting velocity
for every finite start. [Replay directions and scope](REFEREES.md#lean-replay)
cover our Lean check and the passage to the running maximum in
[the original argument](PROOF.md). The questions below were registered
before this formalisation.

Started 2026-12-18 19:49 NZDT at 68aaee2e, including 39bad77b.
Deductive target, before measuring anything on traces. Prove that
positive limsup displacement divided by elapsed time forces an eventual
translating highway. Try to defeat this with sparse deep excursions,
without assuming a fixed target, strip, or limit direction.

## Pruning-index preflight

At 68aaee2e76979485c78151d5e44596b434b32671 ran `git rev-parse HEAD`,
`rg --files notes/pruning-index/entries`, inspected all titles and
membership predicates and ran `rg -ni 'LLRLRL|crossing sequence|ballistic|aperiodic|retained radius|square-ring|RLRLLL|RRLL' notes/pruning-index/entries`.
NR-20261218-bounded-passage-delays rules out a bounded design. Skip that
search, keep the port as a control. NR-20261022-additive-laws-order-blind,
NR-20261025-crawler-window-single-letter, NR-20261205-excursion-linear-scale
and NR-20261026-wall-vs-memory-no-wall-porous address laws, mutations,
boundary times or noise. No matching exclusion for the unbounded geometry.
Proceed with analysis and small controls. No census rerun.

## Registration · 2026-12-18 19:54 NZDT, a5d68ed0

[Deductive result](PROOF.md). The proof requires no sampling. Try to
catch mistakes with a separate trace analysis. Use the archived sparse
c1_ant simulator and verify its inputs and poses. No RNG for ant starts.

* For reads at 0,…,H−1, link consecutive visits a < b if the departure
  at a writes nonzero. At each pre-read cut a < t ≤ b, measure number
  of links, farthest Manhattan distance, largest full return span b−a,
  and overlap (sum of unordered simultaneous pairs over cuts). Count
  unread initial colours separately, and report the number of live
  writes still unresolved at H. Compare H and H/2 on identical cuts.
* Gate on exact agreement with brute force at every cut on short
  synthetic paths including erasure, overlapping intervals, straight,
  out-and-back and random walk. Check censor monotonicity. Validate the
  archived seed against the Lean table and six-cell poses against the
  paper. No fit, no distributional inference. One CPU, under a million
  ant updates. Stop on gate failure and record repairs.
* LLRLRL paper seed and seed plus compact program 01101001 (j from
  zero, see paper §5), H=65536. P1. For pure at t=23000,…,23999
  the three link statistics repeat after 220 and the radius is < 32.
  For the program at pre-slot cut 22621 there are exactly eight
  observed pending seed cells. Predict the program breaks at least
  one of the three equalities at lag 220 within that same window.
  Predict no difference between H/2 and H for either run on that window.
* RLRLLL ideal C(2,0), H=131072. P2. The triple joins in PROOF §5
  through H match. On cuts [H/4,H/2) the minimum witnessed radius
  exceeds the maximum pure-window radius, and extending H/2 to H raises
  at least one radius. A single failure rejects the respective conjunct.
  Inspect overlap and span descriptively. No other specs or exclusions.
  These tests check the instrument and finite predictions, never
  classify unknown tails. The census archive already supplies the
  growing sweeper (Q8) and warns of board-induced false positives
  (Q19). No long open-ended candidate search is needed.

### 2026-12-18 19:55 +1300 · 3b52751c · decision

Concurrent work appeared during the investigation. Repeated the index
listing and same search (rg -il with the original expression) at
3b52751c9906abc38d11d535c0364a33133ce375. Same hits plus
NR-20261218-positive-speed-retrieval. Its [tilted-cut proof](../../archive/2026-12-05-llrlrl-highway/FORWARD-SPEED.md)
agrees with the record argument in the plane. The review's two-entry
example has unbounded transverse offsets, outside the strip bound.
Skip positive-speed searches. Keep P1/P2 unchanged as finite controls
and examine the stronger rate bound separately.

## Results and reproduction

[Proof](PROOF.md) §§1–3 give the record argument and strip bound. For
a non-highway the time to advance N new levels beyond a blank half-space
is Ω(N log* N), or Ω(N log N) in a fixed strip. Thus every finite-seed
ant has a velocity. If nonzero it comes from a translating highway.
Sections 4–5 separate that statement from unbounded sublinear motion.
The prepared RLRLLL seed gives an autonomous example with increasing
delays. Section 7 gives a post hoc proof of Θ(√t) live writes, radius
and largest return span at every late cut on that example.

Registration f8bdbfd8fddafdab4fa4a110cf079e6ad24b11b7.
Code e24c7adcd3b0b8f62156ada5eb3d0c07f41929bd. From repository root,
Windows CPython 3.12.11, locked uv environment. A separate project
environment under target/ was used due to local permissions.

```text
uv sync --frozen
uv run --frozen experiments/_lib/lawmod.py LLRLRL RLRLLL --family F2
uv run --frozen experiments/active/2026-12-record-speed/scripts/controls.py
```

The last command writes [controls.json](results/controls.json) if absent,
otherwise requires byte equality. It records SHA-256 of LF-normalised
inputs including the archived simulator and literal seed rows. The only
RNG is Python Random(20261218) for 64 synthetic walks. No new walker.
The instrument [memory.py](scripts/memory.py) accepts any list of
(position, written symbol) pairs starting at time zero. Supply the
initial nonzero positions to cuts(). The five lazy heaps for signed
coordinate extrema and return spans take O(H log H) time and O(H) space.
The run is small enough for full regeneration with no checkpoints.

| One deterministic start per row | Cut window, end excluded | Live count | Radius | Span | Pair-cuts |
|---|---|---:|---:|---:|---:|
| LLRLRL pure | 23000–24000 | 25–42 | 6–15 | 252–252 | 484395 |
| LLRLRL program | 23000–24000 | 25–60 | 6–19 | 252–480 | 648492 |
| RLRLLL ideal | 32768–65536 | 243–610 | 56–150 | 3036–5804 | 2680038875 |

Pair-cuts sum count choose two across the window. Unequal lengths
preclude direct comparison of totals. All 67 synthetic cases passed
the oracle at both horizons. Archived poses and the literal Lean seed
agreed. P1 held, with 0 and 730 lag mismatches out of 1000 respectively,
0 and 8 pending initial colours at slot entry and no half-horizon
disagreements. P2 held at all 24 joins including the start. Longer
follow-up raised the sweeper radius at 751 cuts and count and span each
at 5446. No between-seed SD exists for individual fixtures. Cuts are
dependent. No fitting, statistical classification or falsification
harness run. The infinite conclusions use proofs. The archived Lean
result applies to the ideal board. The original run used the archived
statement. The December referee pass below rebuilt the dependencies.

### Censoring

links() gives every nonzero write its first subsequent read or None.
At cut t, unresolved counts only departures before t with no read by
H−1. Their spans exceed H−1−a if ever completed. For the infinite
self-written live count, the observed count is a lower bound and adding
unresolved gives an upper bound. For the radius one can additionally
take the maximum distance to any such censored site as a worst case.
No finite upper span follows in general. Seed discoveries through H−1
are counted separately until and including their first read. For the
full retained board include these initial sites and allow any still
unread at H in the upper bound. A completed nonzero read certifies a
symbol dependency for the colour trace, even when its turn equals
the blank turn. None of these lower bounds can certify absence of
later returns. The pure highway alone leaves 7470 unresolved writes
at H. A short extension giving identical answers is no general cure.

### Remaining questions

Can LLRLRL itself escape sublinearly without repeating? Can any L/R
rule carry a growing counter in a fixed strip, or with o(j) maximum
passage radius by target j? The proof leaves these open. The general
one-head counter in §4 illustrates the strip time scale. Its transitions
are outside the ant model. The separate speed signature above remains
active. See NR-20261218-record-time for quantitative exclusions.

## Re-entry erasures · registration

2026-12-18 20:15 NZDT · 0199dbc858b57dc9b84aeda060002a484edc408d · intent.
Listed entries and reviewed predicates. rg -il
'LLRLRL|RLRLLL|tilted|crossing|retrieval|record.time' notes/pruning-index/entries
matched NR-20261218-record-time, NR-20261218-positive-speed-retrieval,
NR-20261218-bounded-passage-delays and NR-20261205-excursion-linear-scale.
Skip excluded constructions and the unrelated duration panel. Run finite
half-plane erasures on the three named controls only. This directly probes
the separation argument, distinct from counts of live writes at time cuts.

Use h = u + s y, u = x for the column walker and six-cell LLRLRL,
u = −x for ideal RLRLLL. Use s = 0, ±1/4 and h ≥ m for m = 32,
64, 128, 256. Control through completing 384 columns, ants through
65536 and 524288 updates respectively, no RNG. Count entries K before
the horizon. Within each episode measure the greatest Manhattan distance
from entry to a site first read in this episode with nonzero colour,
default zero. R is the maximum over observed episodes, R2 over the first
two. Cuts beyond initial support ensure these marks were written during
earlier episodes. Include the last episode only through the observed reads.

Gate the column machine against explicit column paths and writes. For
each positive R replay the earliest maximising episode with all prior
marks beyond R erased (must match through exit or horizon), then beyond
R−1 (must disagree on a read). Record whether the latter changes motion.
Stop on oracle failure. Predictions on each listed level unless specified:

* Column control vertical K=2, R=R2=m+1. Both tilts yield K>2 and
  R2≤10 at m=256. No prediction that either rational tilt is generic.
* Pure LLRLRL R≤32 throughout. Ideal RLRLLL vertical R>50 at m=256
  and larger there than at m=32. Compare tilted cuts descriptively.
  A failed bound rejects only that finite prediction.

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

### Single-site follow-up · 2026-12-18 20:17 NZDT

Post hoc choice after the radial test. Take just the two ants at vertical
level 256, same horizons and earliest maximising episode. At entry erase
only the first cell whose read changed at R−1. Predict the first changed
move is at exactly the radial offset (logical check), and the pose still
differs 4096 steps after the changed move for both starts (new prediction).
Compare poses at equal times, no phase alignment. Count re-encounters of
the same pose in that window descriptively. Independently check all
unmodified steps to the end of this window. No inference about eventual
recovery.

### Erasure results · 18 December 2026

From the root with locked CPython 3.12.11 on Windows, one CPU, no RNG.
The two commands check exact bytes if the outputs exist. Outputs carry
LF source hashes or the hash of the radial input. Registration 5427d018,
radial code ef6482da, follow-up registration and radial output 0ef2a956,
single-site code 4251ef9e, both data files at b7d04132.

```text
uv run --frozen --offline experiments/active/2026-12-record-speed/scripts/erasures.py
uv run --frozen --offline experiments/active/2026-12-record-speed/scripts/single_mark.py
```

The [column example](../../archive/2026-12-05-llrlrl-highway/FORWARD-SPEED-REVIEW.md)
matched the closed-form oracle at every update through 384 columns
(149761 steps). On all [36 lines](results/erasures.json) the earliest
maximising episode replayed exactly at R. Reducing the radius by one
changed a read and then a move, sometimes on the same update. R is
minimal for this colour trace under radial erasure because the first
visit to each site reads its entry-time colour. For a smaller radius
that omits a required mark, identical reads up to that visit would
force the head to the same site and a different read.

| Vertical cut level | 32 | 64 | 128 | 256 |
|---|---:|---:|---:|---:|
| LLRLRL R | 13 | 13 | 13 | 13 |
| RLRLLL R | 92 | 118 | 160 | 242 |
| Column R | 33 | 65 | 129 | 257 |

At 256 the column walk entered 2, 88 and 53 times for s = 0, −¼ and
+¼ respectively. Tilting can hide the long read if only the first two
entries are examined. All registered inequalities held. The largest
LLRLRL radius across all slopes was 13. RLRLLL's 242 is measured from
the entry point, not projected retreat from a record.

For [single erasures](results/single_mark.json) at entry 29215 and
187900, LLRLRL read the erased (264,−264) at update 29244 and RLRLLL
read (−272,136) at 190456. Both changed direction immediately. Baseline
pose and read checks against visit counts and complex rotations passed.
Both differed in pose at +4096 as predicted, despite 7 and 8 pose
matches respectively in [1,4096] after the altered move. First match
+17 in both was exploratory. No claim of permanent damage or recovery.

One start per fixture. No between-seed SD, no independent sampling of
cuts. The maximizing episode was still open at the horizon for 34 of
36 rows. Maxima are lower bounds for longer runs. No asymptotic claim
or falsification verdict follows from the simulations.

## 18 December 2026 · Referee revisions

[Review and response](REFEREES.md) covers the two independent proofs,
the failed counterexamples and the [Lean checks](scripts/check_joins.sh).
The original review status above describes the first run. The archive
was subsequently rebuilt in isolation. [Revised proof](https://github.com/timClicks/turmite-autoresearch/blob/a0a2fb728da55bb8eeaf0fd5943293493ce16589/experiments/active/2026-12-record-speed/PROOF.md).

* For each fixed machine, the traces above any fixed positive rational
  speed threshold can be listed in principle, allowing all finite seeds
  and initial states. The bound concerns representatives, not the time
  a given seed takes to reach one.
* Every ninth new westward record of the ideal sweeper gives the exact
  triple pose. In bulk height m and head depth z from its top, live
  count is 2m+2z+O(1) and maximum distance is max(z,m−1−z)+O(1).
  The count needs the tile decomposition. Radius follows from the
  row budget, parity and the window. These are hand deductions, independent of
  the concurrent finite erasure tests.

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

**Both predictions failed twice.** Run
`uv run --frozen --offline experiments/active/2026-12-record-speed/scripts/reunion.py`
(CPython 3.12.11, Windows, registration and code 11629489). The
[replays](results/reunion.json) at 685890a8 show that restoring the
rear colour leaves the next split unchanged in each case. LLRLRL
shared two more moves, then read 2 vs 5 at (264,−266). RLRLLL shared
seven, then read 0 vs 3 at (−272,137). In each pair the original turned
right and the copy left. Restoring that site's original colour at
reunion kept each pair together through that turn. Three extra visits
in each copy during the detour explain the colour differences. One
selected event per rule, no between-start SD or long-run recovery test.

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
