# How much time does a shifted RRRLL ant spend near a new record?

## Question and registration

2026-12-25 12:43 (+1300), base 4c273d0. Q19/Q25, following the
[slow cohort](../2026-11-survivor-slow-growers/README.md#2026-12-25--what-is-now-known-about-rrrll).
Use RRRLL at uniform phase 0 as the positive control and phases 1 to 4
(RRLLR, RLLRR, LLRRR, LRRRL). The last two appear as RRLLL and RLLLR
under reflection in the census. Run the actual rotations so the right face
always has the same meaning. F2 factors are 2,20,20 for each. See recipe below.

In east/south coordinates take the NW corner of the face on the right of
the incoming edge. Start at face 0. Face graph distance equals the maximum
coordinate difference. At **each first hit** of face radius m by time 2^28,
stop at T, count pre-turn faces at times 0 to T−1. Let H(d) count distances
at least d from home and B(j) count distances at most j from the hit face.

* P1. For every shift, 50 H(d) ≤ 49 H(d−1) for 1 ≤ d < m.
* P2. For every shift, 50 B(j) ≤ 49 B(j+1) for 1 ≤ j < m.
* P3. Allow local bursts. On both tests replace one layer by four
  (d−4 for 4 ≤ d < m and j+4 for 1 ≤ j ≤ m−4), keeping 49/50.
  Predict no violation on either test for any shift.

One strict reverse inequality fails the respective prediction. Check each
applicable pair separately. A zero denominator has zero numerator. Use integer
comparisons. If either four-layer condition holds forever, iteration from
H(m−1) ≥ 1 or B(1) ≥ 1 forces logarithmic spread as an upper bound.
The motivation is that early crossings may redistribute motion locally while
leaving the cost of supplying the next few layers intact. A competing mechanism
is a burst sustained by newly available left turns on a growing set of sites.
Miller's phase-zero argument predicts both unit tests for the control.
Do not infer a universal bound from finite success.

## Pruning-index preflight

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

## Recipe

```sh
uv sync --frozen
uv run --frozen experiments/_lib/lawmod.py RRRLL RRLLR RLLRR LLRRR LRRRL --family F2
```

## Additional registration before the panel

2026-12-25 12:47 (+1300), c0094d9. [Expanding balls](PROOF.md) give an
area-independent allowance K_p(j). P4 asks whether even the largest record
reached by each walk at the budget has B(j) > K_p(j) somewhere in
1 ≤ j ≤ floor(m/2). Predict yes for phase zero and no for each rotation,
since even the centre allowance for a shift approaches a million ticks.
A single different verdict fails the prediction. Report the largest signed
excess and its radius. This is a check on the usefulness of the sufficient
condition at this budget. It cannot test its eventual validity. Same inputs
and preflight, no new sweep.

## 2026-12-25 12:48 (+1300) · Follow-up on the crossing count

P1–P3 held at all recorded stops. Before replaying, distinguish the two
steps in [Miller's proof](https://github.com/josh150/rrrll-logarithmic-growth/blob/a113641a1e73fc54e25b547cce4722e2f3e37c6a/PROOF.md).
For each original unit pair (S, S⁺), let C count left turns on edges incident
to S, I count all reads there, V count time in S and U time in S⁺.
Test 5C ≤ 2I, 5C ≤ 2U and 20V ≤ 49C. The last two imply 50V ≤ 49U.
The first inequality is stronger than the second because I ≤ U.

P5. Predict 20V ≤ 49C in every case (parity survives all shifts).
For the middle inequality predict no exceptions for RRLLR, but at least
one for each of RLLRR, LLRRR and LRRRL, pooling both geometries per word.
RRLLR initially requires two rights and might have enough spare reads in
the next layer. In both L-first rotations the first two moves already give
two crossings at radius two, a known check, not a blind prediction.
Report the stronger first inequality descriptively. Require zero violations
of all three for RRRLL. One wrong word verdict fails P5.

At ff88cb26f67dc9eaa3d4af4344e7f9b3a1faf2e7 repeated the preflight above adding `|crossing fraction`.
Same candidate IDs and predicates (index unchanged), no matching exclusion.
Replay the identical five starts through 2^28 once to collect the missing
edge counts and compare every original row. No new words, horizons or seeds.

## Results at the registered horizon

2026-12-25 (+1300). P1, P2 and P3 held. The largest ratios below are
exact counts. The pair counts apply **per geometry**. The four-layer test
is redundant once both one-layer inequalities hold.

| word | records | unit pairs | four-layer pairs | largest H(d)/H(d−1) | largest B(j)/B(j+1) |
|---|---:|---:|---:|---:|---:|
| RRRLL | 22 | 231 | 171 | 86387227/111093145 | 855169/1600455 |
| RRLLR | 23 | 253 | 190 | 259565/333071 | 6423/11899 |
| RLLRR | 31 | 465 | 378 | 3567/4246 | 636/745 |
| LLRRR | 27 | 351 | 276 | 473/541 | 852/1063 |
| LRRRL | 28 | 378 | 300 | 83/104 | 78/112 |

[First hits](results/records.csv) · [scores and worst cases](results/scores.csv).
P4 also held. At the largest record per walk the [sufficient test](results/allowance.csv)
passed on RRRLL only. On RRLLR even the least negative margin was −990333.
The individual-face bound in [PROOF.md](PROOF.md) is too loose to explain
these records. No failure of the asymptotic claim follows.

### Why RRLLR is the next proof target

P5 held. Of the combined unit comparisons, these many violated each inequality.
The two geometries can overlap. See [per-set counts](results/crossings.csv)
and [full replay](results/edges.csv). The replay matched every first-hit row.

| word | comparisons | 5C > 2I | 5C > 2U | 20V > 49C |
|---|---:|---:|---:|---:|
| RRRLL | 462 | 0 | 0 | 0 |
| RRLLR | 506 | 0 | 0 | 0 |
| RLLRR | 930 | 919 | 160 | 0 |
| LLRRR | 702 | 702 | 328 | 0 |
| LRRRL | 756 | 752 | 112 | 0 |

RLLRR at T = 94, m = 3, d = 1 gives V = 67, U = I = 94,
C = 39. Thus 5C = 195 > 188 = 2U while 50V = 3350 < 4606 = 49U.
Both L-first words already fail the crossing inequality at T = 2, m = 2,
d = 1 with V = 1, C = I = U = 2. These exact counterexamples rule out
copying that intermediate inequality unchanged to all four starts.
The combined contraction has room because the ant spends less time per crossing.
Even RRLLR cannot use the original sitewise proof. Four reads RRLL give
two crossings. The observed cancellation on larger sets needs explanation.

For RRLLR let n_i count the **read** sites touching S that finish in absolute
phase i of RRRLL. By the weight identity in [PROOF.md](PROOF.md),

    5C − 2U = 2n_0 − 2n_2 − 4n_3 − n_4 − 2(U−I).

Can one bound the right side above by a constant A ≥ 0 on home tails at
all first records? This would suffice. Miller's
[local_window](https://github.com/josh150/rrrll-finite-starts/blob/281f753996d91165139c4d9750fe4defdf0fe660/window/WindowLocal.lean)
gives 20V ≤ 49C + 140, hence H(d) ≤ q H(d−1) + 7 + 49A/100.
Iteration to d = ceil(log(T)/log(50/49)) gives H(d) ≤ 351 + 49A/2
if d < m. Since H(d) ≥ m−d by unit steps, this proves a logarithmic
upper bound **conditional on the missing constant**. For the other shifts
the more promising quantity is the combined deficit 50V−49U.

All starts are deterministic, one trajectory per word. No between-seed SD
exists. First hits are nested and the maxima are selected over the observed
records. The tests concern neither all stopping times nor other backgrounds.
No fitted exponent, random-walk calibration, Lean build or falsification
harness was used. The statistic is an integer count checked directly against
the sparse oracle. No new asymptotic classification is asserted.

### Reproduce from the repository root

Registration d4fb788 (P1–P3), ae2fc57 (P4), 0cc70e3 (P5).
Rust 1.99.1 on Windows, uv 0.9.0, Python 3.12.11, locked dependencies.
The first binary was built from c0094d9 (same source at ae2fc57),
SHA-256 94e25decb0df4dc28134c21f9a7ca05f3295cfe27457d1c6837d78bc720367e2.
score.py ran at ae2fc57 and allowance.py at ff88cb2. The replay and
edges.py use 6307535, binary SHA-256
00c58cd0660d7abb7fd4476de5731c3fe61f0d7df4c987288b3304a2d7918633.
The replay version also reproduces the original format without --edges.
The grid is 512 square with a bounds assertion. No truncation occurred.
The example test compares poses, every write, independently tracked faces,
incident reads and crossings, and direct counts through 65536 steps on each start.

```sh
d=experiments/active/2026-12-rrrll-shifts
uv sync --frozen
cargo test --release --locked --example 2026-12-rrrll-shifts
cargo build --release --locked --example 2026-12-rrrll-shifts
mkdir -p "$d/scratch"
target/release/examples/2026-12-rrrll-shifts > "$d/scratch/records.csv"
target/release/examples/2026-12-rrrll-shifts --edges > "$d/scratch/edges.csv"
for file in records edges; do cmp "$d/scratch/$file.csv" "$d/results/$file.csv"; done
uv run --frozen "$d/scripts/score.py" > "$d/scratch/scores.csv"
uv run --frozen "$d/scripts/allowance.py" > "$d/scratch/allowance.csv"
uv run --frozen "$d/scripts/edges.py" > "$d/scratch/crossings.csv"
for file in scores allowance crossings; do cmp "$d/scratch/$file.csv" "$d/results/$file.csv"; done
```

The original runs redirected stdout directly into the corresponding new
results files. Compare text with LF normalisation on Windows. No generated
data are inputs to the walk. The three scripts read the committed CSVs.

### Pruning outcome

[NR-20261225-shift-crossings](../../../notes/pruning-index/entries/NR-20261225-shift-crossings.md)
retains just the three finite counterexamples. Reopen with a different
start, a correction or a weakened inequality. See the
[research post](../../../blog/_posts/2026-12-25-the-ant-that-crosses-too-often.md).

## 2026-12-25 13:44 (+1300) · How local is the cancellation?

After fast-forwarding main to 403e981, test two stronger explanations.
The first uses every time, the second every collection of edges at a
record. Keep the same absolute phase coordinates and face convention.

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

* P6. For every prefix of RRLLR and every home tail d ≥ 1 with C > 0,
  predict both 5C ≤ 2I and 5C ≤ 2U. Record the worst signed excess and
  earliest maximizer for each d, including d equal to the record. An
  individual strict violation defeats the corresponding prediction.
  No violation is possible on the control by the sitewise bound.
* P7. At every first record of RRLLR, form the signed balance 5c−2i
  at each site (c crossings in i reads). A positive site needs this
  many units, a negative site can provide its absolute balance once.
  Predict that some record fails to cover all demand at distance one
  but every record succeeds at distance two. Distance counts hops
  between physical sites sharing an accessible face (line graph of
  the face lattice). Use an integral maximum flow. A single unsatisfied
  unit means failure. Report minimum distance, or no possible matching
  if total supply is short.
* P8. Replace 5c−2i by 99c−40i. Predict distance one suffices at all
  RRLLR records. This allows slightly more crossings while retaining
  contraction since 98 < 99. The control should need no matching under
  either rule. A positive balance can only arise at a completed pair of
  lefts, and in P8 repeated visits eventually pay off even that debt.

These bounds would explain how an excess at one site could be covered by
other sites close by. The alternative is cancellation across a growing
distance. Distinguish the specific radii from existence of any fixed
radius. A finite success is no proof. An exact violation excludes only
the corresponding stronger statement.

## 2026-12-25 13:49 (+1300) · Try to break the two-hop explanation

P6 and P7 held. P8 failed. Before doing the following controls, repeat the
index search at d2a7f33ffb762c08777f40e5f0ca1aaae814e7ef with the P6
terms plus `|parity shuffle|shell shuffle`. Same two hits and membership
as at 403e981, index unchanged. No exclusion. A new question concerns the
spatial arrangement conditional on the observed shells and the times
between records. Keep the literal RRLLR origin/north blank start only.
No rotation pooling or fitting.

* P9. If a short matching reflects the geometry of actual paths, destroying
  angular order should frequently break it. On the last eight records
  (m = 18..25) shuffle the pairs (i,c) within groups of equal outer endpoint
  radius and equal c mod 2, among read sites only. Use NumPy PCG64 seeds
  2026122501..2026122532, one stream per seed in ascending record and
  group order and first-read site order. This preserves the full field of
  marked edges, all incident tail balances, site support and global demand.
  These shuffled states need not be reachable. For the exact 5c−2i
  weighting predict strictly more than half the 256 shuffled records
  have unpaid demand at radius two. Report the per-seed fraction's mean
  and sample SD. This measures variation of the shuffle, not of the ant.
* P10. Test a necessary condition between records. For every prefix
  through 2^24 moves, does each positive site have at least its own
  demand available within two hops, ignoring competition from other
  sites? Predict at least one strict shortfall for 5c−2i and none for
  99c−40i. Stop searching a weighting on the first witness. This replay
  measures a new observable, with no change to the record-only predictions.
  Absence of a singleton obstruction does not imply a feasible flow.

Budget one CPU for each of the two checks. Keep all the specified seeds
even if an early result makes the threshold unreachable.

## 2026-12-25 13:51 (+1300) · Can the control fail?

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

## Follow-up results · 2026-12-25

**The strongest observation is still the simplest one.** Every home tail
of RRLLR kept 5C ≤ 2I ≤ 2U throughout the first 1,073,741,824 moves.
This covers the intervals between first records too. It does not prove
the inequality forever. The [matching criterion](PROOF.md#a-sufficient-condition-using-only-nearby-sites)
would suffice for logarithmic growth even with some unmatched demand.

| Prediction | Result | Evidence |
|---|---|---|
| P6, every prefix | Held. Largest 5C−2I and 5C−2U with C positive both −13, at d=1 and T=9. All 25 reached tails tested. | [Maxima](results/prefixes.csv) |
| P7, exact matching | Held. One hop failed at 16 of 25 first records, two succeeded at all 25. | [Site counts](results/sites.csv), [flows](results/matching.csv) |
| P8, relaxed matching | Failed. One hop failed at 8 of 25 records. Two sufficed in this window. | [Flows](results/matching.csv) |
| P9, angular shuffle | Failed. All 256 shuffled cases also matched within two hops. Fraction failing across eight records per seed had mean 0 and sample SD 0 across 32 seeds. | [Shuffle](results/shuffle.csv) |
| P10, between records | Held. An exact singleton first fails at 1113894. No relaxed singleton failure through 2^24. | [First witness](results/singleton.csv) |
| P11, worst allowed permutation | Held. Each of eight records allows an isolated shortage under either weighting. | [Optimisation](results/adversary.csv) |

One north-facing blank trajectory per word. The 25 RRLLR and 13 RRRLL
records are nested. Between-walk SD is undefined. The RRRLL control
had zero demand at every record. The two matching tests measure different
units. Compare feasibility, not the magnitude of deficits across weightings.
There is no estimator or fitted window. We used exact integer checks against
known controls and direct counts. No new classification or harness run.

### Two small obstructions

At RRLLR record 10 (T=45630), site (−7,−2) has four crossings in
nine reads. Its relaxed demand is 99·4−40·9 = 36. Its six neighbours
together can provide only 14. This refutes P8 even before competition.
At T=1113894 site (0,2) has 10572 crossings in 26429 reads. Its
exact demand of two sees one unit in two hops. That time lies between
records 14 and 15. The [independent recount](scripts/witnesses.py)
checks both facts without a flow solver. Neither is a counterexample to
the radial inequality. A singleton check can reject a matching but cannot
certify one.

### What the shuffles remove

The shuffle preserves every terminal mark, every home-tail incident
balance and the total number of visits. It removes angular information
within the allowed groups. It need not preserve U, the order of visits
or even reachability. P9 offers no evidence that the actual angular order
is needed for two-hop matching at these sizes. P11 checks that failure was
possible. For each candidate centre, put the largest balance of its group
there. Within each group put the largest remaining balances in the two-hop
neighbourhood. This simultaneously maximises demand at the centre and
minimises available supply. The script builds and checks a permutation
for each positive optimum. At m=25, 1532 of 2102 centres admit an exact
shortage **under separate assignments**. The random control can miss
a feasible failure by a wide margin.

The most direct remaining question concerns the radial sums themselves.
Can one prove 5C−2I bounded above on the incident sites of every home
tail at record times, without pairing sites in angle? A growing matching
radius would leave this question open. See
[NR-20261225-rrllr-local-matching](../../../notes/pruning-index/entries/NR-20261225-rrllr-local-matching.md)
for the limited negative results.

### Reproduction for P6–P11

P6–P8 registered at f68aa82, P9–P10 at 17f55e3, P11 at b3eb71e.
Same Windows toolchain as above. Prefix source 308812f, binary SHA-256
a9fe338db0deb895b11f584daf583c22c070178bd11809462fdf149213962281.
Singleton source a655493, binary SHA-256
a7caa2332146169dabc907c9e8fc6362416cc6dce4c3a9b8aa6ffd7cb952848b.
Analysis scripts first run at d2a7f33 (matching), 1f810a1 (shuffle),
c2d13e8 (adversary), with witnesses committed at 206900b. Reproduce
using the [pinned version](https://github.com/timClicks/turmite-autoresearch/blob/206900b41c37ee2a3900a987dab60959ca042ea4/experiments/active/2026-12-rrrll-shifts/scripts/matching.py) at
206900b from the repository root. Use a fresh output directory. The first
runs used results/ directly for new files. Scripts read committed results.
Normalise CRLF to LF before byte comparison on Windows.

```sh
d=experiments/active/2026-12-rrrll-shifts
out="$d/scratch/replay"
mkdir -p "$out"
uv sync --frozen
cargo test --release --locked --example 2026-12-rrrll-shifts
cargo build --release --locked --example 2026-12-rrrll-shifts
target/release/examples/2026-12-rrrll-shifts --prefixes "$out/prefixes.csv" > "$out/sites.csv"
target/release/examples/2026-12-rrrll-shifts --singleton > "$out/singleton.csv"
for name in matching shuffle adversary; do
    uv run --frozen "$d/scripts/$name.py" > "$out/$name.csv"
done
uv run --frozen "$d/scripts/witnesses.py"
for name in prefixes sites singleton matching shuffle adversary; do
    cmp "$out/$name.csv" "$d/results/$name.csv"
done
```

Only a crossing can raise an excess, so the Rust counter checks all
possible maxima by updating at crossings and keeping the first tie.
The prefix test recomputes all counts from the sparse oracle for 65536
steps per word. The singleton test compares with a full recount for
4096 steps. The flow code verifies the residual cut and checks every
2-by-3 incidence matrix at fixed capacities against exhaustive enumeration.
The final column of matching.csv gives the deficient set at one hop
as x:y coordinates separated by vertical bars. The shuffle uses an
independent neighbourhood construction. The optimiser also tests a toy
case by enumerating all allowed permutations.

## 2026-12-25 14:03 (+1300) · Common contraction, all prefixes

After [stating the conjecture](../../../blog/_posts/2026-12-25-five-ants-one-inequality.md)
and before new measurements, fix d ≥ 0, T ≥ 1. Write U = H(d,T),
V = H(d+1,T), B = U−V (visits on layer d), C = crossings incident
to the outer tail, X = 5C−2U. Count as F the number of distinct outer
faces reached through T, **including the landing face**. A single
exception in any of the five words refutes the specified test.

* P12. V ≤ 49 B at every prefix, the conjecture with ρ=49/50, K=0.
* P13. F ≤ 4 B at every prefix. Each new face reached gives a new
  opportunity for early crossings. If B can pay a bounded cost for
  discoveries, the residence estimate handles revisits.
* P14. X ≤ 12 B at every prefix. The crossing excess can be positive.
  For example the existing LLRRR row at T=16, d=0 has X=33 and B=4.
* P15. Whenever C/U ≥ 1/2 and C > 0, predict V/C ≤ 3/2. This
  deliberately tests a stronger restriction than V ≤ U implies at
  the threshold. It would cover only part of the crossing range.
  Negative correlation by itself is uninformative.

Maximise V/B, F/B, X/B and the conditional V/C on positive denominators,
keeping the earliest maximisers per layer. B=0 forces V=F=C=0.
Report absent conditional samples. All bounds concern radial tails,
all prefixes from time zero. Failed numerical constants would leave
the existential conjecture open.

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

## 2026-12-25 · Contraction results and proof status

**Open for the full range.** [The proof](CONTRACTION.md) gives one
common bound, V ≤ (71/72)U + 7, whenever C ≤ 2U/5 or C ≥ 5U/6.
The high-frequency case uses the order of turns, including the return
to the same corner after three intervening lefts. The low-frequency
case uses Miller's local residence estimate. No Lean build or formal
verification of our derivation was performed.

The conjecture is equivalent to F ≤ A B + D with fixed constants.
Alternatively it suffices, and is necessary, to bound the number of
incident sites with 49c ≥ 20i > 0 by A B + D, where i counts reads
and c counts crossings at that site. Such sites have at most 147 reads.
Neither statement follows just from the separate clock and residence
bounds. The relaxed ray example in the proof shows why.

### Every prefix through 2^28

[Layer maxima](results/contraction.csv), one north-facing blank walk per
word. These are dependent prefixes, not replicate starts. There is no
between-start SD. The maxima in a row can occur at different times.

| Word | Layers with B positive | Max V/B | Max F/B | Max X/B | Max V/C given 2C ≥ U > 0 |
|---|---:|---:|---:|---:|---:|
| RRRLL | 23 | 48896072/13980199 | 1/4 | −4732/58999207 | none |
| RRLLR | 24 | 50206/14055 | 1/3 | −173/5752989 | none |
| RLLRR | 32 | 4300/689 | 8/9 | 1542/689 | none |
| LLRRR | 28 | 122/11 | 3 | 12 | 655/379 |
| LRRRL | 29 | 20/3 | 11/3 | 12 | 117/71 |

P12–P14 held. The largest V/U was 244/266 at LLRRR d=0, T=266.
The largest F/B was 11/3 at LRRRL d=0, T=22. The X/B bound was
attained at T=4, d=0 by both L-first words. The RLLRR maximum of V/B
came much later at d=21, T=103187952. None of these observations
establishes a time-independent bound.

P15 failed. At LLRRR d=0, T=746, there were 379 crossings and 655
outer moves, so 2C ≥ U but 2V > 3C. LRRRL also fails at d=0, T=138.
Both words also fail at d=1. Only d=0,1,2 qualified for each of them.
The R-first words gave no qualifying comparison, including RLLRR.
No new highway or asymptotic classification was tested. See
[NR-20261225-high-frequency-stays](../../../notes/pruning-index/entries/NR-20261225-high-frequency-stays.md).

### Reproducing P12–P15

The post at b87d679 precedes registration at 26a2ae8. Example source
a8f45d7, data 660e87f, mathematical note 7576ed2. Same locked Windows
toolchain as P6. SHA-256 of the release binary used here was
068a419f2b1f8b3eb479cbbd9be470e0d1fa51ae35cd204cb89b5ececf1d34b8.
The original stdout was saved to results/contraction.csv. Re-run in
scratch to avoid changing evidence.

```sh
d=experiments/active/2026-12-rrrll-shifts
uv sync --frozen
cargo test --release --locked --example 2026-12-rrrll-shifts
cargo build --release --locked --example 2026-12-rrrll-shifts
mkdir -p "$d/scratch"
target/release/examples/2026-12-rrrll-shifts --contraction > "$d/scratch/contraction.csv"
cmp "$d/scratch/contraction.csv" "$d/results/contraction.csv"
uv run --frozen "$d/scripts/check_contraction.py"
```

The grid asserts bounds. No truncation. The counter updates precisely
d ≤ the current pre-turn radius. On an outward landing the new face
is in all those tails and no deeper one. For each ratio use signed
integer cross products with a strict update for the earliest tie.
A zero denominator in the saved V/C row flags no eligible prefix.
There are 136 boundary layers across five words and four rows per layer.

All four release example tests passed. The new test compares all running
maxima with sparse reference histograms through 16384 steps per word.
The independent Python check uses square centres, replays all saved
maximisers through T=2048 including the P15 counterexamples, checks
the clock inequalities and validates the recorded ratios. These are
exact counts without a fitted estimator or stochastic calibration.
A second full replay produced byte-identical CSV.

## 2026-12-25 14:23 (+1300) · First discoveries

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

### 2026-12-25 14:37 (+1300) · 7bc76e8 · Driven RRLLR boxes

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

### Outcome · 25 December

[Branch theorem](DISCOVERY.md) · [Driven patches](DRIVE.md) ·
[Research post](../../../blog/_posts/2026-12-25-what-a-branch-can-afford.md).

For the actual blank walks, F ≤ 10⁹(B+k+1) with k the number of
independent cycles of the simple outer crossed graph. For RRLLR and
RLLRR this pays for trees and arbitrarily long paths joining cycles.
It suffices to control vertices on bounded-length cycles whose faces
all have bounded occupation. For the two L-first starts cycles are
already forced by runs of discoveries. Dense sets of short cycles
remain an open problem. No previously open growth classification
has been proved.

On the controlled squares both schedules work for every n by induction.
The same release test checked both at n=1..32. The first version of
the reverse check had inconsistent position and heading before its
first read. Correcting the heading gave exact agreement, with no changes
to the predicted reads or counts. These are deterministic proof checks.
No estimator, seeds, variation across starts, or classification harness.
The obstruction concerns arbitrary exterior inputs only, as recorded in
[NR-20261225-driven-rows](../../../notes/pruning-index/entries/NR-20261225-driven-rows.md).

Evidence 7ff2509d97f03e8087e1667ce9a066fa38f17849. Reproduce with Rust 1.99.1 from
the root. For the full suite set PROPTEST_RNG_SEED=20261225,
RAYON_NUM_THREADS=2 and RUST_TEST_THREADS=2.

```sh
cargo test --release --locked -j 2 --example 2026-12-rrrll-shifts-drive
cargo test --release --locked -j 2 --example 2026-12-rrrll-shifts
cargo test --release --locked -j 2
```

The mathematical input is Miller's local estimate as cited in
[CONTRACTION.md](CONTRACTION.md). Reviewed the two PROOF accounts,
the Lean search and entry statements and the window derivation.
No Lean kernel replay or new formalisation.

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

### 25 December · A partial answer from continuity

For the actual blank RRLLR walk, pair each site's first and second
left instructions within each clock cycle. Count M pairs going the
same way at edges touching the exterior. The [proof](CONTINUITY.md)
gives F ≤ 225(B+1+M). A second bound uses continuity to replace M by
opposed traffic in groups of cuts. In particular, if the parallel
pairs go east on the eastern side or north on the northern side, apart from P
exceptions, F ≤ 4·10¹⁰(B+1) + 40,000P. See the two corollaries for
exact direction and boundary conventions. Arbitrary counterflows
remain uncontrolled. No new logarithmic-growth theorem or blank-run
measurement.

Evidence 8105b38e2f960cdbb97532ba3e29d7f7af517280.
[Local checker](scripts/check_continuity.py) at bd50259, using doubled
integer charges. The 236 one-stay transitions exhaust all even
oriented masks and legal visible skips. The equality tests stop at
four stays by the number of available crossing slots after setting
aside repeated pairs and post-E reads. The exposed-port tests handle
all larger counts analytically. No ant implementation, estimator, RNG,
or simulation cutoff is used in these finite lemmas. No Lean replay.
The full locked suite and both release examples passed using the
previous seed and thread settings.

```sh
uv run --frozen experiments/active/2026-12-rrrll-shifts/scripts/check_continuity.py
cargo test --release --locked -j 2 --example 2026-12-rrrll-shifts --example 2026-12-rrrll-shifts-drive
cargo test --release --locked -j 2
```

[Research post](../../../blog/_posts/2026-12-25-which-way-did-the-ant-cross.md).

## 2026-12-28 09:03 (+1300) · Registration: crossing excess on the driven RRLLR squares

Base fb1722a4, branch `proof/rrllr-driven-crossing-excess`. Q19/Q25, option 3 of
`notes/ACTIVE.md`: bound `5C − 2U` above by a constant on blank RRLLR home tails.
This registration asks a narrower question about proof methods. It adds no blank run.

**Disclosure of prior inspection.** Before this registration, on 28 December between
about 08:57 and 09:01 (+1300), I read the final-colour assertions in the committed
drive checker `examples/2026-12-rrrll-shifts-drive.rs` and derived, on paper, that the
driven RRLLR square should end with `5C − 2I = 4n² − 6n − 2`. I also ran the existing
release test `cargo test --release --locked --example 2026-12-rrrll-shifts-drive`
(passed, n = 1..32) and, while orienting, counted read-site residues over all sites in
the committed `results/sites.csv` at the RRLLR record m = 25. That residue count is
exploratory, is not evidence here, and is not reported as a result. So the prediction
below was drafted after seeing the checker's assertions; it is committed before the
enumeration script runs. No new trajectory was simulated.

**Setting.** Use the driven RRLLR squares of [DRIVE.md](DRIVE.md): an n by n square Q
of right faces, every site at colour zero, exterior repositioning allowed, every read
executing the ordinary rule. Let S be the faces of Q. Every read in the schedule is at
a port of Q, so every read is incident to S, and each such read is based in Q or on a
face adjacent to Q. Hence I = U and `5C − 2U = 5C − 2I`. By the weight identity,
`5C − 2I = Σ (2 − W(f_e))` over read sites e touching S, with W = (0,2,4,6,3) and
f_e the final absolute phase, which for RRLLR equals the final colour.

* D1. Predict that the final colours asserted by the checker give
  `5C − 2U = 4n² − 6n − 2` for every n ≥ 1, hence `5C − 2U > 0` for n ≥ 2 and
  unbounded as n grows. Also predict `5C − 2U > 7n − 4`, the exterior read count,
  for every n ≥ 3.
* D2. Predict that the same enumeration finds no read site outside the ports of Q
  when the schedule is replayed symbolically from the checker's read list, so the
  port census covers every read site.

One mismatch fails the corresponding prediction. The check enumerates the final
colours that the existing reference test asserts; it does not re-simulate the ant.
The oracle for those colours is the existing test, rerun at the registration commit.

**Consequence sought.** If D1 holds, no argument that bounds `5C − 2U` above by an
affine function of the exterior reads, the perimeter and the reset count, and that is
valid for these driven squares, can prove the constant bound. Such an argument would
have to use the continuity of the single blank walk. This concerns driven inputs only
and does not refute the blank-start bound.

**Pruning preflight.** At fb1722a460fa04a988c7a52662780556dff8cb53, 31 entries.
Listed `rg --files notes/pruning-index/entries`, read titles and membership predicates,
and ran `rg -n -i -e 'RRLLR' -e 'driven' -e 'crossing excess' -e 'signed excess' -e 'terminal phase' -e 'exterior read' notes/pruning-index/entries`.
Hits: NR-20261225-driven-rows (driven squares, but for discovery counts and perimeter
budgets, not the crossing excess), NR-20261225-shift-crossings (blank prefixes of three
other shifts), NR-20261225-rrllr-local-matching (blank RRLLR matching and shuffles),
NR-20261225-high-frequency-stays (blank prefixes), NR-20261026-wall-vs-memory-no-wall-porous
(noisy longer words), and unrelated hits on the words "driven" or "excess". No signature
covers the crossing excess on driven squares. Decision: proceed. No sweep, no seeds,
one CPU. Budget: one symbolic enumeration for n = 1..64 and one rerun of the existing
drive test.

### 2026-12-28 · Driven squares and the crossing excess

**D1 held in its main part and failed in its last clause. D2 held.**
The [driven RRLLR squares](DRIVEN_EXCESS.md) end with
`5C − 2U = 5C − 2I = 4n² − 6n − 2`. The symbolic replay of the checker's
schedule matched the asserted final colours for n = 1..64, found no read site
outside the ports of the square, and matched the formula in every row
([table](results/driven_excess.csv)). The excess is positive from n = 2 and
unbounded. The last clause of D1 predicted that the excess exceeds the
7n − 4 exterior reads for every n ≥ 3. It fails at n = 3, where the excess is
16 and there are 17 exterior reads. It holds for n ≥ 4.

So no argument that bounds `5C − 2U` by an affine function of exterior reads,
perimeter and resets, and that applies to these driven squares, can prove the
constant bound. A proof for blank RRLLR must use something the driven squares
lack, such as continuity of one walk. This says nothing against the blank-start
bound itself.

The note also records that a weaker bound, `5C − 2U ≤ K B + A`, already gives
the logarithmic upper bound, because Miller's local estimate then gives
V = O(B + 1). Since `5C − 2U ≤ 4F` for RRLLR, an affine discovery bound would
give it too.

Disclosure: the final-colour assertions were read and the formula derived
before registration 6dd1c96. See the registration and the notebook correction.

Reproduction, from the repository root. The script has a PEP 723 header with no
dependencies, so `uv run` is used without `--frozen`, which needs a script lock.

```sh
uv run experiments/active/2026-12-rrrll-shifts/scripts/driven_excess.py 64
cargo test --release --locked --example 2026-12-rrrll-shifts-drive
```

Linux, Rust 1.98.1, uv 0.13.8. Script SHA-256
482016872762209eb2d1cdd65dd13e5ac1c24cf6314aacc990d0c6c642ea24cc, result SHA-256
abefc7a521be354170b45b2edc0d533fe5ef3f0fe01f69b4325cfc8078d18f25.

## 2026-12-29 08:50 (+1300) · Registration: layer time on the driven RRLLR squares

Base 5bb9d76c (merge of #58), branch `proof/rrllr-driven-layer-excess`. Q19/Q25,
option 3 of `notes/ACTIVE.md`. #58 showed that the driven RRLLR squares end with
`5C − 2U = 4n² − 6n − 2`, which rules out arguments for a constant bound on
`5C − 2U` that also hold for the drive. [DRIVEN_EXCESS.md](DRIVEN_EXCESS.md) also
records that the weaker bound `5C − 2U ≤ K B + A`, with B the pre-turn time on the
separating layer, already suffices for logarithmic growth. This registration asks
whether the same driven squares also obstruct that weaker bound. It adds no blank run.

**Disclosure of prior inspection.** Before this registration, on 29 December between
about 08:47 and 08:50 (+1300), I read DRIVE.md, DRIVEN_EXCESS.md, the drive checker
`examples/2026-12-rrrll-shifts-drive.rs` and the committed
`scripts/driven_excess.py`, and derived on paper that every exterior read of the
schedule is based on a face adjacent to Q, so that B = 7n − 4 and
`5C − 2U − B = 4n² − 13n + 2`. The committed `results/driven_excess.csv` already
lists `excess_minus_outside`, which equals `5C − 2U − (7n − 4)`; I saw that column
header and its definition but did not compute from it. No new script was run and no
trajectory was simulated. So the predictions below were drafted after reading the
schedule; they are committed before the new check runs.

**Setting.** The driven RRLLR squares of [DRIVE.md](DRIVE.md), as in the
28 December registration. S is the set of faces of Q. Take the separating layer to
be the faces outside Q that share an edge with Q, and let B be the number of reads
based on that layer. Reads based inside Q are not in B. This is the driven analogue
of B = U − V on a home tail, where the layer is the faces at distance d.

* W1. Predict that every read based outside Q is based on a face sharing an edge
  with Q, so B equals the exterior read count 7n − 4, for every n ≥ 1.
* W2. Predict `5C − 2U − B = 4n² − 13n + 2` for every n ≥ 1, using the excess
  `4n² − 6n − 2` proved in DRIVEN_EXCESS.md. Hence `5C − 2U > B` for n ≥ 4, and
  `(5C − 2U)/B` is unbounded as n grows. At n = 3 the difference is −1.
* W3. Predict that the base face of each read, computed from the reference ant's
  position and heading in an instrumented copy of the drive checker, agrees with
  the scheduled face (x, y), and that the instrumented copy reproduces the
  checker's final-colour assertions and exterior counts for n = 1..32.

One mismatch fails the corresponding prediction. W3 is the oracle check: the
symbolic replay trusts that the scheduled face is the face the ant stands on.

**Consequence sought.** If W1 and W2 hold, then for every fixed K and A some driven
square has `5C − 2U > K B + A`. So no argument that proves `5C − 2U ≤ K B + A` and
is valid for these driven squares can establish the weaker bound either; it must use
a property the drive lacks, such as continuity. This concerns driven inputs only and
does not refute the blank-start bounds.

**Pruning preflight.** At 5bb9d76c815394e5b94321d708c6b95d2f9eec30, 32 entries.
Listed `rg --files notes/pruning-index/entries`, read titles and membership
predicates, and ran
`rg -n -i -e 'RRLLR' -e 'driven' -e 'crossing excess' -e 'signed excess' -e 'weaker bound' -e 'K B' -e 'layer' notes/pruning-index/entries`.
Hits: NR-20261228-driven-crossing-excess (same squares, constant or exterior-read
bounds; its "discriminating next test" names the weaker bound, and it excludes
bounds that use continuity), NR-20261225-driven-rows (same squares, discovery
counts), NR-20261225-shift-crossings, NR-20261225-rrllr-local-matching and
NR-20261225-high-frequency-stays (blank prefixes), and unrelated hits on "layer".
No signature covers the layer time B on the driven squares. Decision: proceed.
No sweep, no seeds, one CPU. Budget: one symbolic enumeration for n = 1..64 and one
instrumented reference replay for n = 1..32.

### 2026-12-29 · Layer time on the driven squares

W1, W2 and W3 held. Every exterior read of the driven RRLLR square is based on
a face sharing an edge with Q, so the layer time is B = 7n − 4, and
`5C − 2U − B = 4n² − 13n + 2`. The difference is −7, −8, −1 at n = 1, 2, 3 and
positive from n = 4. So `(5C − 2U)/B` is unbounded on the driven squares, and
for every fixed K and A some square has `5C − 2U > K B + A`.
[Proof and limits](DRIVEN_LAYER.md). [Symbolic table](results/driven_layer.csv),
[reference-ant table](results/driven_layer_oracle.csv).

Consequence: an argument for the weaker bound `5C − 2U ≤ K B + A` that is valid
for the driven squares cannot succeed either. Like the constant bound, it needs
a property the drive lacks, such as continuity. The blank-start bounds stay open.

Reproduction, from the repository root (Linux, Rust 1.98.1, uv 0.13.8). The
checks ran with HEAD at the registration 24970a81 and the new scripts untracked;
see [provenance](results/driven_layer.provenance.txt). No seeds.

```sh
d=experiments/active/2026-12-rrrll-shifts
uv run "$d/scripts/driven_layer.py" 64 > "$d/scratch/driven_layer.csv"
cmp "$d/scratch/driven_layer.csv" "$d/results/driven_layer.csv"
cargo test --release --locked --example 2026-12-rrrll-shifts-drive-layer
cargo build --release --locked --example 2026-12-rrrll-shifts-drive-layer
target/release/examples/2026-12-rrrll-shifts-drive-layer > "$d/scratch/driven_layer_oracle.csv"
cmp "$d/scratch/driven_layer_oracle.csv" "$d/results/driven_layer_oracle.csv"
```

`uv run --frozen` refuses this PEP 723 script because it has no lockfile, as on
28 December; it uses only the standard library.
