# Depth return lab

### 2026-12-24 19:53 +1300 · 7daa7d6 · intent
Distinguish deeper paths from slower returns on fixed-depth paths. No pilot. Eight logical CPUs, two workers. uv sync --frozen and uv run --frozen experiments/_lib/lawmod.py @(Get-Content $p/rules.txt) --family F2 succeeded.

Base 7daa7d601c0a8c96821e00bea771930f5dd8c122. Checked all 17 titles and membership predicates. git grep -ilE with the six rules joined by | in notes/pruning-index/entries returned none. 'penetration|depth|first.passage|boundary return|excursion' matched NR-20261025-kappa-exposure-classes-exposed-edge, NR-20261027-reflecting-cup-d-calibrator, NR-20261028-excursion-score-compact-d-calibrators, NR-20261205-excursion-linear-scale, NR-20261218-{bounded-passage-delays,interior-area-spread,nine-letter-swap,record-time,seven-slow-comparisons}, NR-20261224-return-transfer-moving. Different objectives (exposure, walker calibration, quartiles, proof, area, mutations, speed) or earlier seeds and duration-only thresholds. The last explicitly invites a depth test. No exclusion or reopening. Read Q36, the return ledger and prior transfer study. F2 check finished on all six. No invariant invoked.

### 2026-12-24 19:56 +1300 · ffba05d · observation
11 first_passage and 2 example release tests passed in target/depth-ffba05d. Sparse shell distance and offline trip checks on 20,000-step rotor, random walk and PatchedAnt fixtures (seed 20261224), hand tie path and analyze.py --check pure shifts/disjoint support passed. Binary SHA256 CBA4F691676655AEABEBF0CA773ABEE2F2E1EACEA77CD0B7BF02F839C9AE562D. Proceed with frozen rules.txt and starts, no exclusions.

### 2026-12-24 19:57 +1300 · da065b8 · deviation
All 48 reached target, 2-thread release sample. Python wrote status.csv and starts.csv then Polars inferred mixed numpy and Python booleans as float, blocking rule summaries. Saw first two start records. Preserve partial outputs in scratch and explicitly cast the eligibility flag to bool. No thresholds changed.

### 2026-12-24 19:58 +1300 · 1340712 · observation
Rerun analyze.py succeeded. P1/P2 3,0,0,8,0,0 eligible starts, P3 8,0,0,8,8,8 in rules.txt order. All four supported P3 rows meet both criteria. Two starts of RLLRRLLLLLLL had no large-band long trips. Do not lower the gates retrospectively.
## Follow-up registration · 2026-12-24 19:58 +1300

Stage one inconclusive. P1/P2 support 1/6 rules, P3 4/6. Even the large-only trips have physical depth data, so avoid matching for a spatial accounting test. Inspected stage-one summaries and support before designing this stage. New seeds 202612240201..216 per rule, same six, board, windows, cap, patch, two workers. Index 1340712, same predicates as above. Repeat git grep -ilE '2026122402|first hit|first.passage|return time|depth' hits the initial list minus NR-20261028-excursion-score-compact-d-calibrators and NR-20261218-bounded-passage-delays. No seed match in experiments for 20261224020. No exclusion, no reopening.

Per start require both windows complete and >=20 long trips per window (T>=4096). No peak overlap needed. Separately require >=40 hits of depth 16 per window on all trips for the crossing test. Require >=12 of 16 starts per rule and >=5 rules per test, pass on >=5 rules. Keep starts equally weighted. Report start SD, missing starts and a 100-trip sensitivity. Do not retrofit to stage one.

A. Mean peak and mean T both increase. More than half of the increase in mean T is spent physically at d>=64 (threshold about half the small geometric ceiling). Record sensitivity at 32, 96, 128. This addresses where extra time goes, but deep residence alone could reflect slower motion.
B. Among all trips hitting 16, predict mean time from first 16 increases >=1.5x and mean time from LAST 16 stays within [0.8,1.25] (mean of start ratios). The final leg includes the last 16 and all subsequent interior steps. It is selected by future behaviour. Also measure last 64 among long trips reaching 64, and a peak-matched check on long trips with exact peak shared by both bands, min-share weights as P2, report coverage and no generalisation beyond overlap.
C. For a separate check on penetration, trips with H>=128 are impossible in band zero. Predict trips in that class contribute over half the long-mean increase (total T of those trips divided by ALL long trip count, compare to half the difference, require positive increase). Contrast with time actually beyond 127. No claim that every step on such a trip is caused by going deeper. Synthetic decomposition, updated offline oracle and tie fixture must pass before launch.

### 2026-12-24 20:00 +1300 · 679fb8b · observation
Updated tie and offline tests both passed, follow.py --check passed. Fresh binary DB7D21F73867772E4D60B2FBE91C31B4E147C16B1DC80D38F24919F01511C3AF in target/depth-679fb8b. Launch 96 registered follow starts.

### 2026-12-24 20:02 +1300 · e89618d · observation
Follow run wrote 96 markers. follow.py passed A and C in five supported rules, B in all six. RLLRRLLLLLLL had only 11 eligible pairs for A/C. The 100-trip sensitivity lacks panel support. PowerShell Import-Csv rejects h0/H0 despite distinct names in Polars. Retain original follow CSVs in scratch, rename hit counts for portability and add a post hoc within-long comparison to check that B generalises to the primary population. No verdict change. Replay with one worker in an independent directory and compare raw files.

### 2026-12-24 20:04 +1300 · 35b725b · observation
After preserving the initial follow summaries, reran follow.py. Post hoc long-only first ratios 1.95–4.63 vs final 0.956–1.004 on the five supported rules. 237 release tests passed. Used scratch/replay as a second experiment directory with copies of rules.txt and scripts, final binary with RAYON_NUM_THREADS=1, both commands and analyses. Get-FileHash matched 96 first-stage and 192 follow raw/marker files and all five summary files. Threshold 96 accounts for 29–50%, so distinguish occupying deep layers from taking a path that merely reaches them. No negative signature warranted for the first panel because support failed.

### 2026-12-24 20:07 +1300 · 42b0064 · decision
Executed notebook.py in a clean uv kernel (Windows selector and local transport warnings), validated blog/scripts/atlas.py --check and eight test_atlas.py tests. Record first-stage failure of support and second-stage positive finite-panel results separately. End current runs. Keep the recorder available for comparing first exits without conditioning on peak.
