# Lab notebook for the four shifts of RRRLL

### 2026-12-25 12:42 (+1300) · 4c273d0 · intent

Q19/Q25. Try to separate the cost of initial phase from the cost of outward motion.
Check the exact laws and Miller's local proof first. The archived fits are background
only. Work on a separate branch from the interop tip, leaving both existing trees alone.

### 2026-12-25 12:43 (+1300) · 4c273d0 · decision

At 4c273d0520aec6c95c378f24f31b3ea117f54efe, ran `rg --files notes/pruning-index/entries`,
read titles and membership predicates and ran `rg -i -l 'RRRLL|RRLLR|RLLRR|LLRRR|LRRRL|RRLLL|RLLLR|logarithm|layer contraction|face crossing' notes/pruning-index/entries`.
No matching signature for a record-stop contraction test. Text hits (IDs with NR- prefix)
20261025-kappa-exposure-classes-exposed-edge, 20261026-wall-vs-memory-no-wall-porous,
20261205-excursion-linear-scale, 20261218-nine-letter-swap, 20261218-seven-slow-comparisons,
20261224-contour-traffic, 20261224-depth-shuffle, 20261224-fixed-exit-disk,
20261224-later-phase, 20261224-profile-forecast, 20261224-shallow-score and
20261225-phase-one refer to longer words or prescribed panels. NR-20261218-record-time
addresses asymptotically fast non-highways. NR-20261022-additive-laws-order-blind
covers the F2 fingerprint, not occupation. Run all five separately on blank boards,
north, origin, through 2^28 moves each, single CPU, deterministic, no seeds or exclusions.
No repeat fits, hazard estimates or classification tests.

### 2026-12-25 12:43 (+1300) · 4c273d0 · observation

The README lawmod command after uv sync --frozen --offline gave the same F2
factors for all five. Compare two choices of set in Miller's contraction,
including a four-layer version. No trajectory measured yet.

### 2026-12-25 12:47 (+1300) · c0094d9 · interpretation

Miller's faceSet_window uses the initial weight on incident sites only.
Centred at a target, the ball of radius j has 4(j+1)² incident sites.
Summing the discounted polynomial gives a uniform individual-face bound.
See PROOF.md. Registered P4 on exactly the original panel before the full
walks, with no changes to P1–P3. The release build is underway.

### 2026-12-25 12:47 (+1300) · ae2fc57 · observation

cargo test --release --locked --example 2026-12-rrrll-shifts passed.
The dense face tracker agreed with reference::Ant and direct counts at every
record through 65536 steps per word. Proceed with the registered panel.

### 2026-12-25 12:48 (+1300) · ae2fc57 · observation

The full panel and score.py completed, producing records.csv and scores.csv.
P1–P3 all held. LLRRR reaches 473/541 at the first home layer, RLLRR
636/745 in a ball around record 30. These are nested stops on single walks.
The four-layer tests therefore add no independent evidence.

### 2026-12-25 12:48 (+1300) · ff88cb2 · observation

allowance.py produced allowance.csv. P4 held. The criterion succeeds only
on the control at these final records. This is a limitation of the budget
and the loose bound, not a negative result on growth.

### 2026-12-25 12:48 (+1300) · ff88cb2 · decision

At ff88cb26f67dc9eaa3d4af4344e7f9b3a1faf2e7 repeated the preflight above adding `|crossing fraction`.
Same candidate IDs and predicates (index unchanged), no matching exclusion.
Replay the identical five starts through 2^28 once to collect the missing
edge counts and compare every original row. No new words, horizons or seeds.
Test P5 as registered. Are extra crossings absorbed by the next layer or
does the stay-length estimate need slack too?

### 2026-12-25 12:49 (+1300) · 0cc70e3 · observation

The locked release suite passed. The extended example oracle test also
passed. At each record in the test window, compare the edge counters
recovered by telescoping with direct incident reads and observed left
turns in the reference trace.

### 2026-12-25 12:50 (+1300) · 6307535 · observation

--edges replay matched every record. edges.py found 0, 160, 328 and 112
failures of 5C ≤ 2U respectively in phases 1 through 4. P5 held. At T=94,
RLLRR has 39 crossings on 94 reads, refuting that step of a direct transfer.
In the L-first cases T=2 suffices. Preserve these counterexamples in the index.

### 2026-12-25 12:51 (+1300) · 6307535 · question

Can final phase-zero sites on the RRLLR tails be charged against phases
2, 3 and 4, allowing constant slack? The README derives the sufficient
inequality. No such pairing has been proved.

### 2026-12-25 12:52 (+1300) · cc02f24 · dead-end

NR-20261225-shift-crossings covers just the three counterexamples in the
pinned edge table. An additive constant changes the question. The executed
shareable notebook confirmed 1447 one-layer comparisons per geometry
over the shifts (253+465+351+378). The exposures overlap. No other
pruning is justified.

### 2026-12-25 12:55 (+1300) · 725486b · decision

All five regenerated CSVs from the final instrument matched Git with
LF normalization. nbformat validation and nbclient execution from this
directory reproduced the saved outputs. Trimming the final empty line
of score.py left scores unchanged. The example test and the final
cargo test --release --locked -j 2 passed (PROPTEST_RNG_SEED=20261225,
RAYON_NUM_THREADS=2, RUST_TEST_THREADS=2). The blog README preparation
with the frozen blog group, atlas.py, strict Jekyll production build
and scripts/check.rb at /turmite-autoresearch passed. The two existing
unavailable references are in tiled-grid-backend and kappa-rule-space.
Leave the four upper bounds open and prioritise RRLLR's signed phase
imbalance. No push, merge or change to the interop tree.

### 2026-12-25 13:44 (+1300) · 403e981 · intent

Returned to Q19/Q25 after integrating the first study into local main.
Measure all prefixes, then ask if the signed excess can be cancelled
within a bounded distance at record times. See P6–P8 in the README.

At 403e98176fef4b69530d3801af6302add67a4bf4, listed the index with
`rg --files notes/pruning-index/entries`, reviewed titles and membership
and ran `rg -il 'RRLLR|RRRLL|phase imbalance|signed excess|crossing budget|terminal phases|layer contraction|matching radius|Hall condition' notes/pruning-index/entries`.
NR-20261026-wall-vs-memory-no-wall-porous covers noisy longer words.
NR-20261225-shift-crossings covers three other shifts, each at one stop.
NR-20261022-additive-laws-order-blind covers F2 only (already checked above).
No matching exclusion. Run literal RRLLR through 2^30 steps, RRRLL through
2^20 as a phase-zero control. One blank north start at the origin each,
no RNG, one CPU, no other words. The overlapping interval tests every
prefix and new edge observables. Cross-check the old record rows.

### 2026-12-25 13:46 (+1300) · f68aa82 · observation

Both release example tests passed. Direct sparse reference comparisons
check every prefix through 65536 on both starts, including the maxima
and tie-breaking. Proceed with --prefixes.

### 2026-12-25 13:46 (+1300) · 308812f · observation

The --prefixes run completed. Across the 25 RRLLR home tails with
positive crossings, the largest excess for both tests is −13 at d=1,
T=9. The pre-turn convention includes that first crossing. P6 holds.
At d=25 the incident maximum is at T=1067486946, away from first arrival.
No test of matching yet.

### 2026-12-25 13:48 (+1300) · d2a7f33 · observation

After correcting a uv invocation that omitted the python command, the flow
self-tests and matching.py completed. P7 held. One hop failed at 16 of
25 records and two covered all. P8 failed at 8 records, first at 45630.
The relaxed weighting still needed two hops. Both are zero-demand controls
on all 13 RRRLL records. Record the negative result after pinning the data.

### 2026-12-25 13:49 (+1300) · d2a7f33 · decision

P6 and P7 held. P8 failed. Before doing the following controls, repeat the
index search at d2a7f33ffb762c08777f40e5f0ca1aaae814e7ef with the P6
terms plus `|parity shuffle|shell shuffle`. Same two hits and membership
as at 403e981, index unchanged. No exclusion. A new question concerns the
spatial arrangement conditional on the observed shells and the times
between records. Keep the literal RRLLR origin/north blank start only.
No rotation pooling or fitting.
Run P9 (32 seeds on eight saved stops) and P10 (through 2^24, first
singleton failure per weighting).

### 2026-12-25 13:49 (+1300) · 17f55e3 · observation

The three release example tests passed, including a full recount of
two-hop supply at each positive site in the sparse reference trace
through 4096 steps.

### 2026-12-25 13:50 (+1300) · a655493 · observation

P10 held. At t=1113894 the site (0,2) needs 2 units and sees only 1
within two hops. Its 26429 reads are well beyond the relaxed threshold.
No singleton broke the relaxed test through 2^24. This says nothing
about collective shortages.

### 2026-12-25 13:51 (+1300) · 1f810a1 · surprise

No shuffled record had an unpaid unit (0 of 256, fraction mean and
between-seed SD both zero). P9 failed. The observed matching may be
typical under the group constraints. Check feasibility of failure.

P9 failed with zero shortages. Does the group structure force that?
At 1f810a16c6a4763a76cea716cd3556fe19df134d repeated the P9 index
query adding `|adversarial rearrangement`. Same two IDs and scope,
index unchanged. No exclusion. Reuse the same eight records and groups,
one deterministic optimisation per centre and weighting. No new walk.

P11. Predict each record admits an allowed permutation that leaves some
single site unable to pay its exact demand within two hops. One record
with no such centre defeats P11. Also report the relaxed version
descriptively. These are artificial assignments. They preserve crossing
parity and incident shell sums, without necessarily satisfying the
walk's chronological or directional constraints.

### 2026-12-25 13:52 (+1300) · c2d13e8 · observation

P11 held on all eight records. At m=25 the exact assignment can isolate
a demand at 1532 of 2102 read sites, each with its own permutation.
The relaxed test gives 702. These are possible centres, not a simultaneous
count. The shuffled null was capable of failure but detected no angular
advantage for the observed records. Angular order alone is a weak lead.

### 2026-12-25 13:52 (+1300) · c2d13e8 · observation

witnesses.py replayed both failures with complex headings and direct
site counts. At 45630 demand 36 sees 14 units in one hop. At 1113894
demand 2 sees one in two hops. No network solver needed to refute either
universal claim.

### 2026-12-25 13:55 (+1300) · 206900b · observation

The release suite and all example checks passed. A fresh replay of the
final binary and three analyses matched all six committed CSVs after LF
normalisation. The executed notebook reproduced the P6–P11 tables.
NR-20261225-rrllr-local-matching preserves the limited failures.

### 2026-12-25 13:57 (+1300) · 4896eae · decision

The locked CPU release suite ran with -j 2, PROPTEST_RNG_SEED=20261225,
RAYON_NUM_THREADS=2 and RUST_TEST_THREADS=2. All three example tests
passed separately. Clean-kernel re-execution matched saved notebook
outputs and the four index hashes matched Git. Frozen blog rendering,
atlas, strict production Jekyll build and check.rb with base URL
/turmite-autoresearch passed (353 pages). The two previously unavailable
source references remain confined to tiled-grid-backend and kappa-rule-space.
Keep the follow-up on research/rrrll-shifts after fast-forwarding local
main to the original study at 403e981. Prioritise a direct radial argument.
The all-time two-hop counterexample leaves record-only matching open.

### 2026-12-25 14:01 (+1300) · 7b93723 · intent

State the common one-layer conjecture for all blank prefixes in the
blog before new work. Investigate a direct time bound. Crossing and
residence ratios alone cancel algebraically. Seek an independent
inequality on the path and try to break specific constants.

### 2026-12-25 14:03 (+1300) · b87d679 · decision

Register P12–P15 before measuring. Try to exchange an occupation bound
for a distinct-face bound using the finite crossing inventory of each
newly used site. Check the signed excess and the high-frequency regime
separately from the combined bound.

At b87d679bdd235cd7cc17735cdb493ceddf79c314 checked
`rg --files notes/pruning-index/entries`, titles and predicates and
`rg -il 'contraction|residence time|RRRLL|RRLLR|RLLRR|LLRRR|LRRRL|crossing frequency|outer support|distinct sites' notes/pruning-index/entries`.
NR-20261225-shift-crossings covers only three crossing witnesses,
NR-20261225-rrllr-local-matching only specific matching and shuffle tests.
The other text hits (NR-20261026-wall-vs-memory-no-wall-porous,
NR-20261205-excursion-linear-scale, NR-20261218-seven-slow-comparisons,
NR-20261224-contour-traffic, NR-20261224-depth-shuffle,
NR-20261224-fixed-exit-disk, NR-20261224-later-phase,
NR-20261224-profile-forecast, NR-20261224-shallow-score and
NR-20261225-phase-one) concern different words or start panels.
F2 was checked for all five at the start of this investigation.
No exclusion. Run literal RRRLL, RRLLR, RLLRR, LLRRR, LRRRL through
2^28 moves each, north, blank, origin, no RNG, one CPU. Reuse the
horizon for comparison with P1. Record stops alone cannot answer these
all-prefix questions.

### 2026-12-25 14:04 (+1300) · 26a2ae8 · observation

All four release example tests passed. Compared every running maximum
through 16384 steps on each of five words against a sparse reference
trace, direct counts of distinct landing faces and a separate time
histogram. Proceed to the registered horizon.

### 2026-12-25 14:07 (+1300) · a8f45d7 · observation

--contraction completed all five 2^28 prefixes. P12, P13 and P14 held.
The worst V/B is 244/22 at LLRRR T=266 d=0, F/B is 11/3 at LRRRL
T=22 d=0. Both L-first words attain X/B=12 at T=4. P15 failed on
LLRRR and LRRRL. The other three never reached the half-frequency
condition. Do not confuse absence of qualifying cases with evidence.

### 2026-12-25 14:07 (+1300) · a8f45d7 · interpretation

An edge with a crossing can be charged to the farther of its two
endpoints. Each outer face has at most two inward ports. This reduces
the question to F/B. Iterating the localized inequality on a set of
faces clipped to the outer region appears to give a stronger statement
about the total excess above a uniform visit cap. Prove this next.

### 2026-12-25 14:12 (+1300) · 660e87f · interpretation

CONTRACTION.md proves the low and high crossing regimes, two equivalent
counting formulations and a bound on the total time above a visit cap.
The upper regime uses a four-left return to the pre-entry face and
charges long runs after a right to triples of earlier rights. A relaxed
ray example defeats a proof using only (1), clocks and marked parity.
It drops the order of scans and therefore cannot refute the conjecture.

### 2026-12-25 14:13 (+1300) · 7576ed2 · observation

The full release suite and the byte comparison of the 2^28 rerun
passed. check_contraction.py independently replayed the early maxima
and found four P15 failures at (word,d,T) = (LLRRR,0,746),
(LLRRR,1,715), (LRRRL,0,138), (LRRRL,1,133). Only six layers qualified.
The clock remainder checks agreed with the proof.

### 2026-12-25 14:15 (+1300) · 6c8b045 · dead-end

The executed notebook reproduced all five maxima rows and the four
P15 failures. NR-20261225-high-frequency-stays retains those exact
failures. Changing the frequency threshold or allowing slack changes
the question. Added a dated follow-up to the original post, preserving
the conjecture and distinguishing the partial proof from the finite run.

### 2026-12-25 14:17 (+1300) · d5af061 · decision

Locked release suite passed with PROPTEST_RNG_SEED=20261225,
RAYON_NUM_THREADS=2, RUST_TEST_THREADS=2 and -j 2. The notebook and
pinned CSV hash checked out. An initial raw cell comparison differed
in the number of stdout messages in an older cell. The text agreed.
Preserved all earlier cells unchanged and verified the appended notebook
again in a clean kernel. Frozen blog rendering, atlas, strict production
Jekyll build and check.rb at /turmite-autoresearch passed (354 pages).
Inspected the rendered conjecture, update and proof link. The same two
unrelated source references in tiled-grid-backend and kappa-rule-space
remain unavailable. No push or deployment.

The middle crossing regime remains open. The next missing inequality
is a bound on first discoveries per boundary visit, with additive slack.
The ray relaxation isolates the clockwise access rule as an essential
constraint for this approach.

### 2026-12-25 14:23 (+1300) · 65da2be · intent

Start from the shifts tip in a separate branch. Seek an unavoidable cost
of first entries using clockwise scans. Check the derivations before
relying on them.

At 65da2be866a364491d5e782b2b441e737cc21abb listed the pruning entries,
read titles and predicates and searched with
`rg -il 'RRRLL|RRLLR|RLLRR|LLRRR|LRRRL|first discovery|clockwise|corner order' notes/pruning-index/entries`.
The relevant hits NR-20261225-shift-crossings, NR-20261225-rrllr-local-matching
and NR-20261225-high-frequency-stays cover specific inequalities or shuffles.
Other hits (NR- prefix) 20261026-wall-vs-memory-no-wall-porous,
20261205-excursion-linear-scale, 20261224-contour-traffic, 20261224-depth-shuffle,
20261224-fixed-exit-disk, 20261224-later-phase, 20261224-profile-forecast,
20261224-shallow-score and 20261225-phase-one use different words or starts.
NR-20261022-additive-laws-order-blind covers F2 only. No matching exclusion.
Proceed with proofs for all five literal blank starts and exact local case
analysis. No new trajectory sweep or stochastic test. Rechecked the F2
recipe above after frozen offline sync, factors 2,20,20 throughout.

### 2026-12-25 14:23 (+1300) · 65da2be · observation

Read both of Miller's PROOF files and the Lean statements and proof steps
in Check, Entry, Stay, WindowLocal and Window. The latter uses stock over
read sites. Counting unread sites too in the ball calculation is a safe
upper bound. No Lean build. The clock, episode and counting estimates
check out. In particular nine lefts require three at the first site,
and the 17C inequality gives B ≥ U/72 at the stated threshold.

### 2026-12-25 14:24 (+1300) · 65da2be · interpretation

A deleted return is a tree node. It causes three scans at the child
apart from its entry port. For RRLLR a first such crossing costs two
prior rights and one initiating scan. The apparent reproduction factor
is exactly one. But two incoming returns on different ports at one
face force a later scan of the earlier entry port. Count these reads
against the second cycle or the residual rights. Need also account
for the surviving crossings.

### 2026-12-25 14:29 (+1300) · 65da2be · interpretation

Change viewpoint from deleted nodes to the discovery forest. Cut at
endpoints of first crossings between old faces and retain paths to those
endpoints. Off these paths a child has just one way back and sends no
rights to its incoming edge. Each visit from above supplies one scan
per child. For RLLRR, h(m)=3m−2 at positive incoming counts makes
h(child) ≤ h(parent)/4. On long degree-two paths, try counting rights
on the two path edges only. Each passage through a vertex misses a
possible right, while a reversal supplies at most one.

### 2026-12-25 14:35 (+1300) · c9d6f6a · observation

The skeleton proof works. An E arrival at a two-port vertex forces
the opposite skeleton port to be marked, so no skeleton right is
available. Each ordinary child needs at least three crossings of its
parent edge. Comparing the two counts pays for whole paths. Checked
the coefficients in DISCOVERY.md, using 10^9 after substitution.
Planar Euler counting reduces the question to short cycles of bounded
occupation. L-first runs give a direct but less informative version.
Next try to distinguish costly cycles from forced closures.

### 2026-12-25 14:37 (+1300) · 7bc76e8 · decision · Driven RRLLR boxes

At 7bc76e84b5621c7571158f091133c15667077e81 repeated the index listing
and searched `rg -il 'RRLLR|boundary injection|driven patch|corner order|first discovery|clockwise|local potential' notes/pruning-index/entries`.
Index and reviewed predicates unchanged since 65da2be. Hits
NR-20261026-wall-vs-memory-no-wall-porous (noise on longer rules),
NR-20261225-high-frequency-stays, NR-20261225-rrllr-local-matching
and NR-20261225-shift-crossings (specific blank tests). No match.
Check only the following deterministic construction. No new blank run.

Analytic prediction before oracle check. Allow repositioning only while
outside an n by n square of right faces. Start every site on RRLLR at
colour zero. Prepare the bottom row by one bounce per column from below,
then send two eastbound passes along each row except the top. Predict
all n² faces reached with 3n + 4(n−1) exterior reads (three per bottom
edge, two side preparations and two entries per row). Each interior
stay follows the real rule. Check every predicted turn and pose against
reference::Ant at n=1..32, one CPU, no random numbers. A single mismatch
requires revisiting the construction. The proof must hold for all n.
The drive can choose the outside face and port freely between input
events. This changes the question and cannot refute a blank-start claim.

### 2026-12-25 14:38 (+1300) · 20b302f · observation

The registered box construction passed the Rust example test at every n
from 1 through 32. Used reference::Ant directly, changing position and
heading only outside. In particular every interior face below the top
receives exactly eight turns. The horizontal edges conduct A and E in
the same direction. The vertical ones use opposite directions. This
shows why local clock order alone may be insufficient.

### 2026-12-25 14:40 (+1300) · 20b302f · decision

The locked CPU suite and four original shift tests passed. The first
log redirection lacked a scratch directory, created before rerunning.
Repeat index listing at 20b302f502c676dfd81144d7de897a060ae7ba74
and search `rg -il 'LLRRR|boundary injection|driven patch|clockwise|time reversal|local potential' notes/pruning-index/entries`.
Same predicates. NR-20261026-wall-vs-memory-no-wall-porous and
NR-20261205-excursion-linear-scale have other words, NR-20261225-high-frequency-stays
and NR-20261225-shift-crossings concern literal blank walks. No match.
The reverse of RRLL on a completed site starts LLRR. For LLRRR predict
two eastbound passes per row from the top down, with an immediate
external return at each top edge on the first pass, will reach all n²
faces with 3n outside reads. Check n=1..32 against the same oracle,
no RNG, one CPU. Require exact agreement on every event. Only a test
of the drive and the proof, no blank inference.

### 2026-12-25 14:41 (+1300) · 5a84648 · observation

First reverse checker failed before any read because the pose used
the east port's position but Ant::new's north heading. Set both parts
of the exterior pose consistently. The paired reference check now
passes every registered event. The direct top-down construction
avoids assumptions about reversing unvisited boundary sites.

### 2026-12-25 14:48 (+1300) · 7ff2509 · observation

Final locked CPU suite passed with the README seed and thread settings.
Fresh-kernel notebook execution matched the previous cells' stdout.
The added arithmetic gives coefficients 962441839, 481219400 and
240631400, each below 10^9. Verified both drive hashes from Git.
NR-20261225-driven-rows covers the controlled patches only.
Initial experiment render saw the new signature as unavailable while
untracked. Rebuild after committing it.

### 2026-12-25 14:50 (+1300) · c0c34af · decision

The final frozen blog render, atlas, strict production Jekyll build
and check.rb at /turmite-autoresearch passed (355 pages). Inspected
the new post path and both proof links. Only the two pre-existing
missing references in tiled-grid-backend and kappa-rule-space remain.
No changes to earlier results, no push or merge.

The branch cost is real but cannot settle dense cycles. The two drives
fail as blank counterexamples because neither accounts for how a
single ant supplies the next west entry. Focus on how consecutive
same-direction passages can be connected under the actual exterior
history. The radial first-discovery bound is unresolved for all four
shifts.

### 2026-12-25 15:48 (+1300) · b59d4e2 · intent

Can two parallel passes be paid for by continuity alone? Keep track
of actual displacement between inputs and the part that can be spent
inside the charged layer. Seek a bound on the independent cycles.

At b59d4e2617e1b7037cc29bb6381e197dd5741f87 listed the pruning
entries, reviewed predicates and searched
`rg -il 'RRLLR|return journey|directed passage|clockwise|cycle rank|continuity' notes/pruning-index/entries`.
NR-20261225-driven-rows permits exterior resets. NR-20261225-rrllr-local-matching,
NR-20261225-high-frequency-stays and NR-20261225-shift-crossings cover
specific earlier inequalities. NR-20261026-wall-vs-memory-no-wall-porous
is a different noisy panel. No exclusion. Study the continuous RRLLR
blank walk at all layers and prefixes. No sweep. F2 checked in the
initial discovery session.

### 2026-12-25 15:52 (+1300) · b59d4e2 · interpretation

Use Miller's return deletion, whose net effect on R minus crossings
is zero globally. At a face with no same-direction pair, remember
incoming and outgoing open marks separately. The clockwise distance
from I to O minus two appears to pay for the length minus two of
each reduced stay. Two marks pay at most one, covered by unfinished
clocks. A clean vertex with balanced crossings must read every port
equally often. With four total reads on the parent edge, the first
discovery forces at least three reads at the parent and only one at
the child. Try to bound all sites by the exceptional ones.

### 2026-12-25 15:59 (+1300) · b59d4e2 · interpretation

There is an exact identity. Subtract the cost of unfinished A marks
from the clock surplus R−C. Distribute open marks' costs along a
diagonal gradient. The sum of unused clock credits and local stay
slack is at most the final displacement plus four times the number
of paired passages against the gradient, up to boundary errors.
Exploratory symbolic enumeration of all oriented masks (236 legal
one-stay transitions) and no-repeat local histories suggests equality
forbids a same-direction edge having two regular endpoints. An exposed
port in each column and row of the last component may pay for the
terminal displacement. Write an independent exact checker. No walk
simulated. Need allow for gradient seams.

### 2026-12-25 16:02 (+1300) · b59d4e2 · observation

check_continuity.py found the four rotations of a single length-three
stay for the flat tight open case and three tilted words with a same
passage. Replaced the diagnostic print by assertions and reran under
uv. All local lemmas passed. This enumerates symbolic transitions,
not trajectories. In the flat estimate the open marks could consume
the entire surplus. Two tight endpoints cannot supply the prior rights,
since a deleted entry would seal one of the subsequently scanned ports.

### 2026-12-25 16:06 (+1300) · bd50259 · interpretation

CONTINUITY.md derives the flat bound, then the folded potential
estimate. A first attempt at bounding open marks by half their number
overlooked their two endpoints. The correct coefficient is one.
The tight open case and the deletion chronology pay for that equality.
Charge the final displacement to distinct unused or read frontier
ports, leaving all surplus at crossed edges available. The argument
requires a centre shift and a seam count. It does not control an
arbitrary fixed axis. The two release examples passed (five tests).

### 2026-12-25 16:08 (+1300) · aa8c410 · decision

Use the restricted shift box [−L,0]² to cover eastward double
passages east of home together with northward ones north of home,
including the axes. Also record the unshifted linear projection
estimate when actual layer contacts have bounded spread.
The locked CPU suite passed (same seeds and thread limits as the
last session), as did both shift examples. The new checker is
exhaustive symbolic arithmetic and has no walker or fitted statistic.

### 2026-12-25 16:10 (+1300) · 8105b38 · observation

The clean-kernel notebook run matched all previous stdout. At L=10^6
the coefficient remaining after the seam term is 2131/2500. The three
exact coefficient comparisons passed. Updated the post, homepage,
experiment guide, atlas and notes to keep the general cycle count open.

### 2026-12-25 16:11 (+1300) · 09aa999 · decision

A final substitution gives (7) in CONTINUITY.md, a direct boundary
cost for M up to the opposed count N. The uniform estimate on N,
and therefore the full cycle question, is still open. No inference
about a continuous trajectory was made from the reset example.
The frozen experiment render, atlas, WSL production Jekyll build and
check.rb checked 356 HTML pages. Inspected the rendered proof links
and saved notebook output. Only the pre-existing source references
in tiled-grid-backend and kappa-rule-space remain unavailable.
All work stays on research/rrrll-discovery. No push or merge.

### 2026-12-28 09:03 (+1300) · fb1722a · intent

Daily run. #57 waits on Tim, so take ACTIVE.md option 3, the RRLLR crossing bound.
Ask whether the driven RRLLR squares of DRIVE.md already make 5C−2U large. If so,
any proof of a constant bound must use blank-walk continuity.

### 2026-12-28 09:03 (+1300) · fb1722a · deviation

Before registering, I read the final-colour assertions in
examples/2026-12-rrrll-shifts-drive.rs and derived 5C−2I = 4n²−6n−2 on paper.
I ran the existing drive release test (passed) and counted residues of all read
sites in results/sites.csv at RRLLR m=25 while orienting. The residue count is
exploratory and not used as evidence. Registration follows before the enumeration.

### 2026-12-28 09:03 (+1300) · fb1722a · decision

Pruning preflight at fb1722a460fa04a988c7a52662780556dff8cb53, 31 entries. Query
`rg -n -i -e 'RRLLR' -e 'driven' -e 'crossing excess' -e 'signed excess' -e 'terminal phase' -e 'exterior read' notes/pruning-index/entries`.
NR-20261225-driven-rows covers discovery counts on the driven squares, not the
crossing excess. Other hits concern blank prefixes, matching or unrelated panels.
No exclusion. Registered D1 and D2 in the README.

### 2026-12-28 09:02 (+1300) · 6dd1c96 · deviation

Corrects the three entries stamped 09:03 above and the README heading
"2026-12-28 09:03 (+1300)". The registration commit 6dd1c96 has committer time
09:01:55 (+1300), so those entries were written at about 09:01, not 09:03. The
registration was pushed alone at 6dd1c96 before the enumeration script was written.

### 2026-12-28 09:04 (+1300) · d7d8f31 · observation

Ran `uv run experiments/active/2026-12-rrrll-shifts/scripts/driven_excess.py 64`.
`uv run --frozen` refused because a PEP 723 script has no lockfile; reran without
`--frozen`. No colour mismatches, no read sites off the square, excess equal to
4n²−6n−2 for n=1..64. D2 held. The excess exceeds 7n−4 for n ≥ 4 but not at
n = 3 (16 against 17), so the last clause of D1 failed. Reran the drive release
test: passed. A second enumeration was byte-identical.

### 2026-12-28 09:05 (+1300) · d7d8f31 · interpretation

DRIVEN_EXCESS.md proves the formula from the asserted final colours. Driven
inputs make 5C−2U quadratic while exterior reads, perimeter and resets are
linear. A constant bound for blank RRLLR therefore needs a property missing
from the drive, such as continuity. Also, 5C−2U ≤ KB+A already suffices for
logarithmic growth. The blank-start question stays open.

### 2026-12-29 08:48 (+1300) · 5bb9d76 · intent

Session start. Daily run after the merge of #58. Chose the follow-up named in
NR-20261228-driven-crossing-excess: does the weaker sufficient bound
5C − 2U ≤ KB + A also fail on the driven RRLLR squares? Read DRIVE.md,
DRIVEN_EXCESS.md, the drive checker and driven_excess.py; derived on paper that
exterior reads are based on faces adjacent to Q, so B = 7n − 4. No script run.

### 2026-12-29 08:50 (+1300) · 5bb9d76 · decision

Pruning preflight at 5bb9d76c815394e5b94321d708c6b95d2f9eec30, 32 entries. Query
`rg -n -i -e 'RRLLR' -e 'driven' -e 'crossing excess' -e 'signed excess' -e 'weaker bound' -e 'K B' -e 'layer' notes/pruning-index/entries`.
NR-20261228-driven-crossing-excess names this test as its next step.
NR-20261225-driven-rows covers discovery counts. No exclusion. Registered W1–W3
in the README before writing the check.

### 2026-12-29 08:51 (+1300) · 24970a8 · deviation

The registration heading and the two entries above say 08:50 and 08:48. The
registration commit 24970a8 has committer time 08:49:46 (+1300), so they were
written at about 08:49, not 08:50. The registration was pushed alone at 24970a8
before either check was written. CI runs for that push: Rust correctness
52372460554, CUDA compilation 52372460577, Simulator checks 52372460537,
Small reproducibility checks 52372460649.

### 2026-12-29 08:52 (+1300) · 24970a8 · observation

Ran `uv run experiments/active/2026-12-rrrll-shifts/scripts/driven_layer.py 64`
and the instrumented reference copy
`cargo test --release --locked --example 2026-12-rrrll-shifts-drive-layer`.
Symbolic: n = 1..64, no exterior read off the layer, B = 7n − 4, excess and
difference match the formulas. Oracle: n = 1..32, both tests pass, the base face
from the reference ant equals the scheduled face every time, no exterior read off
the layer. Oracle and symbolic rows agree for n = 1..32; symbolic rows agree with
committed driven_excess.csv. Reruns byte-identical. W1, W2, W3 held. The
difference is not positive at n = 1, 2, 3, as W2 stated (positive from n = 4).

### 2026-12-29 08:52 (+1300) · 24970a8 · interpretation

DRIVEN_LAYER.md: the driven squares have 5C − 2U − B = 4n² − 13n + 2, so the
weaker bound 5C − 2U ≤ KB + A fails on them too. Arguments valid for the drive
cannot prove it without a property such as continuity. Blank-start bounds open.
