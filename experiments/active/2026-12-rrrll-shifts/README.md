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
