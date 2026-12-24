# Does a longer trip go deeper or return more slowly?

Registered 24 December 2026 19:53 +1300 before coding or measuring. New starts on familiar rules. See [earlier transfer](../2026-12-return-transfer/README.md).

Base 7daa7d601c0a8c96821e00bea771930f5dd8c122. Checked all 17 titles and membership predicates. git grep -ilE with the six rules joined by | in notes/pruning-index/entries returned none. 'penetration|depth|first.passage|boundary return|excursion' matched NR-20261025-kappa-exposure-classes-exposed-edge, NR-20261027-reflecting-cup-d-calibrator, NR-20261028-excursion-score-compact-d-calibrators, NR-20261205-excursion-linear-scale, NR-20261218-{bounded-passage-delays,interior-area-spread,nine-letter-swap,record-time,seven-slow-comparisons}, NR-20261224-return-transfer-moving. Different objectives (exposure, walker calibration, quartiles, proof, area, mutations, speed) or earlier seeds and duration-only thresholds. The last explicitly invites a depth test. No exclusion or reopening. Read Q36, the return ledger and prior transfer study. F2 check finished on all six. No invariant invoked.

First stationary rule per six-letter prefix in prior rules.csv order, first six prefixes (rules.txt). Include all, including the previously heterogeneous RLLRRLLLLLLL. PatchedAnt radius 2, seeds 202612240101 through 202612240108 per rule, no noise. Grid 4096, cap 2^28, two Rayon workers. Record escapes and caps, no replacement. Compare [16384,32768) to [65536,131072) by visited area within start. Broader, smaller windows than prior study for support and exact depths. A depth d requires the entire Manhattan ball of radius d visited, at least 1+2d(d+1) sites. Thus maxima <=127 and <=255. Boundary depth zero includes holes. Interior trips cannot cross an area endpoint. Record T interior steps, max depth H, time from first H to boundary (including that first H), time from first 16 to boundary, and steps at depth >=128.

Primary population T>=4096. Per paired start compare mean duration in peak bins floor(H/8). For each shared bin allocate the change to mix (difference in shares times midpoint duration) and within-bin clock (midpoint share times duration difference). Split clock into before and from first peak. Keep large-only and small-only bin contributions separate as unmatched, never impute. Also count actual steps >=128 per long trip. Gate each start on completed bands, >=100 long trips per band, and at least 50% of trips in shared bins on each side. Require >=6/8 starts for >=5 rules, else inconclusive. Equal starts within rule. Report SD, counts, failed starts, sensitivity bins 1 and 4, threshold 2048.

P1. Expect mean H and T to increase and the change in time at depths >=128 alone to exceed half the mean T increase in at least five rules. This is a conservative spatial test independent of the binning.
P2. In shared bins, standardise the return means from first peak to the same weights (minimum of the two shares in each bin). Predict large/small ratio in [0.8,1.25] in at least five rules (arithmetic mean of start ratios). Report exact peak sensitivity. A large ratio suggests slower returns, sparse overlap weakens interpretation.
P3. Expect mean time from first hitting 16 to return among ALL trips reaching 16 to increase by >=1.5x, yet the corresponding ratio among those peaking in 16..31 to stay in [0.8,1.25], jointly in >=5 rules. Require >=100 hits and >=50 restricted hits each band per start and same panel gate independently. This checks future penetration after hitting a fixed depth, avoiding the long-duration filter. A miss is a panel miss only. Conditioning on future maximum is descriptive and cannot establish causality.

Before ants require sparse direct depth and offline episode agreement on rotor, random walk and ant fixtures, synthetic mix-only and clock-only shifts and hand-checked ties. No exponent estimation, asymptotic classification or tuning on measured runs.

## Follow-up registration · 2026-12-24 19:58 +1300

Stage one inconclusive. P1/P2 support 1/6 rules, P3 4/6. Even the large-only trips have physical depth data, so avoid matching for a spatial accounting test. Inspected stage-one summaries and support before designing this stage. New seeds 202612240201..216 per rule, same six, board, windows, cap, patch, two workers. Index 1340712, same predicates as above. Repeat git grep -ilE '2026122402|first hit|first.passage|return time|depth' hits the initial list minus NR-20261028-excursion-score-compact-d-calibrators and NR-20261218-bounded-passage-delays. No seed match in experiments for 20261224020. No exclusion, no reopening.

Per start require both windows complete and >=20 long trips per window (T>=4096). No peak overlap needed. Separately require >=40 hits of depth 16 per window on all trips for the crossing test. Require >=12 of 16 starts per rule and >=5 rules per test, pass on >=5 rules. Keep starts equally weighted. Report start SD, missing starts and a 100-trip sensitivity. Do not retrofit to stage one.

A. Mean peak and mean T both increase. More than half of the increase in mean T is spent physically at d>=64 (threshold about half the small geometric ceiling). Record sensitivity at 32, 96, 128. This addresses where extra time goes, but deep residence alone could reflect slower motion.
B. Among all trips hitting 16, predict mean time from first 16 increases >=1.5x and mean time from LAST 16 stays within [0.8,1.25] (mean of start ratios). The final leg includes the last 16 and all subsequent interior steps. It is selected by future behaviour. Also measure last 64 among long trips reaching 64, and a peak-matched check on long trips with exact peak shared by both bands, min-share weights as P2, report coverage and no generalisation beyond overlap.
C. For a separate check on penetration, trips with H>=128 are impossible in band zero. Predict trips in that class contribute over half the long-mean increase (total T of those trips divided by ALL long trip count, compare to half the difference, require positive increase). Contrast with time actually beyond 127. No claim that every step on such a trip is caused by going deeper. Synthetic decomposition, updated offline oracle and tie fixture must pass before launch.

## Findings · 24 December 2026

All 48 initial and 96 follow-up runs reached area 131072. No cap or escape. **The first registration was inconclusive on every panel test.** Matching required shared peaks, precisely the data lost when trajectories reach new depths. The only fully supported primary rule, RLRLLLLLLRLR, had a matched return ratio of 0.741 (SD 0.046), or 0.747 at exact depth. Only 18.5% of its extra time was at depths >=128. All four supported crossing rules met P3. Neither observation rescues the panel gates.

The separate follow-up met A and C in five supported rules and B in all six. Each row compares starts with themselves, then averages across starts. Depth shares are ratios of mean differences. First and last columns are means of per-start time ratios for all trips reaching depth 16, with between-start sample SD. Deep time is counted directly, including on the outward journey.

| Rule | A/C starts | Mean peak, small → large | Extra steps per long trip | Share at d≥64 | Share at d≥128 | First 16 ratio ± SD | Last 16 ratio ± SD |
|---|---:|---:|---:|---:|---:|---:|---:|
| RLLLLRLLRLRL |16|65 → 97|10,069|87%|14%|2.09 ± 0.37|0.96 ± 0.06|
| RLLLRRLRRRLR |16|68 → 124|99,028|63%|8%|4.77 ± 2.24|0.96 ± 0.09|
| RLLRRLLLLLLL |11|insufficient|—|—|—|3.28 ± 1.69|1.03 ± 0.38|
| RLRLLLLLLRLR |16|67 → 96|11,150|85%|19%|2.03 ± 0.07|1.00 ± 0.03|
| RLRLRLLL |16|63 → 95|7,236|86%|9%|1.96 ± 0.26|0.99 ± 0.05|
| RLRLRRL |16|70 → 106|8,676|89%|16%|2.14 ± 0.26|0.99 ± 0.03|

B has 16 starts per rule except RLLRRLLLLLLL (14). In the five supported long-trip rules, the post hoc restriction of B to long trips gave 1.95–4.63 for first and 0.956–1.004 for last. From the first hit the ant can still head inward or revisit the contour. From the last hit it has only the final approach left. The difference localises the increase before final exit. Neither measure identifies an intrinsic movement speed.

**Where the extra time goes.** Raising the threshold from 32 to 64, 96 and 128 changes the fraction of extra time above it from 94–103% to 63–89%, 29–50% and 8–19%. Subtracting nested counts leaves a substantial contribution from intermediate depths. Trips reaching 128 account for 89–119% of the increase when counting their entire duration (C). This can exceed 100% because the contribution from other trips shrinks. Do not infer most added time is at unprecedented depths. Requiring 100 long trips leaves only RLRLLLLLLRLR supported, so that sensitivity is inconclusive.

**Interpretation.** The larger territory permits much deeper journeys. There is no general slowdown on the last leg. In the five supported rules, mean last-64 ratios are 0.675–0.946 and exact peak-matched returns from the first peak are 0.375–0.846. But the latter compares only 14–51% common probability mass on average. Conditioning on eventual maximum selects different paths. Depth records cannot distinguish greater distance from repeated deep loops or slower movement within the interior. Growth history, holes and shape also change with area. These are finite observations on selected rules, not a causal proof or an exponent. Next compare first exits from a fixed depth interval in both directions before conditioning on a future maximum.

## Reproduction

Windows, starts, thresholds and oracle checks are registered above. Stage-one registration ffba05d, sampler da065b8, corrected analysis 1340712, follow registration 679fb8b, sampler e89618d, post hoc columns 35b725b. Windows, Rust 1.99.1 edition 2024, Python 3.12.11, locked uv. No changes to shared walkers. [Sampler](../../../examples/2026-12-depth-return.rs), [analysis](scripts/analyze.py), [follow-up](scripts/follow.py). The current binary reproduces both stages. Use an empty scratch directory on a fresh checkout. The per-start .done markers resume the same recipe only. Use a new directory for any modified recipe.

```powershell
$p='experiments/active/2026-12-depth-return'
uv sync --frozen
uv run --frozen experiments/_lib/lawmod.py @(Get-Content $p/rules.txt) --family F2
$env:PROPTEST_RNG_SEED=20261224
$env:RAYON_NUM_THREADS=2
cargo test --release --locked -j 2
$env:CARGO_TARGET_DIR='target/depth-reproduction'
cargo test --release --locked --test first_passage
cargo test --release --locked --example 2026-12-depth-return
cargo build --release --locked --example 2026-12-depth-return
$exe="$env:CARGO_TARGET_DIR/release/examples/2026-12-depth-return.exe"
Get-FileHash $exe
uv run --frozen $p/scripts/follow.py --check
& $exe $p
uv run --frozen $p/scripts/analyze.py
& $exe $p follow
uv run --frozen $p/scripts/follow.py
uv run --frozen $p/scripts/notebook.py
```

Production SHA256 first CBA4F691676655AEABEBF0CA773ABEE2F2E1EACEA77CD0B7BF02F839C9AE562D, follow DB7D21F73867772E4D60B2FBE91C31B4E147C16B1DC80D38F24919F01511C3AF. [First status](results/status.csv), [start results](results/starts.csv), [rule results](results/rules.csv), [fresh starts](results/follow_starts.csv), [follow rules](results/follow_rules.csv). In follow_rules use gate ok for primary and strong for 100-trip sensitivity. B repeats unchanged across gates. T, H and d columns without band suffix are large minus small differences, suffixes 0 and 1 indicate bands, new counts whole-trip contribution of H≥128. Missing verdicts mark insufficient support. The same numerical seeds across rules mean rule comparisons need not be independent.

A one-worker replay from the final sampler reproduced all 288 raw files and markers and all five result files byte for byte. The release suite passed 237 tests plus the two example tests.
