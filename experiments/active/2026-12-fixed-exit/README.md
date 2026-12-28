# Does movement slow inside a growing territory?

Registered 2026-12-24T20:12:56.0914821+13:00 before implementation.

At 934fb3f8acca666607aed6e201889bc0726e2efd listed entries and inspected all 17 titles and membership conditions. rg -il -f rules.txt returned none. Adding -e 'first.exit|transport|depth|202612244' found NR-20261025-kappa-exposure-classes-exposed-edge, NR-20261205-excursion-linear-scale, NR-20261218-{interior-area-spread,nine-letter-swap,record-time,seven-slow-comparisons}, NR-20261224-return-transfer-moving. These cover exposure, time quartiles, area fractions, swaps, unbounded escape, speed and moving duration thresholds respectively. Last explicitly excludes spatial crossings. No matching objective or seeds. Include all six depth-return rules and controls, skip and reopen none. No 202612244 seed hits in experiment Markdown or CSV. F2 ran for all six, no transport law assumed.

Use rules.txt in full, radius-two PatchedAnt on 4096 square, cap 2^28, no noise. Development seeds 202612244001..002, confirmation 202612244101..116. Compare visited area [16384,32768) and [65536,131072) in the same start. Depth is distance to visited boundary including holes. No growth inside an excursion. Retain failures and pending counts, score only complete starts. No replacements.

At first arrival at depth m=48 start a clock until first hitting m±16. Ignore recrossings until exit. Restart upon returning to m. Label arrivals by previous milestone (first in trip, from shallow exit, from deep exit). Repeat independently at m=24 and 72 with same half-width. At each launch also time first Manhattan displacement 16, necessarily by strip exit by Lipschitz continuity. This diamond always fits and has identical shape. For geometry alone launch a simple symmetric random walk on the frozen actual depth map at each arrival to the same strip exits, independent stream per start. It controls contour effects under isotropic motion only.

Per start compute large/small ratios of mean strip and diamond times over all launches and changes in probability of deep exit and strip time >2048. Also standardise both bands to normalized minimum common shares by arrival label × next turn × whether that turn increases depth. Require >=40 launches and >=10 distinct launching trips each band and >=60% common mass. Require >=12/16 paired starts per rule, >=5 supported rules per centre or inconclusive. Average start ratios equally, report sample SD, first-only and direction diagnostics, trip-balanced sensitivity and pooled comparison. No inference treating launches as independent.

P1 at 48 predicts both raw and standardised clocks within [0.8,1.25] and absolute raw deep probability change <=0.10 jointly in >=5 rules. Broad slowing predicts both standardised clocks >1.25 in >=5. Also score P1 at 24 and 72 separately. If strip alone shifts, compare its ratio to the shadow ratio and examine persistence and tail changes before interpreting.

P2 at 48 predicts mean time from first arrival to boundary rises >=1.5 times and over half its increase occurs between a deep exit and next launch, in >=5 rules. Use ratio of equal-start means here. Partition every step from first hit into strip, deep and shallow waits. For deep waits split time per trip = deep exits per trip × mean wait, allocate difference with midpoint weights within start. Predict wait duration contributes more than frequency in >=5 rules (require at least one deep exit each side). This accounting is descriptive. No tail fit or asymptotic claim.

Require independent offline event checks with direct depth on rotor, RW and ant, known planar RW strip mean 512 within 5%, deep fraction within .02 of half and synthetic mix and slowing checks before production. Pilot for support and instrumentation only.
## Geometry transfer registration · 2026-12-24T20:17:14.4880181+13:00

After d76652f confirmation P1 failed at 48 and support failed at 72. Repeat index at d76652f358ee5ce46bd94c2cf96d97fa6c1a2ef7 with rules.txt and 'first.exit|transport|depth|202612244|geometry|shadow'. Same seven plus NR-20261028-excursion-score-compact-d-calibrators, NR-20261026-wall-vs-memory-no-wall-porous and NR-20261218-bounded-passage-delays (different walkers or bounded passage proof). No prior experiment Markdown hit on 2026122442. No exclusion or reopening. All six rules as before, 16 unused seeds 202612244201..216, four workers. Tripling areas makes 72 more accessible. Bands [49152,98304), [196608,393216), cap 2^29. Only m=72, width 16. Same eligibility, P1 and controls. No tuning on this cohort.

G1. Predict large minus small deep exit probability by the same change for one RW per actual centre launch. Predict strip time ratio by RW ratio. Require mean paired signed residual across eligible starts within ±.05 for probability and ±.10 for ratio, and diamond ratio within [0.9,1.1], jointly on >=5 rules. Require smaller start MAE for probability than zero change on >=5 rules separately.

G2. At each actual deep exit (88), launch one additional independent RW until depth 72 on this same frozen map. Predict large mean wait by small mean ant wait times large/small mean RW wait. Require >=40 deep exits each side plus original gates. Compare absolute relative errors per start. Predict median <=.25 AND strictly beating a doubled small mean in median error within >=5 rules. Report persistence, dispersion and support. RW uses target sites and geometry, so this tests conditional transfer only. A miss may reflect finite RW sampling, conditioning on exit locations, or genuinely different deep motion. No fit. Require lower-hit RW calibration in a synthetic bounded strip and unchanged oracle tests first.

## Primary results · 24 December 2026

All 12 pilot and 96 confirmatory starts completed with no censoring. The pilot supplied only support counts. In confirmation 90 pairs qualify at 48. Four RLLRRLLLLLLL and two RLRLRLLL starts miss the gate. At 24 five rules pass P1, with RLLLRRLRRRLR missing on direction. At 72 only RLRLLLLLLRLR has enough starts. All 59 excluded starts there lack 60% common arrival mass (including empty samples). Of these, 20 also have fewer than ten small-band launching trips and 22 fewer than 40 small-band launches. Its panel verdict is inconclusive.

At 48 only RLRLLLLLLRLR meets P1. None meets the broad slowing alternative. Positive probability changes mean more exits at 64. Time ratios are large over small, ± sample SD across starts. Return compares mean time left after first reaching 48. Share counts the added time from 64 until next hitting 48, including any loops. See [rules](results/rules.csv), [starts](results/confirm.csv), [development](results/pilot.csv) and [finite negative signature](../../../notes/pruning-index/entries/NR-20261224-fixed-exit-direction.md).

| Rule | Pairs | Strip | Diamond | Δ inward | RW Δ | Return | Share |
|---|---:|---:|---:|---:|---:|---:|---:|
| RLLLLRLLRLRL |16|0.874 ± .075|1.012 ± .032|.101 ± .040|.099|2.12|94%|
| RLLLRRLRRRLR |16|0.963 ± .043|1.005 ± .028|.144 ± .037|.126|3.91|73%|
| RLLRRLLLLLLL |12|0.993 ± .064|1.013 ± .049|.194 ± .053|.118|4.08|81%|
| RLRLLLLLLRLR |16|0.891 ± .048|0.997 ± .022|.084 ± .017|.086|2.24|92%|
| RLRLRLLL |14|0.785 ± .103|1.018 ± .039|.203 ± .088|.197|2.20|88%|
| RLRLRRL |16|0.875 ± .061|0.986 ± .024|.109 ± .029|.106|2.23|93%|

One miss (.101) is marginal. RLRLRLLL also exits faster than predicted. RLLRRLLLLLLL shows the largest excess inward shift over the random walk. Standardising leaves mean common mass .769–.901, diamond ratios .985–1.018 and positive deep changes .076–.177. Direction shifts remain positive separately at first hits, after returning from 32 and after returning from 64. First-only strip ratios .805–.971, equal-trip .797–.941, pooled .786–.987. Equal-trip diamond ratios .971–1.014. The fraction of strip times beyond 2048 changes by at most about a percentage point. These diagnostics weaken explanations based solely on these measured arrival classes, oversampling repeaters or common long strip traps. They cannot rule out other state variables or rare traps further in.

P2 passes in all six. Deep exits per launching trip rise from 0.92–4.70 to 2.65–18.47 across rules. Longer waits contribute more than increased counts in five. For RLLLRRLRRRLR the count term is 31,270 steps per trip versus 29,839 for duration. Both matter. This split is an identity once paths are known. A predictive test needs information independent of the ant's future wait.
## Exploratory benchmark · 2026-12-24T20:21:10.5856965+13:00

After seeing the narrow G2 multipliers, same follow cohort only, no new trajectories. Repeat search at a90f81d14849f4675390eb7aa81f57b85c4481bc with rules file and previous follow expression plus '|disk|circle'. Same ten plus local NR-20261224-fixed-exit-direction (primary P1 only). No exclusions or reopening. Use identical G2 support.

In a disk of radius R take the contour radius b=R−72. For planar diffusion with constant coefficient D the expected time to first hit that circle from radius r is (b²−r²)/(4D), by applying D times the Laplacian and setting zero boundary value. Starting at b−16 gives a mean proportional to R−80. Set R=sqrt(A/π) at the geometric midpoint of each area band. This ignores holes, departure locations, lattice anisotropy and actual within-band weighting. Predict this fixed multiplier also achieves median relative error <=.25 in >=5 rules. Compare paired RW to this disk and to all other same-rule starts' RW multipliers, using mean absolute relative errors averaged over starts and all mismatches. Expect the paired control to beat both in >=5 rules if the actual map and sites matter. Exploratory, no significance test. Verify a pure scale fixture and exact equality for constant multipliers.
## Disk holdout registration · 2026-12-24T20:22:05.4949508+13:00

Exploratory disk prediction passed, paired superiority failed (3/5, see results/disk.csv). Before new runs, repeat same search as exploratory at c2cf082aee6287f911df3b13047e1c81d18654b5. Same 11 matches and dispositions, no experiment Markdown hits for 2026122443. All six, no pruning. Fresh 202612244301..316, same setup, cap 2^29, four workers. Area [49152,98304) to [110592,221184), so planned radius ratio 1.5. Use m=24 and 72 with half-width 16. Same clocks and G2 support gates at BOTH centres on same starts. No shadow walks needed for scoring.

H. Use only the smaller mean deep wait for each start and centre times (1.5R−m−8)/(R−m−8), R as above. Require median absolute relative error <=15% and strictly better than scaling by 1.5 at BOTH centres, plus higher observed wait multiplier at 72 than 24 on >=12 paired starts, jointly for >=5 rules. Report between-start SD and compare also the change in observed multipliers against the predicted difference. No claim on full return or fitting D. Seed roles disjoint. No further tuning.

## Geometry transfer results · 24 December 2026

All 96 complete. [Per-start estimates](results/follow.csv) and [rule scores](results/geometry.csv) at c2cf082. G1, its MAE comparison, G2 and the repeat P1 passed on the five supported rules (16 starts each). RLLRRLLLLLLL had ten starts, below the gate. Its descriptive inward shift of .082 against .049 for the walk merits caution. P1 at 72 in these larger windows does not repair the initial support failure or the P1 miss at 48.

| Rule | Δ inward minus RW ± SD | Strip ratio minus RW ± SD | Median wait multiplier | Median error RW | Double | Disk, post hoc |
|---|---:|---:|---:|---:|---:|---:|
| RLLLLRLLRLRL |.001 ± .013|.000 ± .021|3.14|8.4%|36.2%|5.3%|
| RLLLRRLRRRLR |.012 ± .018|.023 ± .032|3.37|3.6%|40.6%|8.0%|
| RLRLLLLLLRLR |−.002 ± .014|.010 ± .014|3.00|4.4%|33.3%|5.7%|
| RLRLRLLL |−.001 ± .031|−.005 ± .055|3.20|6.2%|37.4%|10.7%|
| RLRLRRL |.000 ± .021|.000 ± .032|3.06|8.2%|34.5%|7.8%|

Actual inward shifts .035–.071, mean absolute prediction errors .010–.025, diamond ratios .993–1.007. Persistence median errors for waits 66.7–70.3%. One RW per event adds simulation noise, so signed agreement alone would be weak. A walker given the ant's exact sites in the target window gets considerable information. The [exploratory disk](results/disk.csv) with fixed multiplier 3.164 passed its tolerance too. The paired forecast beat both alternatives in mean error in only three rules. RLLLLRLLRLRL did slightly worse even against mismatched starts. This misses the exploratory criterion and leaves the added value of detailed site information uncertain.

## Reproduce

Run from the repository root on a clean checkout. Windows, Rust 1.99.1, Python 3.12.11, uv 0.9.0. Set a fresh target path. Use a new scratch tree for any changed specification. Each completed start checkpoints its CSV with an atomic .done marker. Interrupted starts rerun from the seed. Only run analysis after the whole stage succeeds. Output files under results are generated. Use a separate checkout to preserve existing results.

~~~powershell
$p='experiments/active/2026-12-fixed-exit'
uv sync --frozen
uv run --frozen experiments/_lib/lawmod.py @(Get-Content $p/rules.txt) --family F2
$env:PROPTEST_RNG_SEED=20261224
$env:RAYON_NUM_THREADS=2
cargo test --release --locked -j 2
$env:CARGO_TARGET_DIR='target/fixed-reproduction'
cargo test --release --locked --test first_passage
cargo test --release --locked --example 2026-12-fixed-exit -- --nocapture
cargo build --release --locked --example 2026-12-fixed-exit
$exe="$env:CARGO_TARGET_DIR/release/examples/2026-12-fixed-exit.exe"
Get-FileHash $exe
$env:RAYON_NUM_THREADS=4
uv run --frozen $p/scripts/analyze.py
foreach($stage in 'pilot','confirm','follow'){
  & $exe $p $stage
  if(!$?){throw $stage}
  uv run --frozen $p/scripts/analyze.py $stage
}
uv run --frozen $p/scripts/disk.py
& $exe $p hold
uv run --frozen $p/scripts/hold.py
uv run --frozen $p/scripts/nested.py
uv run --frozen $p/scripts/notebook.py
uv run --frozen blog/scripts/atlas.py --check
~~~

[Sampler](../../../examples/2026-12-fixed-exit.rs), [primary and geometry analysis](scripts/analyze.py), [disk diagnostic](scripts/disk.py), [holdout](scripts/hold.py). Original registrations 9200126, c3035e9, c2cf082 and 2a3b37e. Sampler SHA256 by stage, fresh release builds.

- Pilot a411f85 and confirm d76652f, 902CF1DFA5E1E22DA7387196B2DFE021477341490C4E77E85C62131560B8019A
- Follow a90f81d, E0E56E3F227AEE784660F1A51173EA77C8DDFAD49D106FC3B1E4D7704F308A9C
- Hold 69240c9, 7151CEAE131A16465955E9A2FDDB708E1AF09E3FC8854244FF9857DCB3164C0F

Start tables use suffixes _0 and _1 for bands. n counts launches there, trips counts distinct interior trips reaching m. In rule tables n counts eligible starts, nd requires positive deep counts, ng requires 40 deep exits per band. Unsupported rule rows are descriptive only. s0, s1 and s2 denote first arrival, return from shallow and return from deep. std uses shared mass, trip weights trips equally within start and pool weights all eligible launches together. Unsuffixed strip and diamond compare means by ratio, deep and tail by difference. count and duration without band suffix are midpoint contributions in steps. G1 residuals dp and dt are ant minus walk. scaled, double and persist are absolute relative errors. _sd denotes sample SD across starts and _med the median. Shared labels across rules make cross-rule independence unsafe.

Direct Manhattan-ball depth and offline first-hit checks ran at reduced width on rotor, random walk and patched ant. A synthetic recrossing separates clocks. The planar walk stays put in the depth coordinate half the time, so the exact mean is twice 16². With 20,000 trials each the two-sided mean was 514.565 and inward fraction .5042, folded lower-target mean 509.120. Synthetic mixture and pure slowing tests distinguish the estimators. No growth exponent was estimated.

## Nested waits · 2026-12-24T20:25:09.5589176+13:00

H failed. Post hoc diagnostic on identical holdout pairs. At 69240c9 repeat disk search with '|nested' added. Same 11 matches, no exclusion or reopening. Every 88→72 wait lies in a 40→24 wait because all paths start at the boundary and cannot skip contours. For each start, W24 = B + K W72 where K counts 88 exits per 40 exit, W denotes mean wait, B is the remaining time per 40 exit (can include visits above 72). Split the product difference symmetrically. On RLLLRRLRRRLR predict K growth accounts for over half of the mean W24 increase, with both diamond ratios within 10% of unity. Contrast the other supported rules. This is accounting on selected data.

## Holdout results · 24 December 2026

All 96 finished. [Joint support and errors](results/forecast.csv), [start estimates](results/hold.csv) at f694353. The disk forecast failed its panel test, three wins where five were required. At 72 alone it beat radius scaling with median errors below 15% in every supported rule. Means below are paired wait multipliers ± between-start SD. Errors are medians of absolute relative errors, disk versus 1.5. Final count is the number of starts with a larger multiplier at 72.

| Rule | n | W24 (forecast 1.637) | Errors % | W72 (forecast 2.082) | Errors % | Higher |
|---|---:|---:|---:|---:|---:|---:|
| RLLLLRLLRLRL |16|1.612 ± .125|5.8 / 7.2|2.092 ± .211|5.3 / 27.1|16|
| RLLLRRLRRRLR |16|2.280 ± .380|23.6 / 30.0|2.108 ± .177|6.6 / 26.9|5|
| RLLRRLLLLLLL |10|unsupported|—|—|—|—|
| RLRLLLLLLRLR |16|1.631 ± .142|6.8 / 9.0|2.010 ± .174|7.3 / 24.5|16|
| RLRLRLLL |16|1.653 ± .275|10.21 / 9.95|2.375 ± .534|11.3 / 31.5|16|
| RLRLRRL |16|1.649 ± .125|6.8 / 9.9|2.231 ± .205|7.8 / 33.0|16|

RLRLRLLL narrowly lost to radius scaling at 24. The stronger miss is RLLLRRLRRRLR. Its multiplier difference was −.173 ± .336 against +.445 predicted. Other supported differences were +.380 to +.722. [Finite signature](../../../notes/pruning-index/entries/NR-20261224-fixed-exit-disk.md).

[Post hoc accounting](results/nested.csv) also missed its count prediction. On RLLLRRLRRRLR, K grew from .648 to 1.278. Of 5,445 extra steps per 40→24 return, higher counts contribute 1,988 (36.5%), longer 88→72 waits 2,165 and the remainder 1,292. Other supported count shares range from 25.0 to 28.1%. The diamond ratios on the anomalous rule were .991 and .996. Multiple effects coexist. The clock at launch can miss trapping or directional memory later in the path.

## Implications

The added time is concentrated after inward exits. Local displacement changes little at the tested sites. Changes in exit direction and in deep waits are partly predictable from geometry. This favours greater accessible extent over a general local slowdown on this panel. The strongest counterexample to a universal disk model occurs at the shallower contour. A planar disk is only a proxy for Manhattan depth. Rule-dependent access to the core, nonuniform site sampling, changing shape, holes, correlations and field history remain entangled. The overlapping paths across centres are paired, never pooled as independent replicates. A start gate can select against fast or unusual growth.

For a fixed contour and offset, the disk calculation gives a wait asymptotically linear in radius **if** effective diffusivity remains constant. For this to yield cube-root growth, entries to such waits per boundary cycle must stay of constant order, other contributions must not dominate, and mean area gain per cycle must stabilise. Then dA/dt scales as 1/R and compact A proportional to R² gives R proportional to t^(1/3). The post-exit forecast tests only one link. Counts are visibly changing here. No causal intervention, asymptotic inference, regime classification or falsification-harness verdict is claimed. Next target the number of nested visits and the probability of reaching the first contour from the boundary.

The holdout uses no RW estimates. Earlier builds omitted the unused rw_wait column in raw pilot and confirmation files. An initial replay with the earlier binary rejected the follow argument before running that stage. The correct follow build completed the replay.

### Verification

The final sampler ran every stage again with two Rayon workers and an independent scratch tree. All nine result CSVs and all 300 status markers matched byte for byte. Raw follow and hold events matched exactly. For pilot and confirm the final raw event rows matched after accounting for the added zero column. Replays with the original binary also matched these raw files byte for byte. The default release suite passed 237 tests and the example passed four. The executed notebook reads evidence at 1b98467.
## From first access to growth · 2026-12-24T20:36:45.1630305+13:00

At fab79f1b36ab77e60b125e0b27b0ab44c09b0134 checked the 19 index entries (17 above plus the two fixed-exit signatures). Repeated rg -il -f rules.txt, hit NR-20261224-fixed-exit-disk only. Adding 'first.exit|transport|depth|2026122444|geometry|shadow|nested|repeat.visit|core access' hits the ten in geometry transfer plus NR-20261224-fixed-exit-direction and NR-20261224-fixed-exit-disk. The latter address P1 and H only. None covers new access, repeat or time per birth forecasts. No experiment Markdown or CSV seed prefix hit. Repeated F2. Include all six unchanged, skip and reopen none.

Use the same two holdout windows, board, cap, patch and four workers as H. Seeds 202612244401..402 development for validation only, 202612244411..426 confirmation. All claims conditional on the familiar rules. At each passage 24→40 start monitoring until first return to 24. Count N complete 88→72 waits inside it (must return to 72 before rearming). Keep zero counts. Shadow each actual 40 site by one independent symmetric walk through the same frozen map until 24, recording N and duration. This tests the role of the geometry and launch sites without feeding the walk later ant locations. Record total steps per band too. No peak or duration selection. Status, counts and pending per start. Require both bands complete, ≥100 passages from 40 across ≥10 distinct boundary excursions, ≥20 passages reaching 88 in each band for both ant and walk. Require ≥12 of 16 pairs per rule, ≥5 rules per panel. Equal paired starts, sample SD, first 40 per excursion sensitivity. Focal rule RLLLRRLRRRLR must itself qualify. No launch independence assumed.

A. K=E[N]=p M with p=P(N>0) and M=E[N|N>0]. Split its increase within start using midpoint weights. Expect repeat multiplicity M to contribute over half of the positive change on the focal rule, and larger M in ≥12 starts there. Predict its K ratio (mean of paired ratios) exceeds 1.6 and exceeds the walk's by ≥.25. If the walk reproduces the excess, look first to geometry and start composition. Compare each rule with a disk: harmonic hitting probability at depth x before returning to depth 24 is log((R−24)/(R−x))/log((R−24)/(R−88)). Thus p uses x=40, M=1/(1−p72) by restart at 72. Report changes and recurrence without assuming renewal in ants.

B. At representative radius R=sqrt(geometric midpoint area/π), approximate a 16-wide annulus by its mid-circle with radius b=R−m−8. If crossings per unit new area are proportional to b/R (uniform local traffic per unit contour length and per unit outer perimeter), and waits proportional to b, their time per new site scales as b²/R. Forecast LARGE from SMALL measured values, for m=24 and 72 independently, using only planned areas. Predict median absolute relative errors ≤.15 for crossing rate and ≤.20 for time per new site at BOTH centres, with time error strictly beating a plain 1.5 multiplier at 72, jointly on ≥5 rules. Compare to total steps per site and to holding the rate fixed. No estimated diffusivity. Growth test uses all passages, no future-based subset. For a direct growth forecast assume the remaining time per birth outside the 40→24 waits stays fixed, add predicted 40→24 contribution. Predict median relative error ≤.10 on ≥5 rules. Compare to multiplying the whole clock by 1.5 and persistence. This is a finite predictive test of assumptions behind the cube root, no exponent fit.

Require direct depth and offline path oracle on ant, rotor and walk, known annular splitting surrogate on a flat folded strip, composition-only fixtures, and agreement with nested totals on previously measured starts before confirmation.
### Instrument correction · 2026-12-24T20:38:21.7498661+13:00

Before confirmation a scaled rotor fixture exhibited a depth jump from 0 to 4 after filling a hole. The 24→40 definition requires observing 24 first. Arm only on 24, record starts above it after zero. Extend validation to all holdout starts, same index at c51bb8d as above, validation only. Preserve all earlier predictions and results.

### Core study reproduction

Use the same locked environment and release settings above. [Sampler](../../../examples/2026-12-fixed-exit-core.rs), [scores](scripts/core.py), [independent accounting check](scripts/holes.py). Initial dev and audit at 1f2470c used SHA256 0AD9E7D0EFC45D7574BEB358E3869A98EFD2EB51ED3F52FEB505F4F4420DFFAC. The extra independent stream at d710ed2 emits .holes alongside the same events. Fresh SHA256 E5457D0BF22923121A490FD0932C2F75A497EE7814DCC34BFB653340E7280BA2. Scratch checkpoints are per start. The audit and holes stages replay the same 96 earlier H starts for validation only. They are not new samples.

~~~powershell
$p='experiments/active/2026-12-fixed-exit'
$env:PROPTEST_RNG_SEED=20261224
$env:RAYON_NUM_THREADS=4
$env:CARGO_TARGET_DIR='target/core-reproduction'
cargo test --release --locked --test first_passage
cargo test --release --locked --example 2026-12-fixed-exit-core -- --nocapture
cargo build --release --locked --example 2026-12-fixed-exit-core
$exe="$env:CARGO_TARGET_DIR/release/examples/2026-12-fixed-exit-core.exe"
Get-FileHash $exe
foreach($stage in 'dev','audit','holes','core'){
  & $exe $p $stage
  if(!$?){throw $stage}
  if($stage -eq 'holes'){uv run --frozen $p/scripts/holes.py}
  else{uv run --frozen $p/scripts/core.py $stage}
  if(!$?){throw $stage}
}
~~~

Validation used directly scanned Manhattan balls and offline segmentation of rotor, walk and ant paths. A flat strip folded at depth 104 with absorbing endpoints at depth 24 has unfolded length 160. From 16 steps in, a planar simple walk has p=16/64, M=1/(1−48/64) and mean 2×16×144 steps since half the moves are lateral. Across 20,000 walks with stream seed 202612244400 we measured .25195, 3.95138 and 4585.994 (bias +.00195, −1.22%, −.48%). A synthetic skipped contour and pure probability and multiplicity shifts also passed after the corrections in the lab log.

### Correction to nested waits · 24 December 2026

The statement above that every 88→72 wait lies inside a 40→24 wait is false. A newly visited hole can open directly into a high-depth part of the field. The depth is Lipschitz on each fixed visited set, but the set changes on discovery. [Audit](results/core_audit.csv) and [separate milestone stream](results/holes.csv) reconcile every count and step in 192 H bands. On RLRLRLLL, 73 waits totalling 240,220 steps occurred before the first 24 of their boundary excursion. [Corrected nested results](results/nested_corrected.csv) supersede nested.csv for interpretation. K goes from .4183 to .6297 and the count share is 27.79% instead of 28.14%. Other rules agree, including RLLLRRLRRRLR. H measured separate first exits and its verdict is unchanged. The core study below counts only observed 24→40→24 passages. Time outside them stays in the total growth clock.
## Where does escape fail? · 2026-12-24T20:44:05.5711777+13:00

After core results, repeat at e1f593d with 'first.exit|transport|depth|2026122445|geometry|shadow|nested|repeat.visit|core access|reentry' plus rules.txt. Same 12 signatures and dispositions as core, no experiment Markdown hit for new prefix, no exclusion or reopening. Select focal RLLLRRLRRRLR and comparator RLRLLLLLLRLR (stable traffic, B and G pass). Other four not targeted, no panel extrapolation. Fresh radius-two starts 202612244501..516, same holdout windows, board, cap and workers. No changes to walkers.

On every return to 72 after 88 inside an armed 40→24 passage, measure whether the ant gets out to 24 before hitting 88 again. Each successful passage with N>0 yields exactly one escape in N attempts. Factor the escape chance as product of chances to reach 56 from 72, 40 from first 56, 24 from first 40, each before 88. At the actual start of each available stage launch two independent symmetric walks until its endpoints. Stage-specific launch sites come from the ant even for later stages. This standardises sites locally and need not reproduce one walk from 72. Also score a separate full walk from actual 72 to 24 or 88. Distinct from walkers launched back at 40 on entry.

For each paired start decompose log M growth into log(small escape probability / large) per stage. Require completed bands and ≥100 attempts at each stage, ≥20 escaping passages from ≥10 distinct boundary trips and positive walk success per stage each band. Require ≥12/16 pairs per rule. Weight starts equally. Predict on focal rule the last stage contributes over half of positive mean log M growth, and the mean full escape probability falls by ≥.04 more than on matched walks. Expect comparator full excess drop within ±.03. Report first attempt per 40 passage, first 40 per boundary trip, SD and sign counts. No inference of causality. Before fresh runs require synthetic stage ties, flat-walk splitting, independent attempt reconstruction and agreement with frozen core counts on previously used seeds.
## Tape replay registration · 2026-12-24T20:47:51.7041708+13:00

After the escape study, at 6aa98c408d7b2201e798b63142585899cecb605c plus local contour-traffic entry, rules.txt with 'first.exit|transport|depth|2026122446|geometry|shadow|nested|repeat.visit|core access|reentry|heading|intervention|shuffle' gives same 12 as core plus NR-20261022-additive-laws-order-blind, NR-20261028-wall-vs-memory-bounded-random-fresh-compact, NR-20261218-positive-speed-retrieval, NR-20261218-rear-square and NR-20261224-contour-traffic. These concern additive invariants, modified fresh ground, asymptotic speed, pair erasures and growth forecasts respectively. No exclusion, no reopening. No experiment Markdown seed prefix hit. Same two rules as escape, same conditions, 202612244601..616 each. Four workers. No reuse of these starts for tuning.

At the first 40 after a 72 outward attempt that got through 56, freeze before processing 40. Run until 24 (success) or 88. Use (i) original replay, (ii) reverse incoming heading only, (iii) uniformly permute phases separately within each exact depth 25..87, (iv) permute within depth AND current turn, preserving every next instruction. Actual launch position, shape and field outside stay fixed. One sample per shuffle arm and launch, fresh deterministic streams. No feedback into factual path. Record at most 2^20 steps per replay. Report censored episodes, bound success from unresolved, require zero censoring and exact original replay agreement for primary scoring. At least 100 launches per band in ≥10 boundary trips, ≥12 of 16 pairs per rule. Equal start weight and sample SD. Check against old traces, known synthetic cases and full permutation law before fresh runs. Edited states need not be reachable.

D = small minus large fraction reaching 24 first. For focal RLLLRRLRRRLR predict original D ≥.08, full shuffle reduces D by ≥.05, heading reversal changes D by <.03. Predict preserving next turns retains ≥75% of original D if currently visible instructions organise the barrier. Report paired changes in outcomes even if D is stable. Comparator RLRLLLLLLRLR should have |original D| and |full change in D| ≤.04. These are finite effects of specified interventions on sampled states. No claim that a site, turn or phase is individually necessary.

## Results on fresh starts · 24 December 2026

### Getting in and going back

[Start data](results/core.csv) and [scores](results/traffic.csv) at 37a4d01. All 96 completed. Five rules have 16 paired starts. RLLRRLLLLLLL has 11 and no verdict. The nominal disk gives p=.191→.216, M=3.078→3.465. K ratios below are means of paired ratios. The two contributions are mean differences in visits per 40→24 passage.

| Rule | p small → large | M small → large | K ratio ± SD | Walk ratio | Access | Repeats |
|---|---:|---:|---:|---:|---:|---:|
| RLLLLRLLRLRL |.165→.195|3.35→3.81|1.36 ± .14|1.32|.108|.084|
| RLLLRRLRRRLR |.197→.268|3.34→4.90|2.03 ± .70|1.41|.299|.373|
| RLRLLLLLLRLR |.167→.192|3.53→3.95|1.30 ± .10|1.29|.095|.077|
| RLRLRLLL |.127→.165|3.54→4.09|1.63 ± .73|1.63|.143|.078|
| RLRLRRL |.158→.192|3.38→3.88|1.41 ± .19|1.31|.123|.088|

Both A predictions passed on the focal rule. Multiplicity increased in 16/16. Its share of the increment was 55.5%, with large heterogeneity (repeat contribution .373 ± .380, access .299 ± .109). Keeping only the first 40 passage in each boundary excursion **reverses the ranking** (.277 versus .364). The decomposition is sensitive to which visits have weight. On the other four supported rules access contributes more. A walk given the 40 launch site but no later ant positions tracks K most closely on the comparator and RLRLRLLL. This is a conditional comparison, not proof of diffusive paths.

### Time per site added

Both B and the separate growth criterion failed with three wins rather than five. [Finite scope](../../../notes/pruning-index/entries/NR-20261224-contour-traffic.md). Predicted rate ratios 1.091 and 1.388 and time ratios 1.787 and 2.889 at 24 and 72. Table entries are median absolute relative errors in percent, per paired start. Plain scales total time per site by 1.5.

| Rule | Rate 24 | Rate 72 | Time 24 | Time 72 | Growth | Plain |
|---|---:|---:|---:|---:|---:|---:|
| RLLLLRLLRLRL |7.0|6.0|7.2|9.4|6.1|5.8|
| RLLLRRLRRRLR |25.7|13.6|8.4|20.4|12.0|9.9|
| RLRLLLLLLRLR |4.5|6.3|5.1|7.8|3.4|3.6|
| RLRLRLLL |11.0|15.9|16.9|28.4|12.3|14.7|
| RLRLRRL |3.1|13.2|9.9|12.9|7.6|7.4|

The inner time forecast beats both constant crossing rate (25.5–44.3% error) and uniform 1.5 scaling (46.3–59.8%) across all five. The total clock gains little against plain scaling. In RLLLRRLRRRLR crossings at 40 per added site fall to .854 of their old rate while the time per site spent in those waits rises to 1.914. The mean residual ratio is .790. A forecast can approximate a time budget while getting the factors wrong.

### The way out

[Attempts aggregated by start](results/escape.csv) and [stage scores](results/stages.csv) at 593ff71. Both rules have all 16 eligible fresh starts. Escape to 24 before another 88 from the return to 72 falls .302→.228 for RLLLRRLRRRLR. Walks launched there fall .315→.276. The excess drop is .0355 ± .0284, positive in 16/16 but below the registered .04. Comparator excess −.0026 ± .0139 passes. First attempts alone give focal ant drop .070, restricting to first 40 passages gives .091.

Each stage starts on first reaching its outer milestone during this attempt. Conditional ant chances, small→large, and contributions to mean log multiplicity change follow. Positive means harder escape.

| Stage | Focal chance | Focal log term ± SD | Matched walk log term | Comparator log term |
|---|---:|---:|---:|---:|
| 72→56 |.546→.512|.065 ± .032|.048|.035|
| 56→40 |.705→.662|.062 ± .054|.035|.035|
| 40→24 |.786→.672|.159 ± .078|.041|.027|

The final stage contributes 55.5% of .286 mean log growth and declines on 16/16 starts. This share concerns a different estimand from A. Walks launched at those same 40 sites fall only .805→.773. The outcome is whether 24 comes before 88. An attempt can wander through the whole interval before that decision. The location of the responsible instructions cannot be inferred from the launch contour alone.

### Escape and tape recipes

Use the core commands above with a fresh target, then these additional stages. [Escape scoring](scripts/escape.py) at 6aa98c4, fresh binary SHA256 E17B83E3346D357675F3549E2962D4E64D2653D58F09BA29935A44B8C039243C. Verify repeats two prior core starts for each targeted rule. The offline attempt check uses returns separated by 88 and compares the sequence with the streamed stages. Flat interval tests with seed 202612244500 and 20,000 walks each gave .4957, .66965, .74405 and .2476 against .5, 2/3, .75 and .25. The final sampler adds passive [tape replays](scripts/tape.py) at 5e96bbb, fresh binary SHA256 9D043D585E722B09E34A8EB536C7F4F9E82BFF50725F2539F5B9406B83689F9B.

~~~powershell
foreach($stage in 'verify','escape','sham','tape'){
  & $exe $p $stage
  if(!$?){throw $stage}
  if($stage -in 'verify','escape'){uv run --frozen $p/scripts/escape.py $stage}
  else{uv run --frozen $p/scripts/tape.py $stage}
  if(!$?){throw $stage}
}
~~~

The sham stage repeats escape seeds 202612244501..502, checking the factual traces and 8,685 fork points. The shuffle samples without replacement as sites are first read. In the constrained arm the pool is restricted to the same current turn. Every unread completion is irrelevant until visited. Conditional on earlier draws every eligible remaining index is equally likely, including after rejection fallback. Repeated reads use the edited cyclic clock. Original and reversed branches use the unedited tape. The sampler verifies natural outcomes and elapsed steps. Synthetic draws check full membership, uniqueness and first-draw frequencies. The common-site walk comparisons are observational controls, whereas the branch comparisons intervene on the same saved dynamical state.
## Does the colour distribution by depth matter? · 2026-12-24T20:51:26.7053458+13:00

After tape, index at 5e96bbbb28e77d0e09439bb30c395e90bc42067e. Prior tape search replacing 2026122446 with 2026122447 and adding '|gradient' yields identical 17 matches. No hits for new prefix in experiment Markdown. Same two words, no exclusion or reopening. All tape gates, conditions, board, windows, replay cap and workers unchanged. New starts 202612244701..716. Independent seeded arms on every same launch.

The depth shuffle preserved a potentially important input. Pool phases across the whole mutable annulus (25 through 87), permute uniformly without replacement, preserving the global phase histogram but removing depth dependence in expectation. Also try independent uniform phases over the rule. Retain earlier arms, and use the existing walk launched from each actual 40 as a geometry benchmark. Validate unchanged earlier branches on old tape starts and uniform sampling before proceeding.

Focal prediction: depth shuffle D≥.08 and pooling reduces it by ≥.05. Predict pooled and uniform D each within .03 of matched walk D. Comparator absolute depth versus pooled difference ≤.03. Report paired SD and signs. The main contrast between two randomisations tests retaining the observed phase distribution by depth in a randomised background. It cannot establish that this distribution is necessary in unedited fields. If pooling fails, consider global phase composition or walker-specific responses to geometry. No further model tuning on this sample.

### What changed when the tape was edited?

[Per-start](results/tape.csv) and [per-rule](results/interventions.csv) scores at 67f5766. All 32 starts and 70,144 launch sites completed, no replay cap, no original mismatch. D is the small minus large probability of getting from 40 to 24 before 88 after an outward crossing of 72 and 56. Entries are means ± sample SD across 16 paired starts. Positive D means harder escape at larger area.

| Rule | Unedited | Heading reversed | Depth shuffle | Next turns preserved |
|---|---:|---:|---:|---:|
| RLLLRRLRRRLR |.091 ± .049|.098 ± .062|.134 ± .061|.100 ± .045|
| RLRLLLLLLRLR |.025 ± .018|.025 ± .010|.030 ± .016|.029 ± .022|

Natural, heading and retention predictions passed, as did the comparator check. The full depth shuffle **failed in the opposite direction**. Original minus shuffled D was −.0432 ± .0379 (one positive pair), against ≥+.05 predicted. In small territories it increased mean escape from .759 to .782, in large ones it decreased it from .668 to .648. It changed which exit was reached on 35.3% and 44.3% of launches respectively (mean start fractions). Preserving next turns still changed 34.0% and 38.3%. A small aggregate difference can hide many changes of individual outcomes. The two shuffled arms have different permutation constraints, so their difference is not a fraction of information in the next turn.

### Removing the variation in colour mix across depths

[Starts](results/pool.csv), [summary](results/profile.csv). Registration 67f5766, sampler and scoring 12a78be, fresh SHA256 0A652EA1D997784A73AE77F15F16625EBF71B5F3511BA4FF7BAE3B266CD2EBA4. In the core reproduction sequence build the final binary and after tape run the following. The extend stage rechecks the first two earlier tape starts on each rule. All 8,503 launches matched on every pre-existing branch including duration. The uniform sampler passed its synthetic frequency check.

~~~powershell
foreach($stage in 'extend','pool'){
  & $exe $p $stage
  if(!$?){throw $stage}
  uv run --frozen $p/scripts/tape.py $stage
  if(!$?){throw $stage}
}
~~~

All 32 starts and 69,569 launch sites completed with no cap and no factual mismatch. Each D is a mean of paired differences ± between-start SD. The walks average two draws per site.

| Rule | Natural | Depth shuffle | Pooled shuffle | Uniform phases | Walk |
|---|---:|---:|---:|---:|---:|
| RLLLRRLRRRLR |.116 ± .100|.163 ± .134|.026 ± .023|.030 ± .020|.038 ± .017|
| RLRLLLLLLRLR |.027 ± .022|.034 ± .017|.024 ± .019|.024 ± .016|.028 ± .009|

All three predictions passed. On the focal rule retaining each depth's phase counts gave .787→.625 escape. Permuting the same overall set of phases across depths gave .803→.777. The paired contrast in D was **.137 ± .148** (13/16 positive, range −.030 to .437). Comparator .010 ± .025. Thus the broad result has substantial start dependence. Both pooled and uniform replays are within .013 of the focal walk in D. This does not imply equal paths, diffusion, or even equal absolute escape rates.

**What the intervention identifies.** The ant, incoming direction, site, visited shape, total phase counts in the annulus and stopping rule agree between the two permutation ensembles. Changing which phases may be assigned to each depth changes the escape contrast. Global colour composition alone is inadequate to reproduce the depth-shuffled result here. Local density profiles and the correlations induced by exact sampling within levels change together. The phase counts can also correlate with age, connectivity, prior visits and the selected launch sites. We have not demonstrated necessity in reachable natural states, identified a particular colour, or experimentally changed growth. One randomisation per arm per launch contributes Monte Carlo variation. The two rules were chosen after earlier results. Patch labels are shared. The starts, not the thousands of dependent launch sites, are the replication units.

The weak point in a universal geometric explanation is now concrete. In a compact disk with size-invariant transport, contour traffic per birth approaching a constant and a return clock proportional to radius would give the cube-root law. The forecast failed on two supported rules. The strongest outlier combines greater access with repeated failed escapes, especially on the way from 40 to 24. The next challenge is to predict site-level escape from the pre-launch depth histograms without target trajectories, then test whether the same feature predicts the number of returns per new site.

### Final checks for the extension

The two-worker replay reproduced all twelve extension result CSVs and 736 raw files from the four confirmation stages. The shared release suite passed 237 tests and the final core example passed seven. The notebook generator reads aed33a1 and runs after the pool stage. Run uv run --frozen experiments/active/2026-12-fixed-exit/scripts/notebook.py. The first notebook rerun returned a Windows invalid-handle status at shutdown despite saved outputs. Selecting the Windows selector event loop gave a clean exit. The finite misses are indexed in [contour traffic](../../../notes/pruning-index/entries/NR-20261224-contour-traffic.md) and [depth shuffle](../../../notes/pruning-index/entries/NR-20261224-depth-shuffle.md). The full-walk excess at 72 missed its .04 threshold. Treat it as a failed effect-size prediction, with its observed direction retained.
## Forecasting natural exits from the field · 2026-12-24T22:49:57.4427796+13:00

Prospective extension after the profile comparison. At 8aed834f3eb41232a5c4a270358afdfe6aefef27 listed the 21 index records, using the earlier checks of titles and predicates including the two new finite signatures. rg -il 'RLLLRRLRRRLR|RLRLLLLLLRLR|202612245|profile|phase|depth|escape|shuffle' in notes/pruning-index/entries found NR-20261025-{crawler-window-single-letter,kappa-exposure-classes-exposed-edge}, NR-20261026-wall-vs-memory-no-wall-porous, NR-20261028-wall-vs-memory-bounded-random-fresh-compact, NR-20261205-excursion-linear-scale, NR-20261218-{interior-area-spread,nine-letter-swap,positive-speed-retrieval,record-time,seven-slow-comparisons}, NR-20261224-{depth-shuffle,contour-traffic,fixed-exit-direction,return-transfer-moving,fixed-exit-disk}. Different mutants, walkers, asymptotic objectives or aggregate forecasts. Depth shuffle concerns without-replacement reduction only, not predictive risk. No 202612245 hits in experiment CSV or Markdown. F2 repeated on both rules. Include both previous pool rules, no exclusions or reopening.

Target RLLLRRLRRRLR and comparator RLRLLLLLLRLR. Same 24→40→24 eligibility and late 40 landmarks as pool, same [49152,98304) and [110592,221184) windows, cap 2^29, radius two patch, 4096 square, four workers. Replay prior 701..702 for validation only. Fresh seeds 202612245101..116 each. At each actual late 40 predict 24 before 88 on the unedited trajectory. Original replays must agree exactly. From the field before launch, independently assign every new site a phase with replacement from its exact depth (D), all depths 25..87 (P), or eight-cell bins floor((d−25)/8) (C). Each sampled site then advances normally. Four draws of each forecast per launch. Keep the prior permutation controls. Same cap 2^20, zero unresolved and ≥100 launches in ≥10 boundary trips per window, ≥12 pairs per rule. Record any failures without replacement of starts.

P. Score the probability forecast itself with mean squared error against the factual binary outcome. Estimate the infinite-draw Brier score using two independent halves of the four draws, multiplying their signed errors per launch. Average launches within window then windows within start and starts within rule. Report raw four-draw loss too. Predict focal P minus D loss ≥.005 and positive in ≥12 starts. Predict the improvement survives subtracting each error's own window mean (within-start, within-window gain ≥.002). This retrospective decomposition measures information beyond window means, not a usable forecast with known target means. Report first launch per boundary trip sensitivity. Comparator absolute gain ≤.003.

Q. Predict focal mean absolute error of the paired decline (small minus large) ≤.055 for D and below P. Predict mean D decline within .03 of the without-replacement depth shuffle, and at least .05 greater than P. Coarsening should preserve ≥75% of D minus P decline if a broad profile suffices. Report SD, support, finite simulation uncertainty and simple area-only baseline (previous unedited pool rule means). Before scoring check prior traces, sampling frequencies, same-site persistence and synthetic loss including independent forecast noise. No model trained on the fresh outcomes.

### Forecast score and reproduction

The predictors know the current site, heading, visited geometry and phase histograms. They never observe the factual next turn or future exit. Sampling with replacement applies only to the initial state of a site. Later visits read its updated colour. Lazy draws use separate deterministic streams derived from the patch seed and arm index. All profile windows and groups are fixed before observing the new outcomes.

For factual y and two independent two-draw forecasts a and b, the expected product (a−y)(b−y) equals (p−y)² for the underlying replay probability p. The raw four-draw squared loss is higher by (a−b)²/4 in each observation. Subtracting the product of window-average residuals from the mean product measures the within-window part. This is a retrospective decomposition of error. Only the raw column directly describes a deployed four-draw predictor. The correction assumes independent simulation streams and no selective censoring. The prior baseline reads [profile.csv](results/profile.csv) from the original pool stage. Starts have equal weight, each window contributes half, launches are equally weighted within windows. Variability across starts includes Monte Carlo noise. Repeated observations within a start do not supply independent uncertainty estimates.

[Scoring script](scripts/predict.py), sampler at 28c5ee5, registration 3c0609a. Same locked environment as above. Fresh release SHA256 8B65AF5C867056C0CACED7039788903CEDB85DAD4B3A0E990AF2904736D1D273. The precheck needs the earlier pool scratch files, regenerated by the pool recipe above. Use a clean checkout to preserve the original CSVs.

~~~powershell
$p='experiments/active/2026-12-fixed-exit'
$env:RAYON_NUM_THREADS=4
$env:PROPTEST_RNG_SEED=20261224
$env:CARGO_TARGET_DIR='target/forecast-reproduction'
cargo build --release --locked --example 2026-12-fixed-exit-core
cargo test --release --locked --example 2026-12-fixed-exit-core
$exe="$env:CARGO_TARGET_DIR/release/examples/2026-12-fixed-exit-core.exe"
Get-FileHash $exe
foreach($stage in 'precheck','predict'){
  & $exe $p $stage
  if(!$?){throw $stage}
  uv run --frozen $p/scripts/predict.py $stage
  if(!$?){throw $stage}
}
~~~
## Splitting the profile · 2026-12-24T22:53:20.6927870+13:00

At 28c5ee51257e579ba67796b43eba6a7d657fbe50 repeated rg -il 'RLLLRRLRRRLR|RLRLLLLLLRLR|2026122452|profile|phase|depth|escape|shuffle|current.turn|gradient'. Same 15 matches and decisions as the forecast preflight. Fresh 202612245201..216 after precheck 202612245101..102. Same rules, area windows, gates, site and start weighting, four workers. Prior P failed its positive-start and within tests, Q missed MAE, independent and coarse profiles retained the aggregate effect. Test the mechanism in the randomised fields and try a conservative unedited forecast.

Factor the empirical phase distribution at a site into its probability of an immediate right turn, then its phase conditional on that turn. Sample each component from either the whole annulus or its eight-cell depth bin. P and C are the existing whole and coarse arms. T keeps only the depth dependence of the immediate turn. H keeps only depth dependence conditional on the turn. If a requested class is absent in that bin, fall back to pooled phases of that turn and record the count. Additionally use the local bin distribution only at depths 25..40 (O) or only at 41..87 (I), pooling elsewhere. Bin 33..40 ends exactly at 40. Four independent replays per arm per site. Every new site gets a complete phase, which advances normally. Validate all old branches, toy conditional laws and synthetic scoring before testing.

Let g(X) be the small minus large escape probability of arm X, averaged across starts. Predict focal g(C)−g(P)≥.05. If later instructions carry the signal, expect the midpoint H contribution [(H−P)+(C−T)]/2 ≥70% of this positive change, with H>T on ≥12 pairs. Predict the O contribution [(O−P)+(C−I)]/2 ≥70% if the shallow band is responsible. Report interactions C−T−H+P and C−O−I+P. Expect comparator absolute C−P ≤.03. No inference to unedited phase necessity.

Predict natural escape conservatively by averaging the previous pool rule-window probability and the C forecast 50:50, shrinking exaggerated declines toward the prior. Require focal decline MAE <.055 and below both prior and C, and simulation-corrected loss below both overall. Separately score within-window gain over the prior and report four-draw error. These scores use the same starts as the factor test. No change to earlier verdicts.
## Shallow turn profile · 2026-12-24T22:57:19.7338697+13:00

After the factor results, at 788b4eb1fe1024cfd7c0aa2643d4200410504da1 plus local NR-20261224-profile-forecast, repeat 'RLLLRRLRRRLR|RLRLLLLLLRLR|2026122453|profile|phase|depth|escape|shuffle|current.turn|gradient|right.turn' under index entries. Same 15 plus that signature, which only covers an uncalibrated site forecast. No hit for 2026122453 in experiment Markdown. No pruning. Earlier factor arms suggest overlapping immediate-turn and outer-band contributions, which need a joint test. Same two rules and all factor setup and support requirements. Train on the 201..216 factor starts only. First two as intervention validation, then fresh seeds 202612245301..316. Four workers.

In the independent-site model compare P with full T, and with T only at 25..40 (S) or only at 41..87 (J), using P elsewhere, four draws each. Predict g(T)−g(P) ≥.04 on focal, S alone retains ≥75% of the positive T effect and S>J on ≥12 paired starts. Compare comparator |T−P| ≤.03. This tests edited trajectories.

Before launching any replay count the fraction of cells currently instructing R in each of 25..32 and 33..40. Use these two fractions and log2(area/49152) in a rule-specific linear probability forecast of natural exit. Compare to log area alone. Fit both by weighted ridge on training starts with unit total weight, equal weight per start and per band, equal launches within band. Standardise by weighted training SD, penalise slopes by .01 times sum of squares added to weighted MSE, leave intercept free. Clip predictions to [0,1]. No replay results or target data for fitting. On focal expect paired decline MAE below .055 and below area alone, and Brier gain ≥.002 overall, positive on ≥12 starts. Predict <.002 absolute within-window gain, given prior poor resolution. Report first-per-trip sensitivity, SD and comparator results. Validate feature counts, previous trace identity, synthetic fits and freeze weights before testing. No further model choice on these test starts.

## 24 December · what the profile predicts

Three separate panels all cleared support, 16 starts per rule per panel, no capped exits or missing turn classes. The ± values below are sample SD across paired starts. The shared seed ranges across rules do not create independent replication of a rule family. RLLLRRLRRRLR was selected for a large repeat effect. All panel scores use launch weighting within a start-window unless marked first per trip.

1. [Exact and coarse forecasts](results/prediction.csv), [starts](results/predict.csv), 68,669 launches. Focal natural decline .10655 ± .09475. Independent exact depth D gave .14886 against depth permutation .15535 and pooled P .03406. Eight-cell C gave .15212. Replacement and coarsening passed. The comparator D minus P was about .005. Focal simulation-corrected Brier loss .20805 against .22135 pooled, gain .01330 ± .02707, only 11 positive starts. Centred gain .00053 ± .01114. Both predictive criteria missed. First per trip gain −.00727 ± .03249. Raw four-draw losses .25657 and .26199 both exceed the historical .21011. Mean absolute decline error .06856 ± .07148 beat pooled .10213 but missed .055 and trailed the prior .06458. Comparator gain −.00152 ± .00595 met its bound.
2. [Component swaps](results/components.csv), [starts](results/factor.csv), 68,961 launches. Focal natural .09536 ± .05042. C .13669, P .03311, T .10936, H .03651, O .12369, I .03910. Of C−P .10358 ± .07642, conditional phase received .01536 ± .01894 (14.8%), immediate turn the remaining 85.2%. H beat T on 0/16. The separate location split gave 90.8% to 25..40 (.09409 ± .06674). Interactions .02394 and .00701 respectively. The two percentages overlap. Comparator C−P .00058. Blend passed with decline error .03234 ± .03939 against .04456 prior and .04971 C. Corrected loss .19717 against .19988 and .20024, within-window gain over prior .00158 ± .00405. Four-draw blend loss .20894 still lost to prior.
3. [Joint test](results/shallow.csv), [starts](results/joint.csv), 69,569 launches. Focal natural .10013 ± .07050. T .09883, S .08925, J .03192, P .02929. T−P .06954 ± .05322, S−P .05996 ± .05021. Ratio of means 86.2%, S>J on 14/16. Comparator T−P .00164 ± .01322. All intervention criteria passed. Matching the natural average closely was incidental. Edited trajectories need not resemble individual factual paths.

### Frozen fits on unedited exits

[Training starts](results/training.csv), [coefficients](results/weights.csv), [estimator](scripts/joint.py). In order, the columns measure log area, fraction instructing R at 25..32 and at 33..40. Evaluate intercept plus sum of beta times (feature−mu)/sd and clip. Features cover the whole indicated depth band before launch. Slopes are conditional associations. The model sees current territory at both sizes, never future exit, elapsed duration or ultimate maximum.

On the focal panel the two fractions reduced absolute decline error from .05102 to .03173 ± .02417 (11/16 improvements, paired reduction .01929 ± .03778). The average decline forecasts .09665 and .09352 actually favour area alone against .10013. The advantage is in tracking differences **between starts**. Brier loss .201031 to .199158, gain .001873 ± .001628 positive on 14/16. The .002 test failed. Centred gain .000653 ± .000647 met the small-gain prediction. First launch per trip still gives gain .001623 ± .001915 and errors .06374 versus .05190. Comparator errors .00884 and .00884 with gain −.0000175 ± .0000752.

The artificial phase assignments isolate the role of where turn probabilities vary in this edited ensemble. Natural variation might come from prior paths changing the field, contention between available routes, or a different mix of arrival states. A shallow turn fraction can proxy all three. Even perfect predictions here would still require predicting entry frequency, subsequent repeats, time per visit and boundary advance to explain width growth.

### Reproduction after predict

Registration b183934, sampler 788b4eb, factor evidence and joint registration d697c09, fitted weights and final code 27f3ee1, test evidence a29b7c7. Fresh release SHA256 for factor 910BAAA665F8181DCB5AA2489168463957A91995A35C7546E61C97C2F20F5FB0 and for fit and joint 2DFDDB169D541687964107AB3FF31F0D5951ED996207310DB684DC3C30904179. Use the same locked Windows environment, repository root, p and four workers as above. Use fresh build directories for each historical binary. To reproduce together with final code after predict, run in a clean reproduction checkout.

~~~powershell
$env:CARGO_TARGET_DIR='target/profile3'
$env:PROPTEST_RNG_SEED=20261224
cargo build --release --locked --example 2026-12-fixed-exit-core
if(!$?){throw 'build'}
$exe="$env:CARGO_TARGET_DIR/release/examples/2026-12-fixed-exit-core.exe"
Get-FileHash $exe
cargo test --release --locked --example 2026-12-fixed-exit-core
if(!$?){throw 'tests'}
foreach($stage in 'factorcheck','factor','fit','jointcheck','joint'){
  & $exe $p $stage
  if(!$?){throw $stage}
  $script=if($stage.StartsWith('factor')){'predict'}else{'joint'}
  uv run --frozen "$p/scripts/$script.py" $stage
  if(!$?){throw $stage}
}
uv run --frozen $p/scripts/notebook.py
~~~

In the original run the Rust jointcheck preceded fit, then the Python checks ran before fitting. The script above runs fit first to supply feature traces for that comparison. The checkpoints live under scratch by stage and seed. Use empty scratch for a fresh simulation. Prior traces agreed at 9,002 precheck and 8,526 factorcheck launches. Independent counts and common arms agreed at 8,934 jointcheck launches. All 68,961 training traces recovered the shared six arms. Synthetic tests include fair-coin loss, a known conditional phase distribution, unequal replication of two training points, clipping and zero within-window variance.

See the finite pruning entries [profile forecast](../../../notes/pruning-index/entries/NR-20261224-profile-forecast.md), [later phase](../../../notes/pruning-index/entries/NR-20261224-later-phase.md) and [shallow score](../../../notes/pruning-index/entries/NR-20261224-shallow-score.md). A small positive gain missing a numerical threshold says little about its population value.

## Where does the shallow contrast first appear? · 2026-12-25T09:20:39.5842234+13:00

At fe985d6f4578bf1f72767e2ece804ec29b0c6140 listed and inspected all 24 index titles and predicates. rg -il 'RLLLRRLRRRLR|RLRLLLLLLRLR|202612250|shallow|membership flux|turn fraction|rewrite' notes/pruning-index/entries returned NR-20261224-{contour-traffic,depth-shuffle,fixed-exit-disk,later-phase,profile-forecast,shallow-score}. Those cover specific panels of traffic or disk forecasts, shuffling, conditional phase and escape losses. None covers the history of the same cells at successive depths. No 202612250 match in experiment Markdown or CSV. Run both joint rules, no exclusions or reopening. Repeated uv run --frozen experiments/_lib/lawmod.py RLLLRRLRRRLR RLRLLLLLLRLR --family F2. These additive constraints do not determine which cells enter.

RLLLRRLRRRLR (focal) and RLRLLLLLLRLR (comparison), fresh radius-two patch seeds 202612250101..116 per rule, 4096 square, cap 2^29, four CPU workers. As in joint, sample before each late 40 launch (88→72→56→40 inside an armed 24→40→24 passage). Windows of visited area [49152,98304) and [110592,221184). Require completed runs with ≥100 launches in ≥10 trips per window, ≥12 paired starts per rule. No replacement. Validate launch selection, current counts and outcomes on joint seeds 202612245301..302 only. Check history against direct snapshots on synthetic paths with depth jumps and repeat writes before the test.

At each launch take **today's** members of 25–32 and 33–40. For those same cells count the fraction instructing R now and when their depth first reached or exceeded each of 1, 9, 17 and 25 (also 33 for the second strip). Geometry only deepens. The fraction at 25 records what entered, and current minus entry is the net effect of later writes on those cells. This is a retrospective identity, conditional on membership and arrival, with no claim about what an altered ant would have done. Subtract large-window from small-window means, averaging launches within window and starts equally. Report paired sample SD. Repeat using the first launch per boundary trip and using pre-departure snapshots at every multiple of 1024 area in each window (first hit, no launch conditioning). Require both strips nonempty for measurements, report any gaps.

Prediction. Cells near the edge build up the contrast and carry it inward. On focal 25–32 expect a current decline ≥.08, the mean entry-at-25 decline ≥75% of that positive mean, and entry decline positive on ≥12 starts. Predict less than half of current decline already present at depth 1. Expect the ≥75% share also under uniform area sampling and an absolute current decline <.02 on the comparator at launches. Report the second strip and intermediate depths descriptively. Also record fraction touched since strip entry and both directions of turn change to distinguish cancellation from little writing. No refitting or exponent estimate.

### Between starts · 2026-12-25T09:23:10.2290340+13:00

Secondary prediction for the focal launch sample, before opening fresh data. A large share of the mean could coexist with rewrites driving all the variation between starts. Use sample covariance of the entry decline and current decline divided by variance of current decline (undefined at zero variance). Entry and net rewrite shares add to one but can lie outside [0,1]. Predict entry share ≥.5 across starts at 25–32. Report leave-one-start-out range. This measures alignment, not explained variance.

### Turn history recipe

Registration f47f4e3 and 046e70b, implementation 046e70b5de86940a345ed6d9e4c5aac6bbba9fe1. Windows, Rust 1.99.1, uv 0.9.0, Python 3.12.11, locked project. Fresh release SHA256 9865C84BCF8513618FDA8D9DD3543898E980A6E022ED6FC724388B020D80AE01. Run from the repository root in a clean reproduction checkout. The validation stage reads prior scratch/joint from the preceding joint recipe. The fresh measurement needs no prior output.

~~~powershell
$e='experiments/active/2026-12-fixed-exit'
$env:PROPTEST_RNG_SEED='20261019'
$env:RAYON_NUM_THREADS=4
$env:CARGO_TARGET_DIR='target/turn-history'
cargo test --release --locked --example 2026-12-fixed-exit-history
if(!$?){throw 'test'}
cargo build --release --locked --example 2026-12-fixed-exit-history
if(!$?){throw 'build'}
$exe="$env:CARGO_TARGET_DIR/release/examples/2026-12-fixed-exit-history.exe"
Get-FileHash $exe
foreach($stage in 'historycheck','history'){
    & $exe $e $stage
    if(!$?){throw $stage}
    uv run --frozen --offline $e/scripts/history.py $stage
    if(!$?){throw $stage}
}
~~~

The Rust example saves a turn bit for each threshold. A departure updates only bits for thresholds strictly deeper than that departure. Inductively, at any crossed threshold the bit holds the state just after the last shallower departure, or the initial state if there was none. This also handles hole fills that jump over thresholds. A separate flag records any departure since entering each strip. The property test checks the bits and flags against direct first-crossing snapshots. The joint replay matched area, counts, destinations, passage delays and trip grouping on 8,648 old launches. Seed checkpoints appear under scratch by stage. [history.csv](results/history.csv) gives window means by start. eK means R fraction on entry at K, now is the current fraction, lr and rl are fractions of all members with opposite entry and current turns, net = lr − rl. These compare endpoints even for cells written many times. The second strip uses entry 33 for these last three fields. Window 0 is smaller. The notebook calculates covariance shares and the leave-one-out range.

## When does a cell turn right again? · 2026-12-25T09:25:02.8071443+13:00

At cffb1f5c9a78190e33bc2bb2c3fd97e4705a7c1f the same 24 index records are unchanged since title and predicate review. rg -il 'RLLLRRLRRRLR|RLRLLLLLLRLR|2026122502|revisit count|three revisits|turn fraction' notes/pruning-index/entries again found NR-20261224-{contour-traffic,depth-shuffle,fixed-exit-disk,later-phase,profile-forecast,shallow-score}. None tested conditioning entry turns on prior writes. No 2026122502 matches in experiment Markdown or CSV. Include both exact history rules, no pruning or reopening. Same F2 checks as above.

RLLLRRLRRRLR begins RLLLR. A cell with one boundary departure starts depth 1 at phase 1, then needs three interior departures to instruct R. Further visits can undo that. Repeated boundary visits can also change the required count. Is the observed difference mostly in getting to three, or in the phase mix among cells that get there?

Use only the uniform area grid and 25–32 members, same rules, patch, hardware budget, windows, grid size and cap as history. Validate on 202612250101..102. Then 202612250201..216 per rule. Require completion and all 48 + 108 snapshots with nonempty strip and both groups below, ≥12 supported pairs per rule. At each snapshot count departures at depths 1–24 for each current member. Let h be fraction with ≥3, u and v the conditional R fractions at depth 25 for ≥3 and <3 respectively. Average cells equally within snapshot, snapshots equally within window and starts equally. Form window h and conditional u,v from the corresponding joint masses divided by group masses, preserving this weighting. Check reconstructed phase and current strip counts against the earlier instrument.

For x in h,u,v let Δx mean small minus large and bar denote the midpoint. Then ΔR = Δh(ū−v̄) + h̄Δu + (1−h̄)Δv. Predict on focal that ≥90% of members at each size start depth 1 at phase 1 (panel means), ΔR ≥.08, and the first term supplies ≥70% of this positive panel mean with positive contribution on ≥12 starts. Predict |ΔR| <.02 on comparator. Report all terms, SD and phase-1 exceptions. This is an accounting test. Membership at observation may itself depend on the turns. No new estimator of growth.

### Validation amendment · 2026-12-25T09:26:35.5976940+13:00

On 101..102 validation, revisitcheck initially stopped on the comparator support assertion. All 312 comparator snapshots lacked the <3 group. Zero empty groups on focal. Preserve the support gate unchanged. If support fails, the conditional split and registered verdict are unavailable. Report unconditional ΔR and h descriptively for any complete starts without imputing a missing conditional mean. Added empty counts and changed validation to require complete grid and agreement rather than two supported comparator starts. Freeze before 201..216.

### Revisit recipe

Registration dd89ce4 and validation amendment f9c851cbfe85f60fd5619d917e941df37c3e7916, which also pins the revised example and scripts/revisit.py. Same locked environment and flags as turn history. In the preceding PowerShell recipe use a fresh target/turn-revisit, replace the stage list with 'revisitcheck','revisit' and history.py with revisit.py. Run after history to supply validation traces. Fresh release SHA256 265FD26C2ADC3FE1B4EC1F64358C044B7F49789EFBF01DAD6C9F4AB82B3ADED6. Synthetic unequal-size mixture and per-cell phase checks passed. All 624 prior snapshots matched current and entry counts, strip sizes and area.

[revisit.csv](results/revisit.csv) has one row per start. Suffixes 0 and 1 are small and large windows, unsuffixed proportions give their difference. one is the phase-1 share at depth 1. right is the R share at 25. h, u and v are defined above. mix, high and low give the three additive terms in formula order. empty counts snapshots missing a group. Only unconditional right and h alongside run metadata are available for completed unsupported starts. The uniform area grid supplies 156 snapshots per completed start. Neither this panel nor history estimates variability by treating those as independent.

### 25 December · the turn difference arrived with the cells

All 32 history starts completed with no empty strips, 24,778 focal launches and 45,376 comparator launches. Each row below is a difference in percentage points between small and large windows for RLLLRRLRRRLR. ± is sample SD across 16 paired starts. The first four rows look back at the same cells that are at depths 25–32 at launch. Each past threshold is crossed at a different time for each cell.

| When the turn was read | Small R % | Large R % | Difference ± SD (pp) |
|---|---:|---:|---:|
| Entry at 1 | 0.52 | 0.33 | 0.19 ± 0.11 |
| Entry at 9 | 12.51 | 8.11 | 4.40 ± 4.26 |
| Entry at 17 | 26.90 | 17.30 | 9.59 ± 8.29 |
| Entry at 25 | 39.25 | 27.00 | 12.25 ± 7.68 |
| Launch | 44.47 | 32.52 | 11.95 ± 6.89 |

All history predictions passed. The entry difference was positive on 15 starts. Entry supplied 102.5% of the mean launch difference. Its covariance share was 1.092 (leave-one-out 1.052–1.135). Later net changes slightly damped the difference. At least one write since entry occurred for 66.67% versus 48.94% of members. L→R endpoint changes contributed +4.27 ± 2.32 points to the difference, R→L contributed −4.57 ± 2.80, leaving −0.30 ± 1.68. Large gross changes can almost cancel. First launch per trip gave entry 12.27 ± 7.75 and current 11.97 ± 6.86. Uniform area sampling gave 12.37 ± 7.52 and 12.00 ± 6.75. In the deeper strip launch sample the difference fell from 12.25 ± 7.32 at 33 to 10.68 ± 5.79 at observation. Comparator 25–32 current difference was 0.013 ± 0.113 points.

### A threshold that worked for an unexpected reason

In the separate revisit panel all 16 focal starts qualified. The depth-25 entry difference was 11.72 ± 7.07 points. Cells with ≥3 interior writes made up 67.14% versus 47.17%, a difference of 19.97 ± 12.33 points. Within that group 58.03% versus 58.06% instructed R. Below three writes, 2.52% versus 1.32% did. The composition term supplied 11.22 ± 6.95 points (95.7% of the mean, positive on 16/16). Conditional changes supplied −0.012 ± 0.391 points in the upper group and +0.513 ± 0.263 below three. These meet the decline and composition criteria.

The phase rationale failed. Only 48.93 ± 0.19% and 49.33 ± 0.12% were in phase 1 at depth 1, far below 90% ([finite signature](../../../notes/pruning-index/entries/NR-20261225-phase-one.md)). Several phases can instruct L. Neither the number of boundary departures nor their distribution follows from a single turn bit. The ≥3 right fraction happens to be close to 7/12, the fraction of R in this rule. A full phase histogram would test uniformity.

Comparator RLRLLLLLLRLR had 2,480 empty lower groups among 2,496 snapshots, no eligible pair. All runs completed. The overall entry difference was 0.126 ± 0.394 points descriptively. The conditional comparison and registered comparator verdict remain unavailable.

These calculations condition on later membership. They do not measure what would happen if writes were prevented. Differences in traffic and boundary advance could both change exposure to writes. The ant could also alter which cells are still in the band. Distinguishing fewer visits from shorter time available requires measuring exposure from entry at 1 to entry at 25. No prediction of large territories from small ones or derivation of the growth exponent follows here.

Rerun uv run --frozen --offline experiments/active/2026-12-fixed-exit/scripts/notebook.py for the figure and paired arithmetic. With RAYON_NUM_THREADS=2 and a separate empty experiment scratch directory, both fresh stages on the revised binary reproduced all 128 raw files and both summary tables byte for byte. PROPTEST_RNG_SEED=20261019 cargo test --release --locked -j 2 passed 237 tests. The explicit example test passed separately.

## Does the boundary leave less time for a third write? · 2026-12-25T12:21:14.5735074+13:00

At de818dd1d193580089bdfe5ceeb354ad03c3d71e, listed 25 entries, retaining the title and predicate review of the previous 24 and reading NR-20261225-phase-one. rg -il 'RLLLRRLRRRLR|RLRLLLLLLRLR|202612251|third (visit|departure)|time at risk|exposure time|three interior writes' notes/pruning-index/entries returned NR-20261224-{contour-traffic,depth-shuffle,fixed-exit-disk,later-phase,profile-forecast,shallow-score} and NR-20261225-phase-one. None tested elapsed time for interior departures. The last record covers only the 90% phase-1 prediction. No 202612251 hits in experiment CSV or Markdown. Include both exact rules, no pruning or reopening. Repeated uv run --frozen experiments/_lib/lawmod.py RLLLRRLRRRLR RLRLLLLLLRLR --family F2, which does not fix residence times.

RLLLRRLRRRLR (focal) and RLRLLLLLLRLR (comparator), fresh 202612251101..116 each. Same radius-two patch, 4096 square, cap 2^29, four workers, first hits at every multiple of 1024 visited cells in [49152,98304) and [110592,221184). Each start needs completion, all 48 + 108 snapshots with at least one member at 25–32, at least 12 paired starts per rule. No gate on successes. Equal snapshots per window, equal members per snapshot, equal starts, report paired sample SD. Validate against prior revisit 202612250201..202, synthetic unequal weights and direct geometry before fresh runs.

For each member let B and E be the first step times when its depth reaches or crosses 1 and 25. Count departures at t in [B,E). Available time T = E−B. Wk = t+1−B on the kth such departure, infinity if absent. Keep T=0 and all failures. Within each patch, independently draw one small and one large window observation with the above weights. Stop **both** histories at min(Ts,Tl). Compute the exact weighted fraction reaching each k=1,2,3 in this common prefix, without drawing random pairs. Compare small minus large. The full difference equals the common-prefix difference plus the net contribution from extra steps on the longer side. This estimates what happened in shared time, with no hypothetical continuation or assumption of independent censoring. Boundary advance, traffic and selection into the sample can be coupled.

Prediction A. On focal expect a full third-write drop ≥.12 despite mean available time increasing (ratio of panel mean T large/small ≥1.25, longer in ≥12 starts). Predict the common-prefix third-write drop retains ≥75% of the positive full drop (ratio of means) and is positive on ≥12 starts. Expect comparator absolute full drop ≤.01. Prediction B. Most extra failures are cells receiving **no** interior write. Predict the mean first-write drop ≥75% of the positive third-write drop on focal. Report exactly 0, 1, 2 writes as well as ≥3. This asks about missing a first contact, not an absolute drop in the total number of visits.

Sensitivity for a larger board diluting visits. Replace each step by 1/current visited area, so elapsed time counts expected visits to a given cell under uniform site choice. Predict focal common-prefix drop on this clock ≤ half the ordinary common-prefix drop in absolute value if dilution alone explains the difference. Use integer increments floor(2^32/area), reporting units divided by 2^32. Also compare success after a common fixed number of steps, 2^18, stopping earlier for either cell that leaves. No exponent estimate. No transfer from the small territory alone.

### Exposure recipe and checks

Registration 1ad3484. Example and scorer f94b62a21f3562af975bcaa1b2fad9d528a8f0de. Same locked environment as turn history. Fresh release SHA256 6782BDAB533DEC476994E38B07DA513067567E05B885E11C583E42A1215CCC19. Run from root in a clean reproduction checkout. Only timecheck uses earlier scratch/revisit, generated by the revisit recipe. Per-seed .done files and binary event rows live under scratch. No pairing RNG.

~~~powershell
$e='experiments/active/2026-12-fixed-exit'
$env:PROPTEST_RNG_SEED='20261019'
$env:RAYON_NUM_THREADS=4
$env:CARGO_TARGET_DIR='target/third-visit'
cargo test --release --locked --example 2026-12-fixed-exit-time
if(!$?){throw 'test'}
cargo build --release --locked --example 2026-12-fixed-exit-time
if(!$?){throw 'build'}
$exe="$env:CARGO_TARGET_DIR/release/examples/2026-12-fixed-exit-time.exe"
Get-FileHash $exe
foreach($stage in 'timecheck','exposure'){
    & $exe $e $stage
    if(!$?){throw $stage}
    uv run --frozen --offline $e/scripts/exposure.py $stage
    if(!$?){throw $stage}
}
~~~

Depth ≥k is equivalent to having visited the closed Manhattan ball of radius k. Indeed the path to a nearest unvisited cell stays inside until its final step, so the depth equals that distance minus one. The maximum birth rank in each ball gives the first crossing, including any skipped threshold. Iterating a maximum over the centre and four neighbours computes the ball maxima. The seeded property test compared these ranks against online depth on irregular fills. All 624 prior snapshots matched membership and third-write counts.

[exposure.csv](results/exposure.csv) has one row per start. Suffixes _s and _l are window means, bare differences are small minus large. steps and units give available time T, hitK means Wk ≤ T, commonK and scaledK test the same event by the earlier deadline on each clock. For each successful cell sum its weight times the opposite window's survival probability P(T ≥ Wk), including ties. Average over all observations including failures with zero contribution. Sorting gives the exact product-weighted comparison. A small all-pairs test covers ties, zero availability and unequal weights. extra is hit3 minus common3. fixed is third success within min(T,262144) steps on each cell's own record. zero, one and two count exact departures as fractions. The relative rounding error per scaled step is at most 221184/2^32. This bound concerns the clock, not the effect of near ties on the estimated probabilities.

## Are two groups actually at the same visit count? · 2026-12-25T12:25:46.0343021+13:00

At db31e438369f33a44d56357983757f75c9e21a59 confirmed 25 unchanged records. rg -il 'RLLLRRLRRRLR|RLRLLLLLLRLR|2026122512|boundary departures|two writes|phase histogram|phase uniformity' notes/pruning-index/entries returned NR-20261224-{contour-traffic,depth-shuffle,fixed-exit-disk,later-phase,profile-forecast,shallow-score} and NR-20261225-phase-one. The last concerns phase at first entry irrespective of later writes. None addresses actual totals or the phase histogram at 25 conditional on prior writes. No experiment Markdown or CSV hit for 2026122512. Include both exact words, no pruning or reopening. Same F2 check. The pending first-contact miss concerns different starts and a different objective.

Same two rules, patch, uniform area windows, 25–32 members, seed weights, cap and grid as exposure. Validate using 202612251101..102 only, then fresh 202612251201..216 on both rules. Let b count departures while depth is zero and i count those at 1–24. Count actual writes through entry at depth 25, including the first departure. A nonzero initial phase is not a write. Use the same weighted masses as revisit and divide joint by marginal mass within each start-window for conditional proportions. Require complete grids and ≥12 supported pairs per rule. Conditional tests require ≥.01 window mass for each conditioning group on both sides. Keep the unconditional test regardless of conditional support.

P. A common two-write population. Predict focal P(b=2 | i=0) and P(b=1 | i=1) both ≥.90 in both windows as panel means. Predict large minus small change of P(b+i=2) ≥75% of the positive change of P(i<3), with positive total-two change on ≥12 starts. Report b=1, b=2 and other for each group. Comparator absolute total-two change ≤.01. No conditional prediction for comparator.

Q. Approximate phase uniformity. For i≥3 cells, compute the 12-bin phase distribution on entry at 25, including the patch offset. Near 7/12 right turns might reflect nearly uniform use of the 12 phases. Predict focal mean total variation from uniform ≤.025 in each window. Use half the L1 distance per start-window, then average. Report all bins and comparator. No claim of independent sites.

### Absolute counts recipe

Registration 6c5be23, implementation de00684fa2aa1767649b7095ed8e5059976b3966. Same locked setup as exposure above, fresh release SHA256 DB0FECF1411A6D135CE06ED02495CE2FBF37989C9F35E048D0F9561C5C174B99. Run after exposure for the validation files.

~~~powershell
$e='experiments/active/2026-12-fixed-exit'
$env:PROPTEST_RNG_SEED='20261019'
$env:RAYON_NUM_THREADS=4
$env:CARGO_TARGET_DIR='target/third-visit-boundary'
cargo test --release --locked --example 2026-12-fixed-exit-history
if(!$?){throw 'test'}
cargo build --release --locked --example 2026-12-fixed-exit-history
if(!$?){throw 'build'}
$exe="$env:CARGO_TARGET_DIR/release/examples/2026-12-fixed-exit-history.exe"
Get-FileHash $exe
foreach($stage in 'boundarycheck','boundary'){
    & $exe $e $stage
    if(!$?){throw $stage}
    uv run --frozen --offline $e/scripts/boundary_writes.py $stage
    if(!$?){throw $stage}
}
~~~

[boundary.csv](results/boundary.csv) uses _s and _l for windows. Bare total2 and low are **large minus small**, changes in the fractions with exactly two total and fewer than three interior departures respectively. zero_b1, zero_b2 and zero_other condition the boundary count on i=0. one conditions on i=1. Empty fields indicate insufficient support. p0..p11, right and tv describe the conditional phase distribution at 25 given i≥3, its R mass and total variation from uniform. The phase accounting checks both (initial+b) and (initial+b+i) modulo 12 against the walker. The no-write, one-write, ≥3 and membership counts matched all 624 earlier snapshots on the exposure panel's first two seeds per rule. Synthetic controls check a uniform phase sample, weighting and absent groups.

### 25 December · more time and fewer third visits

The two new panels each supplied 16 complete patches per rule. The means below weight starts equally. ± gives sample SD across paired starts. Probabilities in the difference column are percentage points, small minus large. Times measure how long sampled cells took to go from depth ≥1 to depth ≥25 in the evolving field. A cell can cross both on the same step.

| RLLLRRLRRRLR, exposure panel | Small | Large | Difference ± SD |
|---|---:|---:|---:|
| Available ant steps, millions | 3.281 | 8.510 | −5.229 ± 0.933 |
| Sum of inverse areas | 56.98 | 60.46 | −3.48 ± 8.54 |
| At least one write | 84.29% | 75.48% | 8.81 ± 5.72 |
| At least two | 67.42% | 49.91% | 17.51 ± 11.38 |
| At least three | 65.80% | 48.46% | 17.34 ± 11.29 |
| Three by common step deadline | 65.66% | 18.25% | 47.42 ± 6.85 |
| Three by common inverse-area deadline | 59.65% | 40.97% | 18.68 ± 7.65 |
| Three by step 262144 or exit | 5.33% | 1.63% | 3.70 ± 0.83 |

A passed. Every focal patch gave more time in the large window, a ratio of means of 2.59. The 47.42-point common-time difference was positive on all starts. Extra time restored 30.21 points in the larger window versus just 0.14 in the smaller one. This is an exact partition under independent pairing, not an intervention on boundary speed. Scaling by inverse area left 39.4% of the ordinary common-time difference, below the half threshold. The remaining 18.68 points were positive on all 16 starts. Thus uniform dilution is at best a partial account. The fixed deadline samples only the early tail. It leaves little time for either group.

B failed. The first drop was only 50.8% of the third. Large minus small, the increases in exactly zero, one and two writes were 8.81 ± 5.72, 8.69 ± 5.66 and −0.16 ± 0.37 points respectively. Comparator RLRLLLLLLRLR full third drop −0.001 ± 0.004 points passed its bound. Its equal-step gap of 1.91 ± 0.30 points fell to 0.024 ± 0.050 on the scaled clock. See [first-contact miss](../../../notes/pruning-index/entries/NR-20261225-first-contact.md).

### What the missed first-contact prediction hid

The independent boundary panel counts all writes before entry at depth 25. Here differences are **large minus small**. Exactly two total writes rose from 24.97% to 47.71%, a change of 22.74 ± 11.70 points, positive on all 16 focal starts. Fewer than three interior writes rose from 29.23% to 53.10%, a change of 23.87 ± 12.51 points. Since b+i=2 implies i<3, the first increase supplies 95.3% of the second by ratio of means. This is a subset identity on one panel. The earlier 95.7% result used different seeds, a different numerator and a different denominator.

| Conditional on interior count | Window | One boundary write | Two | Other |
|---|---|---:|---:|---:|
| Zero | Small | 6.65% | 93.35% | 0% |
| Zero | Large | 5.75% | 94.25% | <0.001% |
| One | Small | 86.17% | 13.83% | 0% |
| One | Large | 90.41% | 9.59% | <0.001% |

The 90% requirement failed for one interior write in the smaller window (86.17 ± 4.31%). The comparator had zero total-two mass and no supported low group in this panel. Its unconditional bound passed. Among focal cells with ≥3 interior departures, R mass was 57.98 ± 0.31% and 58.12 ± 0.27%, close to the 58.33% letter fraction. Mean distance from uniform was .02332 ± .00520 and .02851 ± .00636, missing .025 in the larger window. Comparator distances .04987 ± .00392 and .04975 ± .00181. Per-start empirical distances include finite-sample variation. These are tolerance checks. See [finite misses](../../../notes/pruning-index/entries/NR-20261225-boundary-counts.md), all twelve bins in [boundary.csv](results/boundary.csv) and the notebook.

Both fresh stages reproduced all 128 raw files and two result tables byte for byte with two workers, saving into separate scratch directories. With PROPTEST_RNG_SEED=20261019 and RAYON_NUM_THREADS=2, cargo test --release --locked -j 2 passed 237 tests, and both example tests passed separately. Run uv run --frozen --offline experiments/active/2026-12-fixed-exit/scripts/notebook.py to regenerate the paired figure and checks. The documented patch sequences overlap between rules. A larger window is later on the same trajectory. Conditioning on final strip membership may select trajectories that linger there. The next question is how far the exactly-two cells travel in depth before the third write, including those still waiting at the last available observation.

## Clarification · 25 December 2026 · review of #54

Appended after the automated review of [#54](https://github.com/timClicks/turmite-autoresearch/pull/54). No registered prediction, threshold or verdict above is changed. The numbers below are recomputed from the committed [joint.csv](results/joint.csv) by [scripts/review_54.py](scripts/review_54.py) into [results/review_54.csv](results/review_54.csv) (`uv run --frozen --offline experiments/active/2026-12-fixed-exit/scripts/review_54.py --check`). ± is the sample SD across the 16 paired starts unless stated otherwise.

**Natural-exit forecast.** On the focal joint panel the two shallow right-turn fractions lowered the paired mean absolute error of the decline from .05102 to .03173. The paired reduction was .01929 ± .03778, an improvement on 11/16 starts (t ≈ 2.0, n = 16). The Brier gain was .001873 ± .001628, positive on 14/16, and missed the registered .002 threshold. The earlier sentence that the advantage "is in tracking differences between starts" should be read as a weak, suggestive improvement, not as a demonstrated ability to tell which starts lose more. From `n0`, `n1`, `natural0` and `natural1`, the binomial SE of one start's observed decline is .0234–.0281 (launches per window 301–441 small and 996–1302 large). Subtracting mean independent-launch binomial variance (noise RMS .0257; perfect-forecast expected absolute error about .0205) leaves an excess RMS error of .0299 with the counts versus .0595 for area alone: after allowing for sampling noise, about 3 points of RMS error remain with the counts, versus about 6 with area alone (about 57% of the counts model's mean squared error is non-noise, down from 84% for area alone). The weakness of the evidence is the paired t ≈ 2.0 on n = 16 from one post-hoc focal rule, and within-start launch correlation would raise the real floor. The later 25 December panels did not rescore this forecast. They add their own misses: the 90% boundary-write requirement for one interior write failed in the smaller window (86.17 ± 4.31%), and the .025 tolerance on distance from uniform failed in the larger window (.02851 ± .00636).

**The 86.2% share.** "Ratio of means 86.2%" is (S−P)/(T−P) = .05996/.06954 on the focal rule. The paired difference T−S is .00958 ± .02444, positive on 10/16 starts. A start-level percentile bootstrap of the ratio (100,000 resamples of the 16 starts, seed 20261225) gives a 95% interval of .700 to 1.031; the delta-method interval (using the sample covariance of S−P and T−P, r = .890, and t_{0.975,15} = 2.131) is .687 to 1.038. The share is compatible with roughly 70% to all of the full-turn effect, so 86% is a point estimate with a wide interval, not a precise localisation.

**Comparator.** On the joint panel RLRLLLLLLRLR's natural decline is .02384 ± .01068. The registered bound |T−P| ≤ .03, and the earlier |C−P| and |D−pooled| bounds of similar size, could therefore hardly fail on this rule. Its passes say little about whether the focal effect is specific to RLLLRRLRRRLR. A later registration should pick a comparator with a comparable natural decline but a different hypothesised mechanism, or a fresh focal rule chosen before measuring. No such confirmation has been run. The focal rule and this comparator were both chosen after earlier results.

**Provenance of timing.** In the 32 commits from 9200126 to fe985d6 that make up #54, every author date equals its committer date. Some gaps between a freeze commit and the commit recording the analysed cohort are one to two minutes: d76652f at 20:15:43 to c3035e9 at 20:17:20 NZDT, and 5e96bbb at 20:49:42 to 67f5766 at 20:51:29 NZDT. No stage start or end wall-clock time was committed, and no `.done` marker or run-times file is tracked, so the record cannot show how long those runs took. Commit order does place each registration before the commit that adds its results. The branch [research/fixed-exit](https://github.com/timClicks/turmite-autoresearch/tree/research/fixed-exit) still points at fe985d6, the head merged as #54, so it preserves no separate earlier history. Whether the history was replayed, squashed or rebased before pushing is not recorded. Commit timestamps should not be read as evidence of run duration.

**Diamond-clock oracle scope.** The path oracle in `examples/2026-12-fixed-exit.rs` (`check`) runs at width 1, where the diamond is hit on the first step, and its expected event hard-codes `diamond: 1`. At the production width of 16 the diamond clock is exercised only by the single collinear `recross` fixture, which expects a diamond time of 2. No oracle at width ≥ 3 recomputes the first Manhattan-distance hit from the recorded path. The tests in the two examples are also not run by the default `cargo test --release` suite or by CI unless the example targets are named. The flat diamond ratios are therefore supported by the recorded runs and that one fixture, not by a width-16 path oracle. This note adds no test.

**Earlier wording.** The core-study growth forecast passed on three of five supported rules; the registered criterion needed five, so it failed, as stated above. The primary-results paragraph was rewritten in place in f694353 when the support accounting at 72 was corrected. The NOTEBOOK records that correction; the paragraph itself carries no dated marker, and this note does not restore the earlier text.

## Can the ant get next door? · 28 December 2026, 06:11 NZDT · preregistration

At 635c1182387e1b2f95c8b9ebbdae8721e030f8c1 reviewed the 31 pruning titles and predicates and searched `rg -il 'RLLLRRLRRRLR|RLRLLLLLLRLR|2026122801|third visit|third write|eligible neighbou?r|opportunit' notes/pruning-index/entries`. Hits NR-20261224-{contour-traffic,depth-shuffle,fixed-exit-disk,later-phase,profile-forecast,shallow-score} concern other seeds and passage or replay objectives. NR-20261225-{boundary-counts,first-contact,phase-one} use retrospective membership and different seeds, with no opportunity counts. No 2026122801 match in experiment Markdown or CSV. Run both literal words, no exclusions or reopening. F2 checked with `uv run --frozen experiments/_lib/lawmod.py RLLLRRLRRRLR RLRLLLLLLRLR --family F2`.

Both rules, PatchedAnt radius 2, seeds 202612280101..202612280116 per rule, north, 4096 square, no noise, four CPU workers. Enrol every cell once just after its second departure if pre-step area is in [49152,98304) or [110592,221184). Stop 2^23 moves after first reaching area 221184, edge guard or 2^29 total moves, whichever comes first. No replacement. For the fixed clocks require completion and ≥1000 enrolled per window, ≥12 paired starts per word, else inconclusive. Equal cells within start and band, equal starts, sample SD across starts for differences. Same seed labels between words. Later area changes both age and size.

Each move flips both checkerboard parity and heading axis. Therefore every arrival at a given site has the same axis. Every departure from either of its two possible predecessors offers a turn into it. Score success at **arrival** three. Count every other such choice after departure two until then as a miss, including repeated approaches. A clock of H includes the next H moves. Partition the whole cohort into returned, still waiting with zero chances, one miss, two or three misses, or ≥4 misses. Also tabulate misses before success and total misses. No independent coin assumption.

Primary H=2^23. On RLLLRRLRRRLR predict a positive increase in the waiting fraction (large minus small), with ≥50% of that increase from cells with at least two misses (difference of unconditional shares divided by difference of means). Predict a larger waiting fraction on the focal word than on RLRLLLLLLRLR in the large window. A nonpositive focal increase fails the first prediction. Report first-chance success among those with a chance. Sensitivity at 2^20. Separately follow the cohort to first depth ≥25 (closed Manhattan ball visited), report already deep at enrolment, unresolved and resolved outcomes, with arrival on the crossing move counted. Keep all censoring explicit. This prospective sample changes the estimand from the earlier strip study.

Before scoring require synthetic timing and partition checks and property tests against direct reference traces including predecessor geometry and depth. No fit, exponent, claim about permanent avoidance or intervention.

### 28 December 2026 · 06:15 NZDT · single-miss follow-up

At e70ec40304c889a8993685da121993135492eacb repeated the initial pruning query adding `|adjacent visits`, same nine matches NR-20261224-{contour-traffic,depth-shuffle,fixed-exit-disk,later-phase,profile-forecast,shallow-score} and NR-20261225-{boundary-counts,first-contact,phase-one}. Same predicates, no joint timing test. Include all prior starts for deliberate replay and a new observable, no exclusions or reopening. The failed repeated-miss prediction at dfc494d is already decided.

Follow-up after seeing marginal counts. On each rule and band count cells still waiting with exactly one miss at **both** 2^20 and 2^23. By monotonicity these have no eligible approaches in between. Check the two other neighbours too. Count departures from any adjacent square in moves 2^20+1 through 2^23 after enrolment. Predict on focal large ≥80% of the long one-miss group are in both, and ≥75% of that intersection have zero adjacent departures during the gap. Require ≥100 intersection cells per start and ≥12 of 16 qualifying starts for those predictions. Also report median first miss delay in the intersection, and fraction of short one-miss cells returned by long. Equal starts, between-start SD. Comparator counts descriptive if sparse. Use two workers, compare the old columns byte for byte and check adjacency against direct traces first. Same trajectories, no independent replication.

### 28 December · One missed turn and a long absence

All 16 starts per rule finished with complete fixed clocks. In [opportunities.csv](results/opportunities.csv) band 0 is small and 1 large. The focal cohorts have 776,132 and 1,751,534 cells, the comparator 780,567 and 1,760,107. Minimum 48,216 per start and band across both rules. Each cell enters once. Each start supplies one fraction per band. Differences below are percentage points ± paired sample SD across starts.

| Still waiting after 8,388,608 moves on RLLLRRLRRRLR | Small | Large | Large minus small |
|---|---:|---:|---:|
| No opportunity | 1.14% | 2.97% | 1.83 ± 0.51 |
| Exactly one miss | 16.79% | 58.30% | 41.51 ± 6.04 |
| At least two misses | 0.93% | 1.38% | 0.45 ± 0.23 |
| All waiting | 18.86% | 62.66% | 43.80 ± 6.26 |

All 16 focal increases were positive. Repeated misses supplied only 1.03% of the mean increase, missing the 50% prediction ([finite miss](../../../notes/pruning-index/entries/NR-20261228-repeated-misses.md)). Exactly one supplied 94.78%. Comparator RLRLLLLLLRLR waiting rose from 0.004% to 0.280% (0.276 ± 0.057 points), below focal in the large band as predicted. Of those with an opportunity the first one succeeded on 6.20% → 4.72% of focal cells and 78.56% → 78.53% of comparator cells. The first-turn contrast is already large in the smaller band. The mean total missed turns per enrolled focal cell actually fell from 1.864 to 1.333 (−0.531 ± 0.081), including misses on the way to a successful return.

**Deadline matters.** At 2^20 the focal waiting increase was 9.58 ± 2.90 points, split into 5.20 ± 1.49 with no chance, 5.12 ± 3.69 with one miss and −0.74 ± 0.45 with repeated misses. At depth 25, among cells crossing after enrolment and by stop, focal waiting rose from 37.89% to 53.84% (15.94 ± 9.77 points). Already deep at enrolment 5,825 and 16,224, still short of depth 25 at stop 0 and 278,418 (15.90 ± 6.13% of large by start). Comparator already deep 0 in both, pending 0 and 463,131, no waiting among crossers. The depth estimand conditions on a later event. It excludes pending cells even if they have returned. The clocks measure third arrivals, whereas the earlier retrospective sample counted departures.

**[Joint follow-up](results/adjacent.csv).** Two workers reproduced the original CSV exactly. In the large focal band, 93.43 ± 2.13% of those waiting with one miss at 2^23 were already in that state at 2^20. Among these 953,161 cells, 91.73 ± 2.50% saw no departure from any of their four neighbours in the intervening 7,340,032 moves. Both thresholds passed. Equal-start means differ from pooled ratios. The small band had 128,906 such cells with 98.72 ± 1.12% overlap relative to long one-miss cells and 95.88 ± 1.94% quiet. Comparator intersections contained only 4 and 285 cells, no supported starts. Among all short one-miss cells 76.80 ± 6.18% versus 30.59 ± 4.36% returned by the long deadline on the focal word.

The median first miss delay among those waiting with one miss at both deadlines was three moves in all 16 large focal starts (small mean of medians 133, SD 520, one start at 2083 and the rest at three). Three is the earliest possible. After leaving east the next two steps must go sideways then west to reach an eligible neighbour. The next turn either closes a unit square or continues away. The latter gives RRL or LLR in the three turns **after** departure. This geometry follows from quarter turns. The timing was observed in a group selected for a long absence. Whether an early miss forecasts an absence in a prospective cohort remains open. No causal, permanent avoidance or exponent conclusion.

### Reproduce the opportunity counts

Registration 0fc4fb0, [first run](https://github.com/timClicks/turmite-autoresearch/blob/e70ec40304c889a8993685da121993135492eacb/experiments/active/2026-12-fixed-exit/results/opportunities.csv) from dfc494d, follow-up aac347e, [joint counts](https://github.com/timClicks/turmite-autoresearch/blob/fcd3d90000c63f8e5f0c303e2e9322280623b833/experiments/active/2026-12-fixed-exit/results/adjacent.csv) from 8b0e1f9. Windows Rust 1.99.1, uv 0.9.0. [Final sampler](../../../examples/2026-12-fixed-exit-opportunities.rs), [scorer](scripts/opportunities.py). In a fresh checkout at the final revision run the following. The sampler compares existing CSVs, creating missing ones. Use a fresh build directory and empty scratch/adjacent for independent runs. Per-start .done files contain complete rows for resumption. To reproduce the first pass alone use dfc494d, scratch/opportunities, a separate fresh build directory, four workers and omit the notebook step.

~~~powershell
$p='experiments/active/2026-12-fixed-exit'
$env:PROPTEST_RNG_SEED='20261228'
$env:RAYON_NUM_THREADS='2'
$env:RUST_TEST_THREADS='2'
$env:PYTHONUTF8='1'
uv sync --frozen
uv run --frozen experiments/_lib/lawmod.py RLLLRRLRRRLR RLRLLLLLLRLR --family F2
cargo test --release --locked -j 2
$env:CARGO_TARGET_DIR='target/third-adjacent'
cargo test --release --locked -j 2 --example 2026-12-fixed-exit-opportunities
cargo build --release --locked -j 2 --example 2026-12-fixed-exit-opportunities
$exe="$env:CARGO_TARGET_DIR/release/examples/2026-12-fixed-exit-opportunities.exe"
Get-FileHash $exe
& $exe $p
uv run --frozen --offline "$p/scripts/opportunities.py"
uv run --frozen --offline "$p/scripts/notebook.py"
~~~

Binary SHA256 E563A36315D100EECF8D58D321B611F03B2E159F303CF831E223A7AE63BAD5FD first, AF543E3B3B76AFB7CA12AE283E393E9661FD1472BFA8F6FF847A74EFEEBADFD3 replay. Both versions passed deadline fixtures and 32 direct reference path comparisons, including miss times and depth balls. The second added direct four-neighbour checks. The first score display required UTF-8 on Windows. No estimator fit or change to the walker.

CSV key rule, seed, band, clock (short, long, depth). w and h denote waiting and hit by the deadline. Suffixes 0, 1, 23, 4 denote zero, one, two to three, and at least four misses respectively. miss_wait and miss_hit are exact aggregate misses. already and pending are disjoint exclusions from n. In adjacent.csv both is the intersection of the two w1 groups, quiet its subset with zero neighbouring departures, departures their sum over both, twice_median twice the median first miss lag within both (empty if absent), returned counts short w1 cells with a hit by long.

### 28 December 2026 · 06:29 NZDT · Can the earliest miss forecast the wait?

At a628b313eea696e5ecb08ff607bf95347fb4bcb2 listed all 32 pruning records, reviewed predicates and searched `rg -il 'RLLLRRLRRRLR|RLRLLLLLLRLR|202612280[23]|RRL or LLR|early miss|third visit|three.sided|opportunit|forecast' notes/pruning-index/entries`. NR-20261218-interior-area-spread tests area adjustment on other words. NR-20261224-{contour-traffic,depth-shuffle,fixed-exit-disk,later-phase,profile-forecast,shallow-score} concern passage clocks or edited exit forecasts. NR-20261225-{boundary-counts,first-contact,phase-one} select later strip members. NR-20261228-repeated-misses rejects an attribution threshold on the training panel only. No 202612280[23] match in experiment Markdown/CSV. Keep all prior cases for training and replay checks, no exclusions or reopening, no retest of the failed threshold. Same two literal rules and earlier F2 parity check.

Keep the opportunities protocol above (north, radius-two PatchedAnt, no noise, side 4096, second departures at pre-step areas [49152,98304) and [110592,221184), stop 2^23 after 221184, edge or 2^29 cap). Train on 202612280101..116, test once on 202612280201..216 per rule. Four CPU workers. Reproduce the prior short and long enrolments, waits and early one-miss group against opportunities.csv before opening test data. Check turn classification and arrival clocks directly on sparse trajectories and the score on known mixtures. No exponent fit. Only compare complete starts, require all training starts and ≥12 test starts with ≥1000 waiting at lag three per band. For a contrast require ≥100 cells on each side per start in that band and ≥12 eligible starts. Equal starts, between-start sample SD, paired contrasts within start.

Read the next three turns after departure two. LLL and RRR return at lag three, report separately. Among all cells still waiting at three, H = LLR or RRL (miss), D = LRR or RLL (also two lattice steps away, no chance), F = LRL or RLR (distance four). No conditioning on later survival. Forecast no third arrival through 2^23 moves **from departure**, including all prompt returns. Report also 2^20 and 64, and separate turn triples. Primary on RLLLRRLRRRLR large. P1 predict H minus pooled D+F ≥0.10. P2 predict H minus D ≥0.05. The miss could be the last local turn before a long excursion. Conversely it might simply be common on all paths. Small band and RLRLLLLLLRLR are descriptive controls.

P3 predict ≥0.001 mean held-out Brier improvement from adding the H indicator to a baseline stratified by rule, band, area quartile within band (equal width), depth zero versus positive (missing cardinal neighbour at second departure), and age at departure two since first arrival (≤4, 5..64, ≥65 moves). Estimate pooled training waiting fractions within each stratum, with 100 pseudo-cells at the rule-band rate for baseline, then 100 at baseline for split forecasts. Compare also complete triple and constant rule-band forecasts. Test starts contribute only scores. These forecasts concern the same familiar rules on fresh starts. None identifies the causal effect of changing a turn.

### 28 December 2026 · 06:34 NZDT · Does LR predict return?

At 1b10bb20a0a1ad40f603835aeafb0c881ef57945 same 32 predicates, `rg -il 'RLLLRRLRRRLR|RLRLLLLLLRLR|2026122803|third visit|opportunit|LR suffix|three.turn|turn forecast' notes/pruning-index/entries`. NR-20261224-{contour-traffic,depth-shuffle,fixed-exit-disk,later-phase,profile-forecast,shallow-score} cover other passages and replay forecasts. NR-20261225-{boundary-counts,first-contact,phase-one} concern retrospective cohorts. NR-20261228-repeated-misses covers other seeds and an attribution threshold. No test of this suffix. Keep both rules with 202612280301..316 (no prior experiment Markdown or CSV matches at a628b31), no reopening or exclusion. Retain 101..116 for training. No refit on the discovery panel 201..216.

Use the exact same settings, strata, support, deadline, scoring and gates as the forecast above. On fresh large RLLLRRLRRRLR starts predict S1 **zero** cells still waiting at 2^23 after LLR or RLR, with at least 100 cells of each per start, all 16 starts required for a pass. Report exceptions and largest observed third-arrival lag by triple for completed waits. Pooled LR is the union of those two triples. S2 predict a split by LR suffix alone on top of baseline, same smoothing as P3, recovers ≥50% of positive mean full-triple Brier gain (ratio of mean gains). Decompose the actual full and H gains into unconditional contributions from LR and other cells, no attribution by editing. Also report RRL versus LLR, short lags and comparator. Control for forecasts that just call everything a long wait by keeping all still waiting at three. The suffix was chosen after the first test, so only the fresh starts test S1 and S2. No universal implication follows even with zero exceptions.

### 28 December 2026 · 06:37 NZDT · Two exceptional waits

At c4ef29e9dcc6c26464ee75b6e93dce0e60fe9fb8 same 32 predicates, `rg -il 'RLLLRRLRRRLR|202612280307|202612280314|third arrival|LR suffix|opportunit' notes/pruning-index/entries` found NR-20261224-{contour-traffic,depth-shuffle,fixed-exit-disk,later-phase,profile-forecast,shallow-score} and NR-20261225-{boundary-counts,first-contact,phase-one}, all on other starts. NR-20261228-repeated-misses concerns attribution on the training panel. No exclusion or reopening. Replay both exceptional RLLLRRLRRRLR starts (202612280307, 314), selected on outcome. Use reference::Ant with identical initial patches and no finite edge. Require exact agreement for all large-band LLR and RLR totals and the unique overdue cell per start. Record coordinates, first arrival, second departure, turn sequence, eligible neighbour departures (misses) through 2^23 and third arrival. Predict both will return within 2^25 moves of departure two. If either is still absent retain as censored. One serial CPU job. Only a witness check and selected extension.

### 28 December · The two ways to miss have different endings

All 32 training starts and both 32-start tests finished. The primary contrasts use 16 starts each for RLLLRRLRRRLR in the large area band. Means weight starts equally. ± is between-start sample SD. The unit for a wait is one cell still waiting at lag three. The long deadline includes the move at lag 8,388,608 after departure two. [First test](results/turn_test.csv), [weights](results/turn_weights.csv), [executed notebook](notebook.ipynb).

| Large band · first test | Cells | Waiting at 64 | Waiting at 2^20 | Waiting at 2^23 |
|---|---:|---:|---:|---:|
| Earliest miss H | 804,791 | 99.08% | 94.39% | 65.62% |
| No chance D+F | 895,316 | 99.22% | 93.75% | 64.98% |
| Distance two D | 860,809 | 99.35% | 94.81% | 65.84% |
| Distance four F | 34,507 | 95.94% | 66.55% | 42.41% |

LLL and RRR returned at lag three (55 and 51,600). H minus D+F was 0.64 ± 0.69 percentage points, H minus D −0.22 ± 0.53. Both [predicted margins failed](../../../notes/pruning-index/entries/NR-20261228-early-miss.md). In the small band the differences were 0.14 ± 0.67 and −0.13 ± 0.56. On RLRLLLLLLRLR large they were −0.47 ± 0.10 and −0.58 ± 0.13.

P3 passed. Mean large focal Brier losses (lower is better) were .226693 constant, .215361 baseline, .211217 adding the miss, .207275 using the triple. Improvement from the miss .004144 ± .001181, positive in all 16. Full improvement .008086 ± .002042. Small focal miss gain .000441 ± .000248. Large comparator gain .000025 ± .000009. A flag can improve a conditional forecast while having a tiny marginal contrast. LLR and RRL are both misses. The former had zero overdue cells among 11,737, the latter 528,036 among 793,054. RLR also had zero among 4,388. The shared LR ending was selected on this test.

**Fresh suffix check.** [Test starts](results/suffix_test.csv) · [new weights](results/suffix_weights.csv). All six open triples had at least 100 cells per start in the large focal band. Entries count completed third arrivals through the deadline for the maximum lag. No imputation for waits beyond it.

| Triple | Overdue / enrolled | Mean waiting % ± SD | Latest completed lag |
|---|---:|---:|---:|
| LLR | 1 / 11,760 | 0.0068 ± 0.0271 | 7,468,359 |
| RLR | 1 / 4,556 | 0.0287 ± 0.1147 | 7,171,719 |
| LRL | 14,064 / 29,643 | 47.53 ± 6.26 | 8,387,175 |
| RLL | 24,276 / 41,995 | 58.08 ± 6.94 | 8,388,479 |
| LRR | 518,055 / 819,076 | 63.23 ± 6.69 | 8,388,511 |
| RRL | 507,744 / 796,438 | 63.71 ± 6.67 | 8,388,451 |

S1 failed. At 2^20 the LLR and RLR waiting means were still 8.15% and 13.72%. In small focal data there were zero overdue among 5,982 and 2,111 respectively (one start has only 95 RLR). In large comparator data 32 of 161,183 and 238 of 22,782 were overdue. The signature does not establish a general constraint.

S2 also [missed](../../../notes/pruning-index/entries/NR-20261228-lr-deadline.md). Suffix gain .003715 ± .000909 recovered **49.82%** of full gain .007458 ± .001815. The 50% cut is a decision threshold. The difference is tiny relative to variation between starts. By contrast, keeping the full predictor and counting its gains on LR alone gives .003846 ± .000815, with .003611 ± .001527 on the rest. The miss flag gained .003762 ± .001024, of which .002141 ± .000563 was on LR and .001621 ± .000815 elsewhere. The full and reduced predictions differ on both groups.

**[Independent checks](results/turn_witness.csv).** On seed 202612280307 the RLR cell (−161,170) saw one neighbouring departure, ineligible, before the deadline. It returned after 8,401,919 moves. On 202612280314 the LLR cell (−244,67) had four neighbouring departures, including misses at 3 and 3,191,459. It returned after 8,475,123. Both met the selected extension prediction and both were within the original simulation length. Only the per-cell deadline had cut them off. This says nothing about unbounded waits elsewhere. The difference between LLR and RRL could reflect different local phases or stages of growth. We have no intervention identifying the cause.

### Reproduce the turn forecasts

Rust 1.99.1 Windows, uv 0.9.0, locked dependencies. Registrations bc065d8, 0bc699c and 8f8e9e4. Training d9ca91b and frozen weights 73ddbb3, first test 1b10bb2, suffix weights 81382b1 and test c4ef29e, sparse check 7e180d5 and results 3af780c. [Sampler](../../../examples/2026-12-fixed-exit-opportunities.rs), [forecast](scripts/turns.py), [suffix](scripts/suffix.py), [witness](../../../examples/2026-12-fixed-exit-witness.rs). From root with a fresh target and empty scratch/turns (individual .done files resume each sample). The final sampler includes max_hit in all raw files. The original training and first test did not require that column. Existing result tables are compared, never replaced.

~~~powershell
$p='experiments/active/2026-12-fixed-exit'
$env:PROPTEST_RNG_SEED=20261228
$env:RAYON_NUM_THREADS=4
$env:RUST_TEST_THREADS=2
$env:PYTHONUTF8=1
cargo test --release --locked -j 2
$env:CARGO_TARGET_DIR='target/turn-reproduction'
cargo test --release --locked -j 2 --example 2026-12-fixed-exit-opportunities
cargo build --release --locked -j 2 --example 2026-12-fixed-exit-opportunities --example 2026-12-fixed-exit-witness
$exe="$env:CARGO_TARGET_DIR/release/examples/2026-12-fixed-exit-opportunities.exe"
Get-FileHash $exe
& $exe $p train
uv run --frozen --offline --group blog "$p/scripts/turns.py" train
& $exe $p test
uv run --frozen --offline --group blog "$p/scripts/turns.py" test
uv run --frozen --offline --group blog "$p/scripts/suffix.py" train
& $exe $p suffix
uv run --frozen --offline --group blog "$p/scripts/suffix.py" suffix
& "$env:CARGO_TARGET_DIR/release/examples/2026-12-fixed-exit-witness.exe" $p
uv run --frozen --offline --group blog "$p/scripts/notebook.py"
~~~

Binary SHA256 first 2D27137079FC72800424817E92BB3938E8734F29BF641D38630106EB1A1B726B, suffix 701678AF1D1E1B1997A3AF8162E1E64A96CD79B65D1AA5F17F730DAE99A19109, witness 9335574974E6DC7EF7B01FB380203BFA285D19E6D061CFC4DAFEA21AF83E525A. Both sampler builds passed the two release tests (including 32 direct sparse traces). Both suites passed 237 tests with two workers. Training reproduced both previous deadline counts, including the one-miss group, for every start-band pair. Synthetic baseline .25 and split .0625, null .25 for both.

Band 0 small, 1 large. Stratum = 6 × zero-based area quarter + 3 × interior indicator + zero-based age bin. Test columns n, w64, short, long are total and still waiting at each deadline. max is zero if no completed arrival. rate, baseline, miss, full, suffix in test files are Brier losses, in weight files predictions (p for suffix). Gain components ending _lr and _other use the whole open cohort denominator. Witness times are absolute except miss and return lags from second departure.

### 28 December 2026 · 08:08 NZDT · Before the left turn

At 2551909893eb0edc783298221099f1ff1b5857ad inspected all 34 pruning titles and predicates and searched `rg -il 'RLLLRRLRRRLR|RLRLLLLLLRLR|2026122804|neighbou?ring colou?r|LR suffix|third arrival|local colou?r|forecast' notes/pruning-index/entries`. NR-20261022-additive-laws-order-blind covers lengths 2..8, NR-20261218-interior-area-spread another panel. NR-20261224-{contour-traffic,depth-shuffle,fixed-exit-disk,later-phase,profile-forecast,shallow-score} concern passages and exit forecasts, NR-20261225-{boundary-counts,first-contact,phase-one} retrospective strips. NR-20261228-{early-miss,lr-deadline,repeated-misses} address other turn contrasts and deadlines. Reuse previous starts only as training and a replay check. No 2026122804 hits in experiment Markdown or CSV. No exclusions or reopening. Same words and F2 parity check as above.

**Forecast population.** Both literal words and previous protocol (north, radius-two PatchedAnt, side 4096, area bands [49152,98304) and [110592,221184) at second departure, guard or 2^29 cap, stop 2^23 after area 221184). Four CPU workers. Train on RLLLRRLRRRLR 202612280201..216 and 301..316, comparator RLRLLLLLLRLR 201..216. Test both on 401..416, no replacements. Take every focal LR case, every 32nd comparator case starting with the first in each band per start in enrolment order for modelling, retain full population counts. Both known LR totals and prior wait counts must match before fresh tests.

Observe **after one move following departure two, before reading the L**. Include a cell exactly when the current colour orders L and the untouched next site to the ant's left orders R. The first turn is known, so this gives LLR or RLR using only current information. Keep prompt returns. Freeze 5×5 around the ant aligned with incoming heading, no reflection. The two sites that determine LR are the centre and its left neighbour. The other 23 are the surrounding field. Unvisited zero and visited zero have the same colour, distinct visit flags.

Outcome 1 if still awaiting a third arrival after 2^20 moves from departure two. Primary on focal large. Earlier data gave variation here but almost no overdue LR cells at 2^23. Secondary at 2^16. Count overdue at 2^23 too, without fitting that rare tail. Fit separately by word, band and deadline. Require all training starts and at least 100 examples per outcome in training. Per band require ≥12 complete test starts each with ≥100 sampled cells. Compare mean squared probability error (Brier loss) within start, equal starts, between-start sample SD, report both triples. No growth fit. No test-set tuning.

**Frozen models.** Scikit-learn HistGradientBoostingClassifier, 80 iterations, learning rate .06, 7 leaves, min leaf 50, L2=2, no early stopping, random_state=20261228, one numerical thread. Numeric inputs except categorical colours. A uses first turn, exact departure area, time and cell age at departure, interior flag. V adds 25 visit flags. B adds both driver colours to V. T adds the other 23 next instructions to B. C adds the 23 categorical colour indices to B instead. Q adds just their 12 colour counts to B. P1 expect C beats B by ≥.002 mean and on ≥75% of supported starts. P2 expect C beats Q by ≥.001 mean, a test of layout versus composition. Report T to ask whether the immediate turns suffice. Compare also B versus V. Descriptive diagnostics include paired SD, top and bottom predicted risk quintiles within start, and an always-return benchmark. Test score code on known predictions, the colour frame against sparse snapshots and forecasts for determinism. Predictions are associative on familiar rules.

#### 28 December · 08:13 NZDT · Scope of the signal

Additional descriptive comparisons before the test run, after seeing training counts and no test fields. Keep the primary models and gates fixed. For the large focal band alone, compare B plus the colour one forward and one left of the ant (the next landing after LR), B plus the seven surrounding colours in the centred 3×3 excluding the two drivers, and B plus just the outer 16. Identical fit and scoring. If C improves, does one next read explain the difference? No tuning or extra pass criteria. Same panel, objective and index matches as before, no new exclusions.

#### 28 December · 08:16 NZDT · Could the ant return inside the picture?

At 657ce211e28c5bbf8567c53fb8b5bed4ff5145d4 checked the same 34 predicates and searched `rg -il 'RLLLRRLRRRLR|2026122804|local replay|forced return|third arrival|neighbou?ring colou?r' notes/pruning-index/entries`. NR-20261022-additive-laws-order-blind is for shorter words. NR-20261224-{contour-traffic,depth-shuffle,fixed-exit-disk,later-phase,profile-forecast,shallow-score} use other passage designs. NR-20261225-{boundary-counts,first-contact,phase-one} and NR-20261228-{early-miss,lr-deadline,repeated-misses} concern previous cohorts and scores. Reanalyse all 16 focal large starts 401..416, original training and frozen B and C only, no exclusion or reopening.

Post hoc diagnostic after seeing gains. Replay each snapshot using only its 25 colours until third arrival, first exit or lag 64 from second departure, whichever comes first. Assert exact return time if reached, and no earlier return through the visible path otherwise. Compare each full-panel loss with the saved score. Predict >50% of the **unconditional** mean B minus C gain at 2^20 comes from cells that left the patch before returning by the local cutoff. Also split by whether the actual return occurred within 64 anywhere. Report contributions for both clocks, sample SD and fractions. No retraining on these cases. Conditional exclusions describe where the forecast worked, not a new prospective forecast.

### 28 December · Spatial information survives the two LR colours

All 32 fresh starts completed. Primary RLLLRRLRRRLR, large band, 15,331 LR events across 16 starts. Of these 1,477 still awaited a third arrival at 1,048,576 moves. None did at 8,388,608, unlike the two previous exceptions. These data cannot resolve differences within that rare tail. The primary target varies at the earlier deadline. Each start contributes equally to estimates below. ± is paired between-start sample SD. Positive gain means lower Brier loss than B.

| Inputs at the snapshot | Mean loss | Gain over B |
|---|---:|---:|
| Always predict return | .096071 | |
| A · first turn, area, time, age and interior flag | .084341 | |
| V · A plus visited flags | .084328 | |
| B · V plus both LR driver colours | .083776 | 0 |
| B plus colour on next landing after R | .083043 | .000734 ± .000325 |
| B plus seven inner colours | .082434 | .001342 ± .000552 |
| B plus sixteen outer colours | .082548 | .001228 ± .000747 |
| Q · B plus surrounding histogram | .083184 | .000592 |
| T · B plus 23 immediate turn instructions in position | .082052 | .001725 |
| C · B plus 23 colours in position | .081993 | .001783 ± .000782 |

[Paired scores](results/colour_scores.csv) · [Local subsets](results/colour_local.csv) · [Notebook](notebook.ipynb).

**P1 missed, P2 passed.** C improved B on all 16 starts, falling below the .002 target ([scope](../../../notes/pruning-index/entries/NR-20261228-colour-gain.md)). Against Q the gain was .001191 ± .000685, positive on all 16. The colour layout carries information that its histogram loses. Against T the difference was .000058 ± .000450, nine wins. In this forecast, the arrangement of the next turns recovered about 97% of the mean gain. These comparisons do not establish equivalence. Both the inner patch and outer ring improved B separately on all starts. Their gains overlap.

For each start, rank all eligible squares by predicted chance of waiting, using equal tails of floor(n/5), ties in enrolment order. Under C the observed waiting fractions were 1.25 ± 0.75% and 20.45 ± 1.98% in the bottom and top fifths. Under B they were already 2.53 ± 1.45% and 18.90 ± 3.24%. These are different selected groups. The incremental claim rests on paired prediction errors. Among 11,106 LLR cells, 891 were late, C improved B by .001647 ± .000957 (15 wins). Among 4,225 RLR cells, 586 were late, gain .002146 ± .001833 (14 wins). Both groups supported on every start.

At 65,536 moves 5,815 were late. C improved B by .018247 ± .002240 (16 wins). The smaller focal band gave .015519 ± .002942 then, but −.000026 ± .000491 by 2^20. For RLRLLLLLLRLR in the large band the corresponding gains were .001673 ± .002014 and −.000335 ± .001650. Small comparator at 2^16 gave −.002360 ± .004643, with only 55 sampled training positives at 2^20 so no fit there. Rule and window generalisation remain open. The comparator sampling rate also changes training support. The held-out starts share the rule and overlap in seed labels between words. Cells within a trajectory are correlated.

**Post hoc [local replay](results/colour_replay.csv).** From the observed field, 2,282 cases reached the original square before leaving the picture, 13,049 left first and none remained undecided by lag 64. From the 2^20 gain, .000760 ± .000133 came from the former and .001023 ± .000755 from the latter, 57.37% from exits as predicted. At 2^16 the exit share was 39.90%. Separately, 3,785 returned within 64 moves anywhere. The 11,546 waiting beyond 64 supplied 59.16% of the 2^20 gain. These partitions use the full start denominator. An exit may precede a swift return. The analysis keeps the original forecasts and attributes their realised gains. It cannot demonstrate a causal mechanism for the subsequent trip.

### Reproduce the colour forecasts

[Sampler](../../../examples/2026-12-fixed-exit-colours.rs), [models and checks](scripts/colours.py), [local subsets](scripts/local_colours.py), [replay](scripts/colour_replay.py). Registrations b55fd8d and b6f6e93, sampler 01d51a2, frozen models b6f6e93 and 36acf19, test 657ce21. Replay plan 11bcde2 after scoring, code 2adf9a0, evidence 7c270b6. Windows, Rust 1.99.1, uv 0.9.0, scikit-learn 1.9.1, NumPy 2.5.4, Polars 2.0.0. Fresh build SHA256 4504C16FCC949C94A0ACFED616BC76265589119C5A198C0FC2E941CFED8730C3. No dependency changes. From root use a fresh target and empty scratch/colours. Per-start .done tables resume the same spec. Existing results are compared on rerun. Release suite 237 passed with two workers, plus 32 sparse reference cases in the example. Controls checked known Brier values .25 and .0625, a planted outer-colour signal and a constant baseline. No growth estimator.

~~~powershell
$p='experiments/active/2026-12-fixed-exit'
$env:PROPTEST_RNG_SEED=20261228
$env:RUST_TEST_THREADS=2
$env:RAYON_NUM_THREADS=2
$env:PYTHONUTF8=1
$env:OMP_NUM_THREADS=1
$env:OPENBLAS_NUM_THREADS=1
$env:MKL_NUM_THREADS=1
$env:POLARS_MAX_THREADS=1
cargo test --release --locked -j 2
$env:RAYON_NUM_THREADS=4
$env:CARGO_TARGET_DIR='target/pre-lr-colours'
cargo test --release --locked -j 2 --example 2026-12-fixed-exit-colours
cargo build --release --locked -j 2 --example 2026-12-fixed-exit-colours
$exe="$env:CARGO_TARGET_DIR/release/examples/2026-12-fixed-exit-colours.exe"
Get-FileHash $exe
& $exe $p train
uv run --frozen --offline --group blog "$p/scripts/colours.py" train
uv run --frozen --offline --group blog "$p/scripts/local_colours.py" train
& $exe $p test
uv run --frozen --offline --group blog "$p/scripts/colours.py" test
uv run --frozen --offline --group blog "$p/scripts/local_colours.py" test
uv run --frozen --offline --group blog "$p/scripts/colour_replay.py"
uv run --frozen --offline --group blog "$p/scripts/notebook.py"
~~~

[Training](results/colour_train.csv) and [test](results/colour_test.csv) contain unsampled counts, first 0 for LLR and 1 for RLR, w columns for waiting (w64 at 64, others at powers of two). Band 0 small and 1 large. All earlier training memberships, times and waits at 64, 2^20 and 2^23 matched the old tables. [Manifest](results/colour_manifest.csv) and [local manifest](results/colour_local_manifest.csv) hash little-endian float64 predictions on training rows in seed and enrolment order. Empty digest means insufficient samples. Training hashes matched exactly during scoring. One row per supported model set, start and group in scores (groups of 5–99 retained for inspection only), losses and observed tail fractions. The patch is row-major with the ant facing up at index 12, left at 11 and next landing at 6. Low four bits are colour, bit four is visited. Age counts moves between first and second arrivals. The recorded departure clock ends on the step away. Local replay compares mean losses to 1e−12 and asserts every visible arrival and non-arrival.

### 29 December 2026 · 06:36 NZDT · Does the exit carry the colour signal?

At 5c7e9129488005e71b1f53590cfda8cc24f2a8c7 listed the 35 pruning records and checked titles and predicates. Searched `rg -il 'RLLLRRLRRRLR|RLRLLLLLLRLR|2026122901|exit position|exit heading|third arrival|LR suffix|local replay|forecast' notes/pruning-index/entries`. NR-20261218-interior-area-spread is another panel. NR-20261224-{contour-traffic,depth-shuffle,fixed-exit-disk,later-phase,profile-forecast,shallow-score} concern depth passages and exit forecasts. NR-20261225-{boundary-counts,first-contact,phase-one} select later strip members. NR-20261228-{early-miss,lr-deadline,repeated-misses,colour-gain} concern other cohorts or the earlier marginal forecasts. No comparison on first exits of the pre-L picture. No 2026122901 hit in experiment Markdown or CSV. Run both literal rules, no pruning or reopening. Prior F2 parity checks apply.

Same pre-L sampler, B and C inputs, scoring and fitting settings as 28 December. Keep the larger band [110592,221184), north, radius-two PatchedAnt, 4096 square, cap 2^29, stop 2^23 after area 221184. All RLLLRRLRRRLR LR cases and every 32nd RLRLLLLLLRLR LR case in the band starting with the first. Reuse training seeds 202612280201..216 and 301..316 for focal, 201..216 for comparator. Earlier focal 401..416 for replay validation only. Fresh test 202612290101..116 per word, no replacement, four workers. Require all training starts, ≥100 training outcomes each way per fit and ≥12 complete test starts each with ≥100 eligible cases for a supported comparison. Equal starts, paired sample SD, no independent-cell inference.

Replay the fixed 5×5 from the snapshot (lag one after departure two, facing up). End at first exit, third arrival, or lag 64. Verify the exit time, side and tile against a direct path oracle and recover the previous focal counts before testing. Exclude hits and pending from exit fits and scores, report both. The first outside site determines heading, since only the outward normal step can reach it. Compare heading alone H with exact crossing E (categorical outside site, incorporating heading). Both augment B. Also fit B, C, CE (C plus exit), D (B plus exit lag) and ED (B plus exit and lag). Use the same gradient boosting hyperparameters as before with categorical phases, heading and exit, numeric lag. Fit anew on exits, one numerical thread. Also restrict the original all-case B and C forecasts to these test exits to check that the earlier signal transfers. Keep all scores within identical test cases.

Primary RLLLRRLRRRLR, still waiting at 2^20 from departure two. Let G = mean loss B minus C on exits. If G ≤ 0 there is no positive refitted colour gain to explain. Predict (1) E recovers ≥75% of positive G and improves B on ≥75% of starts, (2) adding colours after E saves ≤25% of G, (3) E beats H by ≥.0002. Ratios of mean paired differences. These are predictive sufficiency tests under this learner, not causal identification. Report the same comparisons for 2^16 and the comparator. Check persistence by separately refitting B,C,E,CE on focal exits still waiting at lag 64, keeping the same two deadlines. Give observed waiting rates by exit and turn triple, without selecting a direction on test data. Freeze fits before test. No growth estimator.

### 29 December 2026 · 06:43 NZDT · Matching crossings after seeing the scores

Pruning index unchanged from 5c7e912 through 3b9222e. Searched `rg -il 'RLLLRRLRRRLR|2026122901|within.tile|within.exit|third arrival|paired forecast|exit heading|LR suffix' notes/pruning-index/entries`. Same NR-20261224, NR-20261225 and NR-20261228 IDs listed above, no within-exit comparison. Run the diagnostic, no reopening.

This is exploratory, prompted by the scores at e7dd234. On the same focal starts at 2^20, decompose the E−CE difference within each start into variation within groups and differences between group means. Group by exact tile and LLR/RLR, then also by exit lag. Repeat among lag-64 survivors. For each model average squared deviations of forecast errors from their group means, weighting events equally within a start. The remainder is mean squared group error. A forecast advantage purely between groups vanishes in the within component. Expect positive mean within-group savings even at fixed exit lag. No new parameter fits or deployable use of group outcomes.

### 29 December 2026 · What the exit predicts

[Primary evidence](results/colour_exit_scores.csv) at e7dd234. All 16 starts per rule passed. The pre-L patch alone reproduced the complete path's first stopping time, site and heading on the earlier 15,331 focal examples and both fresh panels. Focal 16,277 cases, 2,386 returned inside, 13,891 exited, none pending. Comparator 5,741 sampled, 233 returned inside, 5,508 exited, none pending. Of the exits, 1,636 and 291 respectively waited beyond 2^20. At least 634 focal and 331 comparator exits per start.

Paired Brier loss reductions, mean ± between-start sample SD, then starts improved out of 16. Each column gives the first model's loss less the second's. Positive favours the second. All fits restricted to the row's cohort.

| Rule and deadline | B−C colours | B−E crossing | H−E position given side | E−CE colours given crossing |
|---|---|---|---|---|
| Focal 2^20 | .001054 ± .000747 (16) | .000043 ± .000232 (8) | .000006 ± .000191 (9) | .001124 ± .000824 (15) |
| Focal 2^16 | .006714 ± .001484 (16) | .001096 ± .001407 (14) | .000362 ± .000865 (12) | .006635 ± .001770 (16) |
| Focal past 64, 2^20 | .000808 ± .000791 (13) | −.000032 ± .000170 (8) | — | .000812 ± .000806 (13) |
| Focal past 64, 2^16 | .004060 ± .001520 (16) | .000411 ± .000803 (12) | — | .003817 ± .001800 (16) |
| Comparator 2^20 | .000982 ± .001818 (11) | .000205 ± .000659 (10) | .000111 ± .000580 (9) | .000848 ± .001920 (10) |
| Comparator 2^16 | .003325 ± .001645 (16) | .000624 ± .001296 (11) | −.000183 ± .000940 (7) | .002699 ± .002007 (16) |

All three primary predictions failed. The crossing recovered 4.06% of G and won half the starts. Colours given the crossing still gained 106.7% of G. These are ratios of separate model comparisons, so they need not sum to 100%. Position beyond heading missed .0002 by a wide margin. Heading alone gained .000037 ± .000193 (9). Exit lag gained .000160 ± .000299 (11), with crossing adding .000039 ± .000227 (10). The old all-case forecasts B0 and C0 restricted to these same exits still gave .001172 ± .000945 (14). At 2^16 the crossing recovered 16.32% of G. It helps more at that deadline, though the change in outcome prevalence also changes the loss scale.

For a descriptive example, after LLR, the two upper crossings (−1,−3) and (1,−3) gave 335/2,928 and 241/2,464 still waiting at 2^20. The same crossings after RLR gave 173/1,102 and 130/903. These pooled rates mix starts and context. For every observed crossing, including rare ones, see the notebook and [counts by start and triple](results/colour_exit_tiles.csv).

[Exploratory decomposition](results/colour_exit_matched.csv) specified at cebc851 after the primary results. Within start, triple and tile, E−CE still saved .001115 ± .000822 (14). Adding exact exit lag to the grouping left .000950 ± .000774 (14). Of 13,891 trips, 293 were singletons under this last grouping. They contribute zero within-group variation and stay in the denominator. For the 12,301 still waiting at 64, corresponding gains were .000782 ± .000777 (13) and .000639 ± .000700 (13), with 286 singletons for the latter. Every split recovered the original loss to 1e−12. These are descriptive partitions of test errors. They cannot assign causal shares. Which colours are reread on re-entry, and which predict what lies outside?

### Reproduce the crossing forecasts

Registered db5972d, sampler 1a09108, models and training predictions 3b9222e. Use the locked environment above on Windows, Rust 1.99.1, uv 0.9.0. Same thread settings as the colour recipe except PROPTEST_RNG_SEED=20261229. Two Rayon workers for the full release suite (237 passed), four for the example, one numerical thread. The example reference test now checks the rotated coordinates and heading by differencing consecutive reference positions. Known Brier values, a constant baseline and a planted outer-colour control also passed. No change to walkers or growth fits. Fresh example SHA256 6dfe6c172d1571eba2401a38727fdc907b5655dcee67ea7ca05d8d3483626aa1.

~~~powershell
$ErrorActionPreference='Stop'
$env:PROPTEST_RNG_SEED=20261229
$env:RAYON_NUM_THREADS=4
$env:RUST_TEST_THREADS=2
$env:PYTHONUTF8=1
$env:OMP_NUM_THREADS=1
$env:OPENBLAS_NUM_THREADS=1
$env:MKL_NUM_THREADS=1
$env:POLARS_MAX_THREADS=1
$env:CARGO_TARGET_DIR='target/lr-exits'
$p='experiments/active/2026-12-fixed-exit'
$exe="$env:CARGO_TARGET_DIR/release/examples/2026-12-fixed-exit-colours.exe"
cargo test --release --locked -j 2 --example 2026-12-fixed-exit-colours
cargo build --release --locked -j 2 --example 2026-12-fixed-exit-colours
Get-FileHash $exe
& $exe $p train
& $exe $p test
& $exe $p exit-check
uv run --frozen --offline --group blog "$p/scripts/exit_forecast.py" train
& $exe $p exit-fresh
uv run --frozen --offline --group blog "$p/scripts/exit_forecast.py" test
uv run --frozen --offline --group blog "$p/scripts/exit_forecast.py" report
uv run --frozen --offline --group blog "$p/scripts/exit_matched.py"
uv run --frozen --offline --group blog "$p/scripts/notebook.py"
~~~

Start with an empty scratch/colours or reuse the unchanged train and test files as here. Each sampler stage skips completed seeds. [Analysis](scripts/exit_forecast.py) checks the original prediction hashes and the [new manifest](results/colour_exit_manifest.csv) before scoring. Report reads only [runs](results/colour_exit_runs.csv), [squared probability losses](results/colour_exit_scores.csv) and [crossings](results/colour_exit_tiles.csv). Equal weight per start for loss differences. Tile counts pooled for descriptive fractions only. First 0/1 denotes LLR/RLR. Frame origin at the ant before L, u right and v down, h clockwise from up = 0. Times measured from second departure throughout. The four trace fields from the full walk are checked then overwritten by replay. The return lag enters only the validation, outcome and lag-64 filter.

### 29 December 2026 · 06:50 NZDT · Until the first step back

At ac0e793eb72fad78e5466a62dc701c7cac802387 listed 36 records and checked titles and membership. Searched `rg -il 'RLLLRRLRRRLR|RLRLLLLLLRLR|2026122902|re-entry|reentry|third arrival|LR suffix|local replay|forecast' notes/pruning-index/entries`. NR-20261218-interior-area-spread uses another panel. NR-20261224-{contour-traffic,depth-shuffle,fixed-exit-disk,later-phase,profile-forecast,shallow-score} address depth passages, NR-20261225-{boundary-counts,first-contact,phase-one} address strip members, NR-20261228-{colour-gain,early-miss,lr-deadline,repeated-misses} and NR-20261229-lr-crossing address third visits. None tests first re-entry into the snapshot. No 2026122902 in experiment Markdown or CSV. Run both words, no skips or reopening. Same F2 checks as above.

Use the previous crossing sample definition (north, radius-two patches, area [110592,221184), side 4096, cap 2^29, follow 2^23 beyond the upper endpoint). Train on RLLLRRLRRRLR 202612280201..216 and 301..316, RLRLLLLLLRLR 201..216, retaining every 32nd comparator LR event starting with the first. Hold out 202612290201..216 per word, no replacements. Four simulation workers. Keep only first exits by lag 64 before third arrival, fixed pre-L 5×5. From arrival on the first outside tile count moves until any tile in that patch is reached, including the perimeter. Stop before reading it. The first move outside is tangential, so the minimum duration is two. Every exit has at least 2^20 moves of observation.

Same classifier and settings, numeric exit lag and categorical exact outside tile (hence heading) added to B. Compare this ED with CED adding the 23 pre-L colours. No outside observations as inputs. Fit separate survival probabilities at 2^k moves outside for k = 1,2,4,6,8,12,16,20. Average Brier savings equally over these eight horizons within each start, then equally across starts. Primary RLLLRRLRRRLR prediction is mean gain ≥.001 with ≥75% wins. A positive gain says the picture forecasts time spent outside, before rereading it. Secondary prediction for a long excursion is positive gain at 2^16 with ≥75% wins. Report all horizons and comparator. Require all training starts, ≥100 examples per class per fit and ≥12 complete test starts of ≥100 exits each. No primary verdict if a horizon lacks support. Report paired sample SD. No growth fit.

Check within-start variation in errors after grouping by LLR/RLR, exact exit and lag, as in the exploratory check above. Also report fractions still outside and still waiting for the target on the same clock. Separate landmarks from a full survival curve. Verify prior training samples, compare re-entry to a reference path scan, check known losses and freeze prediction hashes before fresh walks.

### 29 December 2026 · 06:55 NZDT · Do early turnarounds account for the gain?

After seeing the main scores (29743c30a6101fa013501226b1604489cc0f77f5), searched `rg -il 'RLLLRRLRRRLR|re-entry|outside at|survivor forecast|2026122902' notes/pruning-index/entries`. Same NR-20261224, NR-20261225, NR-20261228 and NR-20261229 IDs as in the re-entry registration. No outside survival landmark. Run without reopening. Refit ED and CED on the same focal training starts restricted to first trips still outside at 2 and separately 64. Reuse the same test starts restricted likewise. Compare Brier loss at 65,536 and 1,048,576 moves from exit, same gates and settings. Expect a smaller but positive gain at 65,536 after conditioning at 64. This asks if the early decisions account for the association. It is exploratory and selection changes the outcome prevalence.

### 29 December 2026 · First re-entry results

Frozen models bced97b, primary evidence 29743c3. Complete tests 16/16 per word, no pending cases. RLLLRRLRRRLR supplied 15,859 LR cases, including 2,411 third arrivals inside and 13,448 first exits (minimum 617 per start). RLRLLLLLLRLR supplied 5,744 sampled, 245 inside and 5,499 exits (minimum 337). Every replay agreed with the direct stop. All training rows matched the earlier sampler, all frozen hashes matched on refit. Known Brier losses and planted feature passed. Locked release suite 237 tests passed.

**Both registered focal predictions passed.** Across the eight deadlines mean Brier loss fell from .156119 to .150510, a saving of .005609 ± .001047 with 16 wins. Within groups matched on start, triple, tile and exact exit lag, the saving was .005037 ± .000999 (16). At 65,536 the corresponding gains were .001253 ± .000668 (15) and .000999 ± .000579 (15). All ± denote between-start sample SD. The eight deadlines use the same trips. Each gets equal weight within a start and each start gets equal weight.

| Moves from exit | Still on first trip, % | No third visit, % | Brier gain ± SD | Wins / 16 |
|---:|---:|---:|---:|---:|
| 2 | 62.24 | 100.00 | .011921 ± .002488 | 16 |
| 4 | 58.73 | 99.87 | .012225 ± .002604 | 16 |
| 16 | 39.99 | 95.41 | .008019 ± .002073 | 16 |
| 64 | 28.78 | 86.98 | .005358 ± .001373 | 16 |
| 256 | 21.23 | 76.29 | .003696 ± .001210 | 16 |
| 4,096 | 13.75 | 58.89 | .002339 ± .001049 | 16 |
| 65,536 | 9.35 | 44.53 | .001253 ± .000668 | 15 |
| 1,048,576 | 1.28 | 11.01 | .000060 ± .000070 | 12 |

At the last deadline only 174 of 1,481 pooled target waits were still first outside trips. The other 1,307 had already crossed back inside at least once. They might have gone out again. These counts use the exit clock for both events. They cannot be read as the share of the earlier third-visit forecast gain explained by the first trip.

On the comparator gains at 2 and 4 were .003838 ± .005766 (12) and .004267 ± .005504 (14). At 16, 64 and 256 they were −.000582 ± .003378 (7), −.000553 ± .001469 (5) and −.000313 ± .001267 (5). Training positives fell to 68, 37 and 16 at the last three deadlines. No scores there or overall comparator verdict. Retain the mixed secondary results. Neither a general failure nor a new exclusion follows.

[Exploratory refits](results/colour_entry_conditional.csv), specified b9880d1 after scoring. Among 8,363 trips still outside at 2, gains at 65,536 and 1,048,576 were .001350 ± .001211 (14) and .000071 ± .000169 (11). Among 3,865 still outside at 64 (minimum 175 per start) they were .001721 ± .003051 (11) and .000126 ± .000774 (10). The mean at 65,536 was positive but larger than expected, and wins less consistent. These tests reuse the starts and change prevalence. The result for prolonged trips is tentative.

Once outside, the route to the next inside tile is determined by the exit state and exterior field alone. Any extra predictive power is indirect. The baseline may miss aspects of local history associated with the exterior. Nothing here identifies a particular feature of the outside field or shows that changing the inside after exit can affect this trip.

### Reproduce the re-entry forecasts

Registration b572382, sampler 4b1d3ae. Same locked environment as the crossing study, Rust 1.99.1, uv 0.9.0. Fresh release executable SHA256 86D2995BFE863BC8AE435CCC6B6C4154DB04A9233A2FD095004B1261AA9D7993. The train stage of the original sampler can be skipped if already present, as here. Per-seed .done markers allow resumption. Run from the repository root.

~~~powershell
$ErrorActionPreference='Stop'
$env:PROPTEST_RNG_SEED=20261229
$env:RAYON_NUM_THREADS=4
$env:RUST_TEST_THREADS=2
$env:PYTHONUTF8=1
$env:OMP_NUM_THREADS=1
$env:OPENBLAS_NUM_THREADS=1
$env:MKL_NUM_THREADS=1
$env:POLARS_MAX_THREADS=1
$env:CARGO_TARGET_DIR='target/lr-entry'
$p='experiments/active/2026-12-fixed-exit'
$exe="$env:CARGO_TARGET_DIR/release/examples/2026-12-fixed-exit-colours.exe"
cargo test --release --locked -j 2 --example 2026-12-fixed-exit-colours
cargo build --release --locked -j 2 --example 2026-12-fixed-exit-colours
Get-FileHash $exe
& $exe $p train
& $exe $p entry-train
uv run --frozen --offline --group blog "$p/scripts/entry.py" train
& $exe $p entry-test
uv run --frozen --offline --group blog "$p/scripts/entry.py" test
uv run --frozen --offline --group blog "$p/scripts/entry.py" report
uv run --frozen --offline --group blog "$p/scripts/entry_conditional.py"
uv run --frozen --offline --group blog "$p/scripts/notebook.py"
~~~

[Sampler](../../../examples/2026-12-fixed-exit-colours.rs) registers each excursion on all 16 perimeter sites. The first subsequent contact ends it. Independent sparse paths were scanned directly in 32 property cases. The raw outside duration clips at 1,048,577 and is only used on exits. This is right censoring beyond the last deadline. No mean of clipped durations. [Forecast code](scripts/entry.py) uses the same settings as before. For each word, power and model [manifest](results/colour_entry_manifest.csv) records the count still outside and the SHA256 of the vector of little-endian double training probabilities. Empty digest denotes an unsupported fit. Training and testing compare existing files on rerun. [Training coverage](results/colour_entry_train.csv), [test coverage](results/colour_entry_runs.csv), [per-start results](results/colour_entry_scores.csv). In the last table outside means still on the first trip, target means no third visit yet, both at 2^power moves from exit. ED and CED are mean squared probability errors. The within columns centre errors in each start, triple, tile and exit lag group as above.
