# Fixed exits
### 2026-12-24T20:12:56.0489478+13:00 · 934fb3f · intent
After the three studies and corrections, Q36 and kappa ledger, test local motion without selecting on future peaks. Avoid identity-based predictions, dense context lookup and pooling starts.
### 2026-12-24T20:12:56.0498927+13:00 · 934fb3f · decision
At 934fb3f8acca666607aed6e201889bc0726e2efd listed entries and inspected all 17 titles and membership conditions. rg -il -f rules.txt returned none. Adding -e 'first.exit|transport|depth|202612244' found NR-20261025-kappa-exposure-classes-exposed-edge, NR-20261205-excursion-linear-scale, NR-20261218-{interior-area-spread,nine-letter-swap,record-time,seven-slow-comparisons}, NR-20261224-return-transfer-moving. These cover exposure, time quartiles, area fractions, swaps, unbounded escape, speed and moving duration thresholds respectively. Last explicitly excludes spatial crossings. No matching objective or seeds. Include all six depth-return rules and controls, skip and reopen none. No 202612244 seed hits in experiment Markdown or CSV. F2 ran for all six, no transport law assumed.
Two pilot and sixteen confirmatory patches per rule at cap 2^28, four CPU workers.

### 2026-12-24T20:14:52.0778900+13:00 · 9200126 · observation
Fresh release build 902CF1DFA5E1E22DA7387196B2DFE021477341490C4E77E85C62131560B8019A. All 11 first_passage and 3 example tests passed. Planar 20000 RW exits mean 514.56465 (+0.50%), p 0.5042 (+.0042). Offline scaled clocks agree on rotor, ant and RW. uv run --frozen analyze.py synthetic composition and doubling passed. Proceed to pilot.

### 2026-12-24T20:15:07.9648531+13:00 · a411f85 · observation
Release example pilot finished 12/12 at area 131072 with zero pending. Check support only.

### 2026-12-24T20:15:40.5460772+13:00 · a411f85 · decision
Pilot support 12, 11, 4 of 12 at 24,48,72. Keep 72 as registered even if unsupported. Freeze analysis and launch confirm unchanged.

### 2026-12-24T20:16:51.5982345+13:00 · d76652f · observation
d76652f confirmation and analysis finished 96/96. P1 passes 5/6 at 24, 1/6 at 48, only one supported at 72. No slowing wins. At 48 P2 6/6 and duration wins 5/6. Descriptive diagnostics show RW deep probability changes .086 to .197 near the ant shifts .084 to .203, but RLLRRLLLLLLL differs by .076. This motivates prospective geometry transfer. See results/rules.csv.
### 2026-12-24T20:17:14.5296175+13:00 · d76652f · decision
## Geometry transfer registration · 2026-12-24T20:17:14.4880181+13:00

After d76652f confirmation P1 failed at 48 and support failed at 72. Repeat index at d76652f358ee5ce46bd94c2cf96d97fa6c1a2ef7 with rules.txt and 'first.exit|transport|depth|202612244|geometry|shadow'. Same seven plus NR-20261028-excursion-score-compact-d-calibrators, NR-20261026-wall-vs-memory-no-wall-porous and NR-20261218-bounded-passage-delays (different walkers or bounded passage proof). No prior experiment Markdown hit on 2026122442. No exclusion or reopening. All six rules as before, 16 unused seeds 202612244201..216, four workers. Tripling areas makes 72 more accessible. Bands [49152,98304), [196608,393216), cap 2^29. Only m=72, width 16. Same eligibility, P1 and controls. No tuning on this cohort.

G1. Predict large minus small deep exit probability by the same change for one RW per actual centre launch. Predict strip time ratio by RW ratio. Require mean paired signed residual across eligible starts within ±.05 for probability and ±.10 for ratio, and diamond ratio within [0.9,1.1], jointly on >=5 rules. Require smaller start MAE for probability than zero change on >=5 rules separately.

G2. At each actual deep exit (88), launch one additional independent RW until depth 72 on this same frozen map. Predict large mean wait by small mean ant wait times large/small mean RW wait. Require >=40 deep exits each side plus original gates. Compare absolute relative errors per start. Predict median <=.25 AND strictly beating a doubled small mean in median error within >=5 rules. Report persistence, dispersion and support. RW uses target sites and geometry, so this tests conditional transfer only. A miss may reflect finite RW sampling, conditioning on exit locations, or genuinely different deep motion. No fit. Require lower-hit RW calibration in a synthetic bounded strip and unchanged oracle tests first.

### 2026-12-24T20:18:12.2419279+13:00 · c3035e9 · observation
Lower target calibration mean 509.1197 vs 512 (-0.56%). Four release example tests passed, synthetic analysis rerun. Fresh binary E0E56E3F227AEE784660F1A51173EA77C8DDFAD49D106FC3B1E4D7704F308A9C. Proceed with registered follow-up.

### 2026-12-24T20:20:46.5440852+13:00 · a90f81d · observation
Follow-up a90f81d completed all 96. G1, beats, G2 and P1 passed in all five supported rules. RLLRRLLLLLLL only 10. Median G2 errors .036–.084. Surprising consistency of the multipliers raises a simpler null, an equal-area disk.

### 2026-12-24T20:20:46.7409900+13:00 · a90f81d · deviation
Replay used original binary for pilot and confirm (header without rw_wait), which rejected follow at CLI before measuring. Retain replay-follow.log locally. Restarted only follow with verified second binary and three workers.
### 2026-12-24T20:21:10.6480420+13:00 · a90f81d · decision
## Exploratory benchmark · 2026-12-24T20:21:10.5856965+13:00

After seeing the narrow G2 multipliers, same follow cohort only, no new trajectories. Repeat search at a90f81d14849f4675390eb7aa81f57b85c4481bc with rules file and previous follow expression plus '|disk|circle'. Same ten plus local NR-20261224-fixed-exit-direction (primary P1 only). No exclusions or reopening. Use identical G2 support.

In a disk of radius R take the contour radius b=R−72. For planar diffusion with constant coefficient D the expected time to first hit that circle from radius r is (b²−r²)/(4D), by applying D times the Laplacian and setting zero boundary value. Starting at b−16 gives a mean proportional to R−80. Set R=sqrt(A/π) at the geometric midpoint of each area band. This ignores holes, departure locations, lattice anisotropy and actual within-band weighting. Predict this fixed multiplier also achieves median relative error <=.25 in >=5 rules. Compare paired RW to this disk and to all other same-rule starts' RW multipliers, using mean absolute relative errors averaged over starts and all mismatches. Expect the paired control to beat both in >=5 rules if the actual map and sites matter. Exploratory, no significance test. Verify a pure scale fixture and exact equality for constant multipliers.
