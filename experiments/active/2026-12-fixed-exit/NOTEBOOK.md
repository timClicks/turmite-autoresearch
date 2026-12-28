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

### 2026-12-24T20:21:45.9499238+13:00 · c2cf082 · observation
237 default release tests passed. disk.py on committed follow.csv gave 3.16366, median errors 5.3–10.7% on five supported rules. Paired beats disk and mismatches in 3/5 only. Finite post hoc miss, RW noise limits comparison. Need an out-of-sample disk test.
### 2026-12-24T20:22:05.5489061+13:00 · c2cf082 · decision
## Disk holdout registration · 2026-12-24T20:22:05.4949508+13:00

Exploratory disk prediction passed, paired superiority failed (3/5, see results/disk.csv). Before new runs, repeat same search as exploratory at c2cf082aee6287f911df3b13047e1c81d18654b5. Same 11 matches and dispositions, no experiment Markdown hits for 2026122443. All six, no pruning. Fresh 202612244301..316, same setup, cap 2^29, four workers. Area [49152,98304) to [110592,221184), so planned radius ratio 1.5. Use m=24 and 72 with half-width 16. Same clocks and G2 support gates at BOTH centres on same starts. No shadow walks needed for scoring.

H. Use only the smaller mean deep wait for each start and centre times (1.5R−m−8)/(R−m−8), R as above. Require median absolute relative error <=15% and strictly better than scaling by 1.5 at BOTH centres, plus higher observed wait multiplier at 72 than 24 on >=12 paired starts, jointly for >=5 rules. Report between-start SD and compare also the change in observed multipliers against the predicted difference. No claim on full return or fitting D. Seed roles disjoint. No further tuning.

### 2026-12-24T20:23:06.2409749+13:00 · 2a3b37e · observation
Pilot and confirmation with two threads and follow with three reproduced all six CSV files including disk byte-for-byte. Third build 7151CEAE131A16465955E9A2FDDB708E1AF09E3FC8854244FF9857DCB3164C0F passes four release tests. Synthetic H passes. Frozen predictions 1.63705 and 2.08183.

### 2026-12-24T20:24:52.6718892+13:00 · 69240c9 · observation
Hold 96/96 complete. H misses (3/5 supported). RLLLRRLRRRLR reverses mean ordering, only 5/16 have higher multiplier at 72. RLRLRLLL narrowly loses to 1.5 at 24. Six RLLRRLLLLLLL insufficient pairs. Post hoc initial support audit of confirm.csv found all 59 excluded centre-72 starts below overlap or absent, only 22 below 40 launches in small, corrected draft. Inspect the outlier's two clocks descriptively on same H pairs.
### 2026-12-24T20:25:09.6323559+13:00 · 69240c9 · decision
## Nested waits · 2026-12-24T20:25:09.5589176+13:00

H failed. Post hoc diagnostic on identical holdout pairs. At 69240c9 repeat disk search with '|nested' added. Same 11 matches, no exclusion or reopening. Every 88→72 wait lies in a 40→24 wait because all paths start at the boundary and cannot skip contours. For each start, W24 = B + K W72 where K counts 88 exits per 40 exit, W denotes mean wait, B is the remaining time per 40 exit (can include visits above 72). Split the product difference symmetrically. On RLLLRRLRRRLR predict K growth accounts for over half of the mean W24 increase, with both diamond ratios within 10% of unity. Contrast the other supported rules. This is accounting on selected data.

### 2026-12-24T20:26:00.8079283+13:00 · f694353 · surprise
Nested prediction missed. RLLLRRLRRRLR count term 36.5% despite K nearly doubling, diamond ratios .991 and .996. Other supported count shares .250–.281. Remainder includes high-depth motion, no direct attribution to traps. H merits a finite signature. Post hoc diagnostics on the same rows do not independently exclude mechanisms.

### 2026-12-24T20:29:34.6772192+13:00 · 1b98467 · observation
Notebook executed from a clean kernel with four code cells, one plot and no error outputs, nbformat validated. Windows reported kernel permissions warnings. Initial atlas check caught missing guide. Added experiment-guides.tsv row, atlas check and eight tests passed. Final release repeat 237 passed. Final two-worker replay of 300 starts reproduced all nine result CSVs and all status markers byte for byte. Raw follow/hold identical, pilot/confirm match after extra unused zero column and identical on original binary.

### 2026-12-24T20:29:34.8009592+13:00 · 1b98467 · dead-end
NR-20261224-fixed-exit-direction pins c3035e9 and NR-20261224-fixed-exit-disk pins f694353. Defer exact failed panel predictions only. Other horizons, contours or objectives remain open. No signature for missing overlap or the post hoc accounting on reused data.

### 2026-12-24T20:29:34.8787577+13:00 · 1b98467 · question
Can we predict the chance of first entry to depth 88 separately from repeat visits within a 40→24 interval? End session with local evidence and no push.
### 2026-12-24T20:36:45.2047558+13:00 · fab79f1 · intent
Resolve entry versus repetition and link conditional waits to unconditional growth. Checked prior corrections, holdout and nested results. Prior focal starts have many passages but fewer independent boundary trips.
### 2026-12-24T20:36:45.2048163+13:00 · fab79f1 · decision
## From first access to growth · 2026-12-24T20:36:45.1630305+13:00

At fab79f1b36ab77e60b125e0b27b0ab44c09b0134 checked the 19 index entries (17 above plus the two fixed-exit signatures). Repeated rg -il -f rules.txt, hit NR-20261224-fixed-exit-disk only. Adding 'first.exit|transport|depth|2026122444|geometry|shadow|nested|repeat.visit|core access' hits the ten in geometry transfer plus NR-20261224-fixed-exit-direction and NR-20261224-fixed-exit-disk. The latter address P1 and H only. None covers new access, repeat or time per birth forecasts. No experiment Markdown or CSV seed prefix hit. Repeated F2. Include all six unchanged, skip and reopen none.

Use the same two holdout windows, board, cap, patch and four workers as H. Seeds 202612244401..402 development for validation only, 202612244411..426 confirmation. All claims conditional on the familiar rules. At each passage 24→40 start monitoring until first return to 24. Count N complete 88→72 waits inside it (must return to 72 before rearming). Keep zero counts. Shadow each actual 40 site by one independent symmetric walk through the same frozen map until 24, recording N and duration. This tests the role of the geometry and launch sites without feeding the walk later ant locations. Record total steps per band too. No peak or duration selection. Status, counts and pending per start. Require both bands complete, ≥100 passages from 40 across ≥10 distinct boundary excursions, ≥20 passages reaching 88 in each band for both ant and walk. Require ≥12 of 16 pairs per rule, ≥5 rules per panel. Equal paired starts, sample SD, first 40 per excursion sensitivity. Focal rule RLLLRRLRRRLR must itself qualify. No launch independence assumed.

A. K=E[N]=p M with p=P(N>0) and M=E[N|N>0]. Split its increase within start using midpoint weights. Expect repeat multiplicity M to contribute over half of the positive change on the focal rule, and larger M in ≥12 starts there. Predict its K ratio (mean of paired ratios) exceeds 1.6 and exceeds the walk's by ≥.25. If the walk reproduces the excess, look first to geometry and start composition. Compare each rule with a disk: harmonic hitting probability at depth x before returning to depth 24 is log((R−24)/(R−x))/log((R−24)/(R−88)). Thus p uses x=40, M=1/(1−p72) by restart at 72. Report changes and recurrence without assuming renewal in ants.

B. At representative radius R=sqrt(geometric midpoint area/π), approximate a 16-wide annulus by its mid-circle with radius b=R−m−8. If crossings per unit new area are proportional to b/R (uniform local traffic per unit contour length and per unit outer perimeter), and waits proportional to b, their time per new site scales as b²/R. Forecast LARGE from SMALL measured values, for m=24 and 72 independently, using only planned areas. Predict median absolute relative errors ≤.15 for crossing rate and ≤.20 for time per new site at BOTH centres, with time error strictly beating a plain 1.5 multiplier at 72, jointly on ≥5 rules. Compare to total steps per site and to holding the rate fixed. No estimated diffusivity. Growth test uses all passages, no future-based subset. For a direct growth forecast assume the remaining time per birth outside the 40→24 waits stays fixed, add predicted 40→24 contribution. Predict median relative error ≤.10 on ≥5 rules. Compare to multiplying the whole clock by 1.5 and persistence. This is a finite predictive test of assumptions behind the cube root, no exponent fit.

Require direct depth and offline path oracle on ant, rotor and walk, known annular splitting surrogate on a flat folded strip, composition-only fixtures, and agreement with nested totals on previously measured starts before confirmation.

### 2026-12-24T20:38:21.6254401+13:00 · c51bb8d · deviation
Folded RW 20000 samples .25195, 3.95138, 4585.994 vs .25, 4, 4608. First new oracle failed on rotor event 79. Depth trace immediately after filling a hole started at depth 4, bypassing fixture depths 1 and 2. Raw streamed first exact 2 included an outward crossing. Require observed 24 before counting 40. Test direct path with skipped initial depths and audit all holdout starts for any skip of 24. No production core starts yet.

### 2026-12-24T20:38:41.3024088+13:00 · c51bb8d · observation
An intermediate edit left the arm unset (oracle 0 vs 1286). Final oracle with explicit arming, direct depth and independently split paths passed all three walkers. 11 first_passage tests passed. Fresh release SHA256 0AD9E7D0EFC45D7574BEB358E3869A98EFD2EB51ED3F52FEB505F4F4420DFFAC. Audit and dev only.

### 2026-12-24T20:40:22.2241758+13:00 · 1f2470c · observation
1f2470c dev 12/12, audit 96/96 completed. 40→24 counts and elapsed sums match hold.csv exactly. All differences in deeper totals confined to RLRLRLLL, 73 fewer events and 240220 fewer steps inside armed passages. Strict all-72 nesting in the initial post hoc analysis was false. Directly count 72→88→72 before first 24 and check reconciliation per band before scoring. Preserve old files.

### 2026-12-24T20:41:26.3422294+13:00 · 1f2470c · decision
Independent counter tracks 72→88→72 before ever hitting 24 since depth zero. Hand fixture expected 5 initially, but the two actual elapsed intervals in the synthetic list are 2 and 1, corrected expectation to 3. Three release tests passed. Fresh binary E5457D0BF22923121A490FD0932C2F75A497EE7814DCC34BFB653340E7280BA2. core.py pure shifts passed. Need exact reconciliation over 192 bands.

### 2026-12-24T20:42:26.1091879+13:00 · d710ed2 · observation
Independent counter at d710ed2 reconciles all 192 bands to the step. Every unmatched wait was before first 24. RLRLRLLL count share .277939 instead of .28145. Proceed with frozen core confirmation.

### 2026-12-24T20:43:40.2714037+13:00 · e1f593d · observation
All 96 confirm complete, five supported rules with 16 starts and RLLRRLLLLLLL only 11. Focal A and excess passed: K ratio 2.031 vs RW 1.414 and M up 16/16, repeat share 55.5%. Sensitivity first 40 per excursion reverses split .277 repeats vs .364 access. B and growth G pass only three, misses on RLLLRRLRRRLR and RLRLRLLL. Disk, matched walker and actual diverge. Need to hold the post-return launch sites fixed to ask about persistence.
### 2026-12-24T20:44:05.6813633+13:00 · e1f593d · decision
## Where does escape fail? · 2026-12-24T20:44:05.5711777+13:00

After core results, repeat at e1f593d with 'first.exit|transport|depth|2026122445|geometry|shadow|nested|repeat.visit|core access|reentry' plus rules.txt. Same 12 signatures and dispositions as core, no experiment Markdown hit for new prefix, no exclusion or reopening. Select focal RLLLRRLRRRLR and comparator RLRLLLLLLRLR (stable traffic, B and G pass). Other four not targeted, no panel extrapolation. Fresh radius-two starts 202612244501..516, same holdout windows, board, cap and workers. No changes to walkers.

On every return to 72 after 88 inside an armed 40→24 passage, measure whether the ant gets out to 24 before hitting 88 again. Each successful passage with N>0 yields exactly one escape in N attempts. Factor the escape chance as product of chances to reach 56 from 72, 40 from first 56, 24 from first 40, each before 88. At the actual start of each available stage launch two independent symmetric walks until its endpoints. Stage-specific launch sites come from the ant even for later stages. This standardises sites locally and need not reproduce one walk from 72. Also score a separate full walk from actual 72 to 24 or 88. Distinct from walkers launched back at 40 on entry.

For each paired start decompose log M growth into log(small escape probability / large) per stage. Require completed bands and ≥100 attempts at each stage, ≥20 escaping passages from ≥10 distinct boundary trips and positive walk success per stage each band. Require ≥12/16 pairs per rule. Weight starts equally. Predict on focal rule the last stage contributes over half of positive mean log M growth, and the mean full escape probability falls by ≥.04 more than on matched walks. Expect comparator full excess drop within ±.03. Report first attempt per 40 passage, first 40 per boundary trip, SD and sign counts. No inference of causality. Before fresh runs require synthetic stage ties, flat-walk splitting, independent attempt reconstruction and agreement with frozen core counts on previously used seeds.

### 2026-12-24T20:45:59.2618196+13:00 · 37a4d01 · observation
Two-worker replay matches six new CSVs, default release 237 passed. Stage build initially failed on moved stage path, fixed ownership. Fresh binary E17B83E3346D357675F3549E2962D4E64D2653D58F09BA29935A44B8C039243C passes five tests. Flat split 20000 each .4957/.66965/.74405/.2476 vs .5/.66667/.75/.25. Four old traces agree byte for byte including passage counts, every attempt sequence verified. Proceed to escape.
### 2026-12-24T20:47:51.7836806+13:00 · 6aa98c4 · observation
Escape 32/32 supported. Focal late share .1587/.2859 passes, excess .0355 ± .0284 misses .04 despite 16/16 positive. Comparator −.0026. Two-worker replay matched both CSVs.
### 2026-12-24T20:47:51.7837392+13:00 · 6aa98c4 · decision
## Tape replay registration · 2026-12-24T20:47:51.7041708+13:00

After the escape study, at 6aa98c408d7b2201e798b63142585899cecb605c plus local contour-traffic entry, rules.txt with 'first.exit|transport|depth|2026122446|geometry|shadow|nested|repeat.visit|core access|reentry|heading|intervention|shuffle' gives same 12 as core plus NR-20261022-additive-laws-order-blind, NR-20261028-wall-vs-memory-bounded-random-fresh-compact, NR-20261218-positive-speed-retrieval, NR-20261218-rear-square and NR-20261224-contour-traffic. These concern additive invariants, modified fresh ground, asymptotic speed, pair erasures and growth forecasts respectively. No exclusion, no reopening. No experiment Markdown seed prefix hit. Same two rules as escape, same conditions, 202612244601..616 each. Four workers. No reuse of these starts for tuning.

At the first 40 after a 72 outward attempt that got through 56, freeze before processing 40. Run until 24 (success) or 88. Use (i) original replay, (ii) reverse incoming heading only, (iii) uniformly permute phases separately within each exact depth 25..87, (iv) permute within depth AND current turn, preserving every next instruction. Actual launch position, shape and field outside stay fixed. One sample per shuffle arm and launch, fresh deterministic streams. No feedback into factual path. Record at most 2^20 steps per replay. Report censored episodes, bound success from unresolved, require zero censoring and exact original replay agreement for primary scoring. At least 100 launches per band in ≥10 boundary trips, ≥12 of 16 pairs per rule. Equal start weight and sample SD. Check against old traces, known synthetic cases and full permutation law before fresh runs. Edited states need not be reachable.

D = small minus large fraction reaching 24 first. For focal RLLLRRLRRRLR predict original D ≥.08, full shuffle reduces D by ≥.05, heading reversal changes D by <.03. Predict preserving next turns retains ≥75% of original D if currently visible instructions organise the barrier. Report paired changes in outcomes even if D is stable. Comparator RLRLLLLLLRLR should have |original D| and |full change in D| ≤.04. These are finite effects of specified interventions on sampled states. No claim that a site, turn or phase is individually necessary.

### 2026-12-24T20:49:38.1836819+13:00 · 593ff71 · observation
Fresh release 9D043D585E722B09E34A8EB536C7F4F9E82BFF50725F2539F5B9406B83689F9B passed six tests including permutation support, uniqueness, class and frequency checks. Four prior starts using sham produced identical unedited passage and attempt traces to 6aa98c4. 8685 replay records verified against original branch outcomes. Freeze and proceed.
### 2026-12-24T20:51:26.7922951+13:00 · 5e96bbb · surprise
All 70144 factual outcomes matched and no cap. D focal .09054 ± .04892. Reverse .09831, next turn preserved .09988. Depth shuffle .13376, reduction −.04322 ± .03790, only one positive. Comparator meets tolerance. Reproduced tapes and scores with two workers.
### 2026-12-24T20:51:26.7923472+13:00 · 5e96bbb · decision
## Does the colour distribution by depth matter? · 2026-12-24T20:51:26.7053458+13:00

After tape, index at 5e96bbbb28e77d0e09439bb30c395e90bc42067e. Prior tape search replacing 2026122446 with 2026122447 and adding '|gradient' yields identical 17 matches. No hits for new prefix in experiment Markdown. Same two words, no exclusion or reopening. All tape gates, conditions, board, windows, replay cap and workers unchanged. New starts 202612244701..716. Independent seeded arms on every same launch.

The depth shuffle preserved a potentially important input. Pool phases across the whole mutable annulus (25 through 87), permute uniformly without replacement, preserving the global phase histogram but removing depth dependence in expectation. Also try independent uniform phases over the rule. Retain earlier arms, and use the existing walk launched from each actual 40 as a geometry benchmark. Validate unchanged earlier branches on old tape starts and uniform sampling before proceeding.

Focal prediction: depth shuffle D≥.08 and pooling reduces it by ≥.05. Predict pooled and uniform D each within .03 of matched walk D. Comparator absolute depth versus pooled difference ≤.03. Report paired SD and signs. The main contrast between two randomisations tests retaining the observed phase distribution by depth in a randomised background. It cannot establish that this distribution is necessary in unedited fields. If pooling fails, consider global phase composition or walker-specific responses to geometry. No further model tuning on this sample.

### 2026-12-24T20:52:27.8289440+13:00 · 67f5766 · observation
Release suite again 237 passed. Extended build 0A652EA1D997784A73AE77F15F16625EBF71B5F3511BA4FF7BAE3B266CD2EBA4 seven tests including uniform phase check passed. Extended 8503 previous launches on four starts, every original and edited outcome and time agreed with old tape traces. Proceed with pooled comparison.

### 2026-12-24T20:53:56.0081635+13:00 · 12a78be · observation
12a78be pool stage, 32/32 starts, 69569 launches, zero caps. Profile and matched walk predictions passed, comparator passed. Focal D .1628 vs .0260, difference .1369 ± .1483, 13 positive starts. Range −.030 to .437, hence important heterogeneity. Pooled D and uniform D close to walk. This is a controlled distributional intervention, not direct evidence for the cause of the unedited effect.

### 2026-12-24T20:57:07.6848425+13:00 · aed33a1 · dead-end
NR-20261224-contour-traffic pins the joint and total clock misses at 37a4d01. NR-20261224-depth-shuffle pins the wrong-sign intervention at 67f5766. The .04 excess drop threshold also failed at 593ff71. Its observed effect had a consistent sign and uncertain magnitude, so no wider exclusion. No pruning on unsupported starts.

### 2026-12-24T20:57:07.8083261+13:00 · aed33a1 · observation
Final release suite 237 and core example seven passed. Two workers reproduced 12 extension result CSVs and 736 raw confirmation files byte for byte across core, escape, tape, pool. First notebook attempts saved outputs but returned nonzero on Windows shutdown. Setting WindowsSelectorEventLoopPolicy yielded exit 0, seven executed code cells, two figures, validated notebook, atlas check and eight atlas tests passed.

### 2026-12-24T20:57:07.8847448+13:00 · aed33a1 · question
End session. Can the pre-arrival phase histogram predict the success of outward attempts in unedited fields? Separate the sampled depth profile from correlations induced by fixing its counts. Growth causation remains open. Local commits only.
### 2026-12-24T22:49:57.4694635+13:00 · 8aed834 · intent
Test what a depth profile can predict about unedited escapes beyond existing intervention averages. Prior profile outcomes known.
### 2026-12-24T22:49:57.4695118+13:00 · 8aed834 · decision
## Forecasting natural exits from the field · 2026-12-24T22:49:57.4427796+13:00

Prospective extension after the profile comparison. At 8aed834f3eb41232a5c4a270358afdfe6aefef27 listed the 21 index records, using the earlier checks of titles and predicates including the two new finite signatures. rg -il 'RLLLRRLRRRLR|RLRLLLLLLRLR|202612245|profile|phase|depth|escape|shuffle' in notes/pruning-index/entries found NR-20261025-{crawler-window-single-letter,kappa-exposure-classes-exposed-edge}, NR-20261026-wall-vs-memory-no-wall-porous, NR-20261028-wall-vs-memory-bounded-random-fresh-compact, NR-20261205-excursion-linear-scale, NR-20261218-{interior-area-spread,nine-letter-swap,positive-speed-retrieval,record-time,seven-slow-comparisons}, NR-20261224-{depth-shuffle,contour-traffic,fixed-exit-direction,return-transfer-moving,fixed-exit-disk}. Different mutants, walkers, asymptotic objectives or aggregate forecasts. Depth shuffle concerns without-replacement reduction only, not predictive risk. No 202612245 hits in experiment CSV or Markdown. F2 repeated on both rules. Include both previous pool rules, no exclusions or reopening.

Target RLLLRRLRRRLR and comparator RLRLLLLLLRLR. Same 24→40→24 eligibility and late 40 landmarks as pool, same [49152,98304) and [110592,221184) windows, cap 2^29, radius two patch, 4096 square, four workers. Replay prior 701..702 for validation only. Fresh seeds 202612245101..116 each. At each actual late 40 predict 24 before 88 on the unedited trajectory. Original replays must agree exactly. From the field before launch, independently assign every new site a phase with replacement from its exact depth (D), all depths 25..87 (P), or eight-cell bins floor((d−25)/8) (C). Each sampled site then advances normally. Four draws of each forecast per launch. Keep the prior permutation controls. Same cap 2^20, zero unresolved and ≥100 launches in ≥10 boundary trips per window, ≥12 pairs per rule. Record any failures without replacement of starts.

P. Score the probability forecast itself with mean squared error against the factual binary outcome. Estimate the infinite-draw Brier score using two independent halves of the four draws, multiplying their signed errors per launch. Average launches within window then windows within start and starts within rule. Report raw four-draw loss too. Predict focal P minus D loss ≥.005 and positive in ≥12 starts. Predict the improvement survives subtracting each error's own window mean (within-start, within-window gain ≥.002). This retrospective decomposition measures information beyond window means, not a usable forecast with known target means. Report first launch per boundary trip sensitivity. Comparator absolute gain ≤.003.

Q. Predict focal mean absolute error of the paired decline (small minus large) ≤.055 for D and below P. Predict mean D decline within .03 of the without-replacement depth shuffle, and at least .05 greater than P. Coarsening should preserve ≥75% of D minus P decline if a broad profile suffices. Report SD, support, finite simulation uncertainty and simple area-only baseline (previous unedited pool rule means). Before scoring check prior traces, sampling frequencies, same-site persistence and synthetic loss including independent forecast noise. No model trained on the fresh outcomes.

### 2026-12-24T22:51:27.1222675+13:00 · 3c0609a · observation
Fresh release SHA256 8B65AF5C867056C0CACED7039788903CEDB85DAD4B3A0E990AF2904736D1D273. Eight tests passed. The scratch sentinel assigns on first read only. Checked persistence via unchanged natural and uniform phase arms and agreement with all six earlier branches at 9002 sites, 4 starts, no caps. Exact enumeration recovers .25 rather than the .3125 noisy four-draw loss. Freeze sampler and forecast.
### 2026-12-24T22:53:20.7802865+13:00 · 28c5ee5 · observation
32 starts, 68669 launches, no cap. Focal loss gain .01330 ± .02707, 11 positive, centred .00053 and first-only −.00727. Decline MAE .06856 vs prior .06458. C reproduces D, with replacement retains the contrast. Preserve P and Q misses.
### 2026-12-24T22:53:20.7804199+13:00 · 28c5ee5 · decision
## Splitting the profile · 2026-12-24T22:53:20.6927870+13:00

At 28c5ee51257e579ba67796b43eba6a7d657fbe50 repeated rg -il 'RLLLRRLRRRLR|RLRLLLLLLRLR|2026122452|profile|phase|depth|escape|shuffle|current.turn|gradient'. Same 15 matches and decisions as the forecast preflight. Fresh 202612245201..216 after precheck 202612245101..102. Same rules, area windows, gates, site and start weighting, four workers. Prior P failed its positive-start and within tests, Q missed MAE, independent and coarse profiles retained the aggregate effect. Test the mechanism in the randomised fields and try a conservative unedited forecast.

Factor the empirical phase distribution at a site into its probability of an immediate right turn, then its phase conditional on that turn. Sample each component from either the whole annulus or its eight-cell depth bin. P and C are the existing whole and coarse arms. T keeps only the depth dependence of the immediate turn. H keeps only depth dependence conditional on the turn. If a requested class is absent in that bin, fall back to pooled phases of that turn and record the count. Additionally use the local bin distribution only at depths 25..40 (O) or only at 41..87 (I), pooling elsewhere. Bin 33..40 ends exactly at 40. Four independent replays per arm per site. Every new site gets a complete phase, which advances normally. Validate all old branches, toy conditional laws and synthetic scoring before testing.

Let g(X) be the small minus large escape probability of arm X, averaged across starts. Predict focal g(C)−g(P)≥.05. If later instructions carry the signal, expect the midpoint H contribution [(H−P)+(C−T)]/2 ≥70% of this positive change, with H>T on ≥12 pairs. Predict the O contribution [(O−P)+(C−I)]/2 ≥70% if the shallow band is responsible. Report interactions C−T−H+P and C−O−I+P. Expect comparator absolute C−P ≤.03. No inference to unedited phase necessity.

Predict natural escape conservatively by averaging the previous pool rule-window probability and the C forecast 50:50, shrinking exaggerated declines toward the prior. Require focal decline MAE <.055 and below both prior and C, and simulation-corrected loss below both overall. Separately score within-window gain over the prior and report four-draw error. These scores use the same starts as the factor test. No change to earlier verdicts.

### 2026-12-24T22:54:53.4988928+13:00 · b183934 · observation
Two-worker predict replay matched both CSVs including after extending the analysis. Factor build SHA256 910BAAA665F8181DCB5AA2489168463957A91995A35C7546E61C97C2F20F5FB0. Nine release tests, synthetic pure terms and 8526-launch comparison on four previous starts passed. Freeze and proceed.
### 2026-12-24T22:57:19.7553060+13:00 · 788b4eb · surprise
Factor all 32 starts, 68961 launches, no cap or class fallback. Hidden contribution .01536 of .10358 and 0/16 H>T. Outer .09409. Blend passed with .03234 decline MAE and .19717 corrected loss but .20894 raw exceeds prior .19988. These are different forecasts.
### 2026-12-24T22:57:19.7553728+13:00 · 788b4eb · decision
## Shallow turn profile · 2026-12-24T22:57:19.7338697+13:00

After the factor results, at 788b4eb1fe1024cfd7c0aa2643d4200410504da1 plus local NR-20261224-profile-forecast, repeat 'RLLLRRLRRRLR|RLRLLLLLLRLR|2026122453|profile|phase|depth|escape|shuffle|current.turn|gradient|right.turn' under index entries. Same 15 plus that signature, which only covers an uncalibrated site forecast. No hit for 2026122453 in experiment Markdown. No pruning. Earlier factor arms suggest overlapping immediate-turn and outer-band contributions, which need a joint test. Same two rules and all factor setup and support requirements. Train on the 201..216 factor starts only. First two as intervention validation, then fresh seeds 202612245301..316. Four workers.

In the independent-site model compare P with full T, and with T only at 25..40 (S) or only at 41..87 (J), using P elsewhere, four draws each. Predict g(T)−g(P) ≥.04 on focal, S alone retains ≥75% of the positive T effect and S>J on ≥12 paired starts. Compare comparator |T−P| ≤.03. This tests edited trajectories.

Before launching any replay count the fraction of cells currently instructing R in each of 25..32 and 33..40. Use these two fractions and log2(area/49152) in a rule-specific linear probability forecast of natural exit. Compare to log area alone. Fit both by weighted ridge on training starts with unit total weight, equal weight per start and per band, equal launches within band. Standardise by weighted training SD, penalise slopes by .01 times sum of squares added to weighted MSE, leave intercept free. Clip predictions to [0,1]. No replay results or target data for fitting. On focal expect paired decline MAE below .055 and below area alone, and Brier gain ≥.002 overall, positive on ≥12 starts. Predict <.002 absolute within-window gain, given prior poor resolution. Report first-per-trip sensitivity, SD and comparator results. Validate feature counts, previous trace identity, synthetic fits and freeze weights before testing. No further model choice on these test starts.

### 2026-12-24T23:00:39.7203094+13:00 · d697c09 · observation
Fresh target/profile3 build SHA256 2DFDDB169D541687964107AB3FF31F0D5951ED996207310DB684DC3C30904179. Nine example tests passed. jointcheck completed including direct counts, fit traces collected on training starts. No new panel launched.

### 2026-12-24T23:00:52.4861698+13:00 · d697c09 · observation
Synthetic unbalanced fit, clipping and centred loss checks passed. jointcheck matched shared arms and features on 3,624 + 5,310 launches. All 68,961 fit launches agree with factor on the six common arms. All 32 starts eligible. Freeze weights and scoring before 301..316.

### 2026-12-24T23:02:14.5692258+13:00 · 27f3ee1 · observation
joint at 27f3ee1. All 32 supported, 24,972 + 44,597 launches, zero caps or fallback. Focal T minus P .06954, S minus P .05996, S beats J 14/16. Comparator .00164. Natural decline error .03173 vs .05102. Gain .001873 on 14 positive starts fails .002, centred .000653 meets small-gain prediction. First launches .001623 gain. Retain the miss.

### 2026-12-24T23:04:58.2787031+13:00 · a29b7c7 · observation
At a29b7c7 the default cargo test --release --locked -j 2 suite passed 237 tests. Two-worker replay in scratch/predict-replay matched all 160 files per stage for predict, factor, fit and joint plus all eight output tables byte for byte. Executed notebook in a new kernel. The pooled mean error ranking differs from paired MAE. Area alone is closer to the panel mean. Sample SD of paired error reduction .03778 exceeds the .01929 mean. Preserved the three finite misses in the pruning index.

### 2026-12-24T23:05:56.6349419+13:00 · c78e72c · interpretation
Notebook validated, 20 cells with all code executed. Atlas --check and eight tests passed. Updated the homepage and completed the draft. Closed this panel without refitting. Next distinction is whether membership changes or rewrites generate the shallow profile. The observed covariates already encode territory history. No causal or exponent claim for unedited dynamics.

### 2026-12-25T09:20:39.5906470+13:00 · fe985d6 · intent
At fe985d6f4578bf1f72767e2ece804ec29b0c6140 listed and inspected all 24 index titles and predicates. rg -il 'RLLLRRLRRRLR|RLRLLLLLLRLR|202612250|shallow|membership flux|turn fraction|rewrite' notes/pruning-index/entries returned NR-20261224-{contour-traffic,depth-shuffle,fixed-exit-disk,later-phase,profile-forecast,shallow-score}. Those cover specific panels of traffic or disk forecasts, shuffling, conditional phase and escape losses. None covers the history of the same cells at successive depths. No 202612250 match in experiment Markdown or CSV. Run both joint rules, no exclusions or reopening. Repeated uv run --frozen experiments/_lib/lawmod.py RLLLRRLRRRLR RLRLLLLLLRLR --family F2. These additive constraints do not determine which cells enter. Test whether the launch contrast is already present on entry using a fresh paired panel. Validation on joint 301 and 302 only. See registration below in README.

### 2026-12-25T09:23:10.2737714+13:00 · f47f4e3 · observation
Seven release library tests and history property test passed (PROPTEST_RNG_SEED=20261019). Fresh target/turn-history build SHA256 9865C84BCF8513618FDA8D9DD3543898E980A6E022ED6FC724388B020D80AE01. historycheck on previous 301..302 matched joint outcomes, delays, area and both counting pairs at all 8,648 launches, same trip partition and final times. No gaps. Secondary prediction for the focal launch sample, before opening fresh data. A large share of the mean could coexist with rewrites driving all the variation between starts. Use sample covariance of the entry decline and current decline divided by variance of current decline (undefined at zero variance). Entry and net rewrite shares add to one but can lie outside [0,1]. Predict entry share ≥.5 across starts at 25–32. Report leave-one-start-out range. This measures alignment, not explained variance.

### 2026-12-25T09:24:21.5970713+13:00 · 046e70b · observation
history at 046e70b, 24,778 focal and 45,376 comparator launches across 16 supported pairs each, no gaps. Current 25–32 decline .119500 ± .068894 sample SD, entry .122511 ± .076810 on 15 positive starts, depth 1 .001919. First-per-trip and uniform-area agree. Covariance share 1.09189 (deleting one start 1.05218..1.13523), so rewriting damped between-start differences. All criteria passed, comparator .000130. At depth 1 fewer than 1% of focal cells instruct R in either window. Could the initial L run delay the return to R?

### 2026-12-25T09:25:02.6824481+13:00 · cffb1f5 · intent
At cffb1f5c9a78190e33bc2bb2c3fd97e4705a7c1f the same 24 index records are unchanged since title and predicate review. rg -il 'RLLLRRLRRRLR|RLRLLLLLLRLR|2026122502|revisit count|three revisits|turn fraction' notes/pruning-index/entries again found NR-20261224-{contour-traffic,depth-shuffle,fixed-exit-disk,later-phase,profile-forecast,shallow-score}. None tested conditioning entry turns on prior writes. No 2026122502 matches in experiment Markdown or CSV. Include both exact history rules, no pruning or reopening. Same F2 checks as above. Separate how many cells pass three interior writes from which way they turn afterwards on 16 new patches per rule, uniform-area sampling.

### 2026-12-25T09:26:35.4761967+13:00 · dd89ce4 · deviation
Release suite at 046e70b passed 237. At dd89ce4 plus revisit code, fresh release SHA256 265FD26C2ADC3FE1B4EC1F64358C044B7F49789EFBF01DAD6C9F4AB82B3ADED6. History property and synthetic unequal-size decomposition passed. All 624 area snapshots on the four validation starts agree with prior raw counts of members, current R and R at 25. Phase reconstruction checked per cell. On 101..102 validation, revisitcheck initially stopped on the comparator support assertion. All 312 comparator snapshots lacked the <3 group. Zero empty groups on focal. Preserve the support gate unchanged. If support fails, the conditional split and registered verdict are unavailable. Report unconditional ΔR and h descriptively for any complete starts without imputing a missing conditional mean. Added empty counts and changed validation to require complete grid and agreement rather than two supported comparator starts. Freeze before 201..216.

### 2026-12-25T09:27:19.8093789+13:00 · f9c851c · observation
revisit at f9c851c. Focal 16/16 qualify. ΔR .117186 ± .070682 sample SD, mix .112171 ± .069507 (all positive), high −.000119, low .005134. Phase 1 only .48929 and .49330, far below .90. R given ≥3 stays close to 7/12, which is also the rule R fraction. This coincidence does not establish uniform phases. Comparator 0/16 supported with 2,480 of 2,496 snapshots missing one group. Descriptive ΔR .001261 ± .003935. No comparator verdict.

### 2026-12-25T09:33:23.5909073+13:00 · 89f8c3a · observation
At evidence 1e1b982, two workers reproduced all 128 raw files and both CSVs byte for byte. Release suite passed 237 and example property passed separately. Notebook executed and validated with 25 cells. Checked paired plot and covariance share. Repeated after adding figure descriptions. Default HTML renderer omitted alt text, classic template retained all four. Atlas check and eight tests passed. Initial page fixtures failed under Windows encoding and exposed absolute drive paths. UTF-8 and relative asset links at 89f8c3a fixed both publishing tests. No local Ruby or Jekyll build.

### 2026-12-25T09:33:23.7139255+13:00 · 89f8c3a · interpretation
Closed the two panels. History selects current members, so the threshold comparison cannot distinguish less time before depth 25 from fewer visits per unit time. Preserved the phase miss in NR-20261225-phase-one. Updated the research ledger, open question, guide, atlas and blog. No asymptotic or classification claim.

### 2026-12-25T12:21:14.4712002+13:00 · de818dd · intent
At de818dd1d193580089bdfe5ceeb354ad03c3d71e, listed 25 entries, retaining the title and predicate review of the previous 24 and reading NR-20261225-phase-one. rg -il 'RLLLRRLRRRLR|RLRLLLLLLRLR|202612251|third (visit|departure)|time at risk|exposure time|three interior writes' notes/pruning-index/entries returned NR-20261224-{contour-traffic,depth-shuffle,fixed-exit-disk,later-phase,profile-forecast,shallow-score} and NR-20261225-phase-one. None tested elapsed time for interior departures. The last record covers only the 90% phase-1 prediction. No 202612251 hits in experiment CSV or Markdown. Include both exact rules, no pruning or reopening. Repeated uv run --frozen experiments/_lib/lawmod.py RLLLRRLRRRLR RLRLLLLLLRLR --family F2, which does not fix residence times. Measure available time and the first three departures, keep failures, compare equal prefixes. Carry both rules without requiring any failures.

### 2026-12-25T12:23:29.9687452+13:00 · 1ad3484 · observation
At 1ad3484 plus example and script. Seven library tests and the new online crossing property passed. timecheck matched final times, areas, membership and third-write counts on all 624 validation snapshots. Unequal weights, zero time, ties, failures and all-pairs oracle passed. Freeze with release SHA256 6782BDAB533DEC476994E38B07DA513067567E05B885E11C583E42A1215CCC19. No new panel viewed.

### 2026-12-25T12:25:10.4020193+13:00 · f94b62a · observation
At f94b62a all 32 complete. Available time rose 3.281M to 8.510M focal, larger in all 16. Third drop .173438 ± .112885 sample SD, equal steps .474167 ± .068451, equal scaled units .186820 ± .076526. A and scaled attenuation pass, comparator full −.000010. First drop .088126 ± .057195, only 50.8%, so B failed. Extra failures split between zero and one. Perhaps both groups left the boundary with different numbers of writes and converge on the same total.

### 2026-12-25T12:25:45.9193578+13:00 · db31e43 · intent
At db31e438369f33a44d56357983757f75c9e21a59 confirmed 25 unchanged records. rg -il 'RLLLRRLRRRLR|RLRLLLLLLRLR|2026122512|boundary departures|two writes|phase histogram|phase uniformity' notes/pruning-index/entries returned NR-20261224-{contour-traffic,depth-shuffle,fixed-exit-disk,later-phase,profile-forecast,shallow-score} and NR-20261225-phase-one. The last concerns phase at first entry irrespective of later writes. None addresses actual totals or the phase histogram at 25 conditional on prior writes. No experiment Markdown or CSV hit for 2026122512. Include both exact words, no pruning or reopening. Same F2 check. The pending first-contact miss concerns different starts and a different objective. Test whether zero and one interior departures converge at two total departures by 25, and whether R frequency near 7/12 conceals biased phases.

### 2026-12-25T12:27:31.9435940+13:00 · 6c5be23 · observation
At 6c5be23 plus boundary code, release SHA256 DB0FECF1411A6D135CE06ED02495CE2FBF37989C9F35E048D0F9561C5C174B99. History property, synthetic uniform mixture, absent group, and comparison with exposure time traces at 624 snapshots passed. The latter matched zero, one, ≥3 and member counts plus final time. Focal threshold support fixed before new starts. Full release suite on the exposure implementation passed 237 tests.

### 2026-12-25T12:28:49.8078047+13:00 · de00684 · observation
At de00684, boundary 16 complete per rule. Focal total-two rose .24968 to .47711, Δ .22743 ± .11705 sample SD vs .23874 ± .12514 for <3 interior. Positive 16/16. Conditional counts b=2 for i=0 .93353 and .94248. b=1 for i=1 .86166 and .90414 misses small. High-group TV .02332 and .02851 misses large despite right fractions .57977 and .58118. Comparator total-two zero, no supported low groups. Two-worker exposure replay matched all 64 raw files and table.

### 2026-12-25T12:30:20.9554968+13:00 · 6faa6d2 · interpretation
At 6faa6d2 two-worker boundary replay matched all 64 files and the CSV byte for byte. Both versions passed 237 default release tests and the respective example property. Executed the notebook, reviewed the paired plot and rendered the HTML. Reported the two finite misses in NR-20261225-first-contact and NR-20261225-boundary-counts. The lower uniform-area-clock gap remains positive, so the attenuation threshold cannot establish a pure dilution model. No evidence of a permanent limit of two writes.

### 2026-12-25T12:32:12.3551870+13:00 · 6faa6d2 · decision
Closed the two panels on research/third-visit. Updated guide, homepage and blog. Atlas validation, eight atlas tests and two page generation tests passed. Saved classic HTML in scratch for review. The next cohort should start on the second departure rather than conditioning on membership at 25–32. No classification or growth exponent claim.

### 2026-12-25T17:15:00+13:00 · 635c118 · decision
Append a dated clarification to the README for the automated review of merged #54. Recomputed from joint.csv: focal paired MAE reduction .01929 ± .03778 (11/16, t ≈ 2.0); binomial SE of a start's observed decline .0234–.0281, perfect-forecast expected absolute error about .0205; paired T−S .00958 ± .02444 (10/16); start bootstrap of (S−P)/(T−P), 100,000 resamples, seed 20261225, 95% .700–1.031; comparator natural decline .02384. No prediction, threshold or verdict changed. Wall-clock stage durations are not committed; the diamond path oracle runs at width 1. Tightened the profile-forecast and turn-history posts, the core-access verdict sentence, the homepage, the atlas evidence line and the notebook caption.

### 2026-12-26T09:04:54+13:00 · 50d084d · correction
Timestamp note: the entry above (`2026-12-25T17:15:00+13:00`) carried a rounded timestamp; commit `50d084d` was authored at `2026-12-25T17:10:02+13:00`. Following the automated review of #56, committed `scripts/review_54.py` (`--check`) and `results/review_54.csv` to reproduce every clarification statistic from `joint.csv` (including excess RMS error .0595 area vs .0299 counts and the sample-covariance `t_{0.975,15}` delta-method interval .687–1.038), corrected the noise-floor wording across README, blog, homepage and notebook caption, disambiguated the two 16-start panels on the homepage, and added the required `evidence`, `status` and `reason` fields to `NR-20261224-shallow-score.md`.

### 2026-12-27T09:04:17+13:00 · 6d62970 · correction
Addressed the incremental #56 review: replaced the misleading "within about 1 point of the floor" wording with the quadrature excess-RMS summary (about 3 points of non-noise RMS error remain with the counts versus about 6 with area alone) across README, profile-forecast post, homepage and notebook caption, and added a `status == "done"` / `ok == 1` guard in `scripts/review_54.py`.

### 2026-12-28T06:10:07+13:00 · 635c118 · intent
Follow cells from departure two. Does the ant fail to reach the two neighbours from which it can turn into a waiting cell, or does it get there and turn away? Keep the unfinished waits. Initial orientation and parity checked in reference.rs and the previous F2 output for both words. No new trajectories yet.

### 2026-12-28T06:11:00+13:00 · 635c118 · decision
At 635c1182387e1b2f95c8b9ebbdae8721e030f8c1 reviewed the 31 pruning titles and predicates and searched `rg -il 'RLLLRRLRRRLR|RLRLLLLLLRLR|2026122801|third visit|third write|eligible neighbou?r|opportunit' notes/pruning-index/entries`. Hits NR-20261224-{contour-traffic,depth-shuffle,fixed-exit-disk,later-phase,profile-forecast,shallow-score} concern other seeds and passage or replay objectives. NR-20261225-{boundary-counts,first-contact,phase-one} use retrospective membership and different seeds, with no opportunity counts. No 2026122801 match in experiment Markdown or CSV. Run both literal words, no exclusions or reopening. F2 checked with `uv run --frozen experiments/_lib/lawmod.py RLLLRRLRRRLR RLRLLLLLLRLR --family F2`.
Use fixed time to separate opportunity and choice, with a depth sensitivity retaining unresolved waits. Register before building the sampler.

### 2026-12-28T06:13:42+13:00 · 0fc4fb0 · observation
F2 repeated, consistent with the geometric parity argument. Release sampler SHA256 E563A36315D100EECF8D58D321B611F03B2E159F303CF831E223A7AE63BAD5FD. With PROPTEST_RNG_SEED=20261228 both tests passed, including 32 sparse reference paths, diamond checks and synthetic deadline ties. Spec checked against registration, no changes.

### 2026-12-28T06:14:26+13:00 · dfc494d · observation
Started 06:14:01 NZDT clean, panel exit 0 at 06:14:14, all 32 complete, SHA256 7D0BED57A4653C26CE03C132A57147DDE8858A49499EEFD34E23D390BC89C186. Polars display failed on cp1252 before scores, unchanged scorer succeeded after setting PYTHONUTF8=1. Focal long wait increased 43.79755 ± 6.25808 points, with only 0.45241 ± 0.23378 from repeated misses (1.03% of mean change, prediction failed). Exactly one miss contributed 41.51237 ± 6.04318. Comparator .28009% still waiting in large. Depth 25 has 15.90% pending in focal large, so keep that conditional. Short clock already has many waiting with one miss. Did the same cells wait through both deadlines?

### 2026-12-28T06:15:00+13:00 · e70ec40 · intent
At e70ec40304c889a8993685da121993135492eacb repeated the initial pruning query adding `|adjacent visits`, same nine matches NR-20261224-{contour-traffic,depth-shuffle,fixed-exit-disk,later-phase,profile-forecast,shallow-score} and NR-20261225-{boundary-counts,first-contact,phase-one}. Same predicates, no joint timing test. Include all prior starts for deliberate replay and a new observable, no exclusions or reopening. The failed repeated-miss prediction at dfc494d is already decided.

Follow-up after seeing marginal counts. On each rule and band count cells still waiting with exactly one miss at **both** 2^20 and 2^23. By monotonicity these have no eligible approaches in between. Check the two other neighbours too. Count departures from any adjacent square in moves 2^20+1 through 2^23 after enrolment. Predict on focal large ≥80% of the long one-miss group are in both, and ≥75% of that intersection have zero adjacent departures during the gap. Require ≥100 intersection cells per start and ≥12 of 16 qualifying starts for those predictions. Also report median first miss delay in the intersection, and fraction of short one-miss cells returned by long. Equal starts, between-start SD. Comparator counts descriptive if sparse. Use two workers, compare the old columns byte for byte and check adjacency against direct traces first. Same trajectories, no independent replication.

### 2026-12-28T06:16:38+13:00 · aac347e · observation
Fresh build SHA256 AF543E3B3B76AFB7CA12AE283E393E9661FD1472BFA8F6FF847A74EFEEBADFD3 passed the synthetic check and 32 replay cases with adjacent departures checked directly at shorter test lags 8 to 128. Scorer prints ASCII status tuples. Repeat both rules with the same starts and two workers.

### 2026-12-28T06:17:51+13:00 · 8b0e1f9 · observation
Clean two-worker replay launched 06:16:56, exit 0 at 06:17:33 NZDT. All old cells matched the LF CSV. New adjacent.csv SHA256 561203385D020E95D24489DC909C2F1CAD71AC4B87B7F5EFA68B49152C29B300. Large focal intersection 953161 cells, per-start mean 93.43 ± 2.13% of long one-miss cells. Quiet 91.73 ± 2.50% of intersection, both predictions passed. Comparator only 285 in large intersection, none of its starts pass support. Of short one-miss cells 76.80 ± 6.18% returned by long in small versus 30.59 ± 4.36% in large. Median miss delay in large intersection was three moves for all 16 starts. This selects on future absence and cannot tell us whether the earliest possible miss predicts it.

### 2026-12-28T06:20:12+13:00 · fcd3d90 · interpretation
Executed the notebook against committed tables, inspected the plot and checked the single-miss share 0.947824. Full locked CPU release suite passed 237 tests. The all-neighbour count supports a long local absence among the selected cells. The median lag fits a three-sided unit square with a final turn away. It would be circular to infer predictive power without also keeping early misses followed by prompt returns. Record the failed primary attribution in NR-20261228-repeated-misses.

### 2026-12-28T06:22:35+13:00 · f6c81a0 · decision
Atlas validation, eight atlas tests and two experiment page tests passed with uv run --frozen --offline --group blog and blog/scripts/{atlas.py --check,test_atlas.py,test_experiments.py}. Rendered the executed notebook to scratch/notebook.html with jupyter nbconvert --to html --template classic under the same group. Updated homepage and post. Leave the early-miss forecast open. No classification, growth fit, independent confirmation of the joint follow-up or publication.

### 2026-12-28T06:28:54+13:00 · a628b31 · intent
Test a prospective forecast on fresh starts. Count every earliest miss, including prompt subsequent returns. Compare with cells still waiting at the same lag that had no opportunity. Investigate whether the turn adds information beyond when and where a square was last visited. No new trajectories yet.

### 2026-12-28T06:29:35+13:00 · a628b31 · decision
At a628b313eea696e5ecb08ff607bf95347fb4bcb2 listed all 32 pruning records, reviewed predicates and searched `rg -il 'RLLLRRLRRRLR|RLRLLLLLLRLR|202612280[23]|RRL or LLR|early miss|third visit|three.sided|opportunit|forecast' notes/pruning-index/entries`. NR-20261218-interior-area-spread tests area adjustment on other words. NR-20261224-{contour-traffic,depth-shuffle,fixed-exit-disk,later-phase,profile-forecast,shallow-score} concern passage clocks or edited exit forecasts. NR-20261225-{boundary-counts,first-contact,phase-one} select later strip members. NR-20261228-repeated-misses rejects an attribution threshold on the training panel only. No 202612280[23] match in experiment Markdown/CSV. Keep all prior cases for training and replay checks, no exclusions or reopening, no retest of the failed threshold. Same two literal rules and earlier F2 parity check.
Use a lag-three comparison with a separate distance-two control. Freeze forecast strata and cutoffs before replaying training starts. Compare all held-out second departures still waiting at lag three.

### 2026-12-28T06:32:20+13:00 · bc065d8 · observation
Fresh build SHA256 2D27137079FC72800424817E92BB3938E8734F29BF641D38630106EB1A1B726B. Both release tests passed including 32 reference paths with turns from successive displacements and strata from direct visit histories. Synthetic score check gave 0.25 baseline, 0.0625 split, 0.25 for both under the null. No new fit of a growth statistic. Training and test seeds match registration.

### 2026-12-28T06:32:51+13:00 · d9ca91b · observation
Clean training run began at 06:32:33 NZDT, both stages exit 0. Matched all 64 start-band enrolments, steps, areas, waiting and one-miss counts at both deadlines. Frozen turn_weights.csv SHA256 E6A308B94FB863991F0579461310FA7B14CB0A1E35ECAB91C329AE0E0E3A1002. No test trajectories run.

### 2026-12-28T06:33:30+13:00 · 73ddbb3 · observation
Clean fresh run started 06:33:10 NZDT, sampler and analysis exit 0, turn_test.csv SHA256 F9C6A7669A4C38F075E8640A5BEB076EC366732B2643E108894BD1866864C3B6. All 32 starts complete. Large focal H 65.622%, D+F 64.978%, D 65.844%. P1 and P2 missed (0.644 ± 0.688, −0.222 ± 0.532 points), yet P3 passed (Brier gain .004144 ± .001182, 16 wins). Full gain .008086 ± .002042. Among 11737 LLR and 4388 RLR in this band, no long waits. Both end LR. RRL, the much more common miss, has 66.59% waiting. The suffix contrast is exploratory.

### 2026-12-28T06:34:00+13:00 · 1b10bb2 · intent
At 1b10bb20a0a1ad40f603835aeafb0c881ef57945 same 32 predicates, `rg -il 'RLLLRRLRRRLR|RLRLLLLLLRLR|2026122803|third visit|opportunit|LR suffix|three.turn|turn forecast' notes/pruning-index/entries`. NR-20261224-{contour-traffic,depth-shuffle,fixed-exit-disk,later-phase,profile-forecast,shallow-score} cover other passages and replay forecasts. NR-20261225-{boundary-counts,first-contact,phase-one} concern retrospective cohorts. NR-20261228-repeated-misses covers other seeds and an attribution threshold. No test of this suffix. Keep both rules with 202612280301..316 (no prior experiment Markdown or CSV matches at a628b31), no reopening or exclusion. Retain 101..116 for training. No refit on the discovery panel 201..216.

Use the exact same settings, strata, support, deadline, scoring and gates as the forecast above. On fresh large RLLLRRLRRRLR starts predict S1 **zero** cells still waiting at 2^23 after LLR or RLR, with at least 100 cells of each per start, all 16 starts required for a pass. Report exceptions and largest observed third-arrival lag by triple for completed waits. Pooled LR is the union of those two triples. S2 predict a split by LR suffix alone on top of baseline, same smoothing as P3, recovers ≥50% of positive mean full-triple Brier gain (ratio of mean gains). Decompose the actual full and H gains into unconditional contributions from LR and other cells, no attribution by editing. Also report RRL versus LLR, short lags and comparator. Control for forecasts that just call everything a long wait by keeping all still waiting at three. The suffix was chosen after the first test, so only the fresh starts test S1 and S2. No universal implication follows even with zero exceptions.

### 2026-12-28T06:36:03+13:00 · 0bc699c · observation
Original release suite passed 237 tests. Both updated example tests passed. Fresh build SHA256 701678AF1D1E1B1997A3AF8162E1E64A96CD79B65D1AA5F17F730DAE99A19109. Suffix scoring reproduced the earlier training checks and all original weights. Known two-group mixture gave suffix loss .0625 and .09375 full gain contribution from LR. Suffix weights trained only on 101..116, SHA256 878DC9F195F67C65D678A8A678BEC322C221289FBD99D56EEA1C35984E5CF417 before the new starts.

### 2026-12-28T06:36:56+13:00 · 81382b1 · surprise
Clean starts launched at 06:36:24 NZDT, exit 0 with score at 06:36:43. SHA256 41F4BC2381CBF0E04EA8746818B5DB4B4DEC9717CBA1AB26E52918233177F5C9. All 32 complete. Large focal S1 false by two cells. One of 11760 LLR (seed 202612280314), one of 4556 RLR (202612280307). Minimum per start 428 and 218. S2 narrowly failed, .00371509 / .00745755 = .498165. Full-model gains directly on LR cells .00384634, on other cells .00361121. H gain .00376243. Suffix alone differs from assigning full-model gains to those cells. Verify both rare waits directly and see when they end.

### 2026-12-28T06:37:16+13:00 · c4ef29e · intent
At c4ef29e9dcc6c26464ee75b6e93dce0e60fe9fb8 same 32 predicates, `rg -il 'RLLLRRLRRRLR|202612280307|202612280314|third arrival|LR suffix|opportunit' notes/pruning-index/entries` found NR-20261224-{contour-traffic,depth-shuffle,fixed-exit-disk,later-phase,profile-forecast,shallow-score} and NR-20261225-{boundary-counts,first-contact,phase-one}, all on other starts. NR-20261228-repeated-misses concerns attribution on the training panel. No exclusion or reopening. Replay both exceptional RLLLRRLRRRLR starts (202612280307, 314), selected on outcome. Use reference::Ant with identical initial patches and no finite edge. Require exact agreement for all large-band LLR and RLR totals and the unique overdue cell per start. Record coordinates, first arrival, second departure, turn sequence, eligible neighbour departures (misses) through 2^23 and third arrival. Predict both will return within 2^25 moves of departure two. If either is still absent retain as censored. One serial CPU job. Only a witness check and selected extension.

### 2026-12-28T06:39:38+13:00 · 7e180d5 · observation
Full release suite for suffix stage passed 237 tests. Built the separate reference replay on 7e180d5 (fresh target, SHA256 9335574974E6DC7EF7B01FB380203BFA285D19E6D061CFC4DAFEA21AF83E525A), ran 06:39:08–37 NZDT, exit 0. Both starts reproduced the exact counts and unique overdue square. RLR (−161,170) had no eligible opportunity in 2^23 moves and returned after 8401919. LLR (−244,67) missed at 3 and 3191459 before returning after 8475123. Both returns precede even the original trajectories’ stop times, so extending the per-cell clock sufficed. Selected cases, no new cutoff proposed.

### 2026-12-28T06:41:52+13:00 · 3af780c · interpretation
Executed the notebook with both forecast tables and both witnesses. Inspected the paired plot and verified the conditional and marginal contrasts. The two ways of missing behave very differently. The conditional score gains on LR and other cells are both positive in mean. The two exceptions defeat the zero prediction, and the threshold on the ratio of gains narrowly missed. Registered NR-20261228-early-miss and NR-20261228-lr-deadline, scoped to the respective panels. Leave the phase or growth-stage explanation open.

### 2026-12-28T06:42:58+13:00 · a35f31c · decision
Restored a single trailing newline in both scorers, reran them against the frozen outputs. Both matched. Atlas validation, eight atlas tests and two page tests passed with uv run --frozen --offline --group blog blog/scripts/{atlas.py --check,test_atlas.py,test_experiments.py}. Rendered the executed notebook with jupyter nbconvert --to html --template classic under the same group and verified the forecast section. Updated the post and homepage locally. No external publication or growth claim.

### 2026-12-28T08:07:46+13:00 · 2551909 · intent
Can colours already on the board immediately before the L of LLR or RLR forecast the third arrival? Need both a within-triple test and an actual advance forecast, with no future path encoded by the choice of cells. Retain early returns. The long deadline had only two overdue focal LR cells on the last fresh panel, so distinguish earlier discrimination from that rare tail. No measurements yet.

### 2026-12-28T08:08:44+13:00 · 2551909 · decision
At 2551909893eb0edc783298221099f1ff1b5857ad inspected all 34 pruning titles and predicates and searched `rg -il 'RLLLRRLRRRLR|RLRLLLLLLRLR|2026122804|neighbou?ring colou?r|LR suffix|third arrival|local colou?r|forecast' notes/pruning-index/entries`. NR-20261022-additive-laws-order-blind covers lengths 2..8, NR-20261218-interior-area-spread another panel. NR-20261224-{contour-traffic,depth-shuffle,fixed-exit-disk,later-phase,profile-forecast,shallow-score} concern passages and exit forecasts, NR-20261225-{boundary-counts,first-contact,phase-one} retrospective strips. NR-20261228-{early-miss,lr-deadline,repeated-misses} address other turn contrasts and deadlines. Reuse previous starts only as training and a replay check. No 2026122804 hits in experiment Markdown or CSV. No exclusions or reopening. Same words and F2 parity check as above.
Freeze forecasts before testing 401..416. Use a shorter primary clock with enough late arrivals, distinguish visited support, two driving phases, surrounding turn choices, colour composition and spatial arrangement.

### 2026-12-28T08:11:51+13:00 · b55fd8d · observation
Fixed syntax of an open-ended match range in the test fixture before execution. PROPTEST_RNG_SEED=20261228, 32 sparse oracle trajectories passed, checking selected positions, heading-relative patches, LR membership, area, age, third arrival and visited flags. Fresh release SHA256 4504C16FCC949C94A0ACFED616BC76265589119C5A198C0FC2E941CFED8730C3. Locked sklearn 1.9.1, numpy 2.5.4 and polars 2.0.0. Registered rule, seed and deadline checks unchanged.

### 2026-12-28T08:13:19+13:00 · 01d51a2 · observation
Training launched clean 08:12:04, exit 0 at 08:12:19 NZDT. Reproduced old counts, end times and areas on all 48 training starts, all 192 triple-band rows, including both historical LR exceptions. Known predictions and planted signal checks passed. Manifest SHA256 24D13C7645CA035A167EE16F25BDEB599DED6640676D61782EE9308AF1B82E79. Large focal 32441 cases and 3232 late by 2^20. Skip comparator small at 2^20 (55 late in sampled training), all other fits supported. Additional descriptive comparisons before the test run, after seeing training counts and no test fields. Keep the primary models and gates fixed. For the large focal band alone, compare B plus the colour one forward and one left of the ant (the next landing after LR), B plus the seven surrounding colours in the centred 3×3 excluding the two drivers, and B plus just the outer 16. Identical fit and scoring. If C improves, does one next read explain the difference? No tuning or extra pass criteria. Same panel, objective and index matches as before, no new exclusions.

### 2026-12-28T08:14:06+13:00 · b6f6e93 · decision
Local training checks FE9825199179841C9900DBB61976873262B360CCCA6EA7DE1F6A03E066D3C2AD. Include the landing (forward one, left one), remaining inner field jointly with landing, and disjoint outer ring. Rechecked 401..416 on both words, four workers, no substitutions. Run the registered holdout.

### 2026-12-28T08:15:25+13:00 · 36acf19 · observation
Clean holdout launched 08:14:21 NZDT, all 32 complete (08:14:32). Primary scores exit 0 08:15:08 SHA256 0368709AC5CCB7DB889728B66BB033D88F29C5CB53ABB2D71535040E05DC1D28, local exit 0 08:15:24 SHA256 87ED6D55A2E002165FEBBBAC65813EACFD9FD840C744EEEAEC7BA669E73DDA0E. Training checksums matched on refit. Large focal n=15331, late=1477. C improves B on 16/16 but .00178305 ± .00078204 misses .002. C improves Q .00119081 ± .00068475 on all 16, passes .001. T within .00005805 ± .00044992 of C. Large focal short gain .01824672 ± .00223996. Landing / inner / ring losses .083043 / .082434 / .082548 compared with C .081993. Is the model simply reading a short forced return?

### 2026-12-28T08:15:59+13:00 · 657ce21 · intent
At 657ce211e28c5bbf8567c53fb8b5bed4ff5145d4 checked the same 34 predicates and searched `rg -il 'RLLLRRLRRRLR|2026122804|local replay|forced return|third arrival|neighbou?ring colou?r' notes/pruning-index/entries`. NR-20261022-additive-laws-order-blind is for shorter words. NR-20261224-{contour-traffic,depth-shuffle,fixed-exit-disk,later-phase,profile-forecast,shallow-score} use other passage designs. NR-20261225-{boundary-counts,first-contact,phase-one} and NR-20261228-{early-miss,lr-deadline,repeated-misses} concern previous cohorts and scores. Reanalyse all 16 focal large starts 401..416, original training and frozen B and C only, no exclusion or reopening.

Post hoc diagnostic after seeing gains. Replay each snapshot using only its 25 colours until third arrival, first exit or lag 64 from second departure, whichever comes first. Assert exact return time if reached, and no earlier return through the visible path otherwise. Compare each full-panel loss with the saved score. Predict >50% of the **unconditional** mean B minus C gain at 2^20 comes from cells that left the patch before returning by the local cutoff. Also split by whether the actual return occurred within 64 anywhere. Report contributions for both clocks, sample SD and fractions. No retraining on these cases. Conditional exclusions describe where the forecast worked, not a new prospective forecast.

### 2026-12-28T08:17:12+13:00 · 2adf9a0 · observation
Local replay 08:16:34–50 NZDT, exit 0, SHA256 3115D8BBAA319171377B6CED998AEA0703D3EF4CD28A236F290E9A8275BD41D6. Training digests and every start's original B and C losses reproduced. Of 15331 cases 2282 returned inside, 13049 exited first, none undecided at lag 64. At 2^20 exits contributed .00102292 ± .00075527 (57.37% of overall gain), passing the diagnostic, compared with 39.90% at 2^16. Cases waiting beyond 64 supplied 59.16% at 2^20. At 2^23 all large focal LR cases had returned. This is finite and consistent with earlier rare exceptions. Full locked release suite passed 237 tests.

### 2026-12-28T08:19:55+13:00 · 7c270b6 · interpretation
Executed the notebook against the committed inputs and inspected the plot. The bottom/top quintile split exists already with B (2.53% vs 18.90%) and widens for C (1.25% vs 20.45%). Paired score gains on the same cells are the appropriate comparison. The early-clock signal is stronger. Counts discard useful position information, and the positioned immediate instructions nearly matched full colours here. Recorded P1's finite threshold miss in NR-20261228-colour-gain. No evidence that individual colour changes cause the delay.

### 2026-12-28T08:20:53+13:00 · 5158380 · decision
Atlas validation, eight atlas tests and two page generator tests passed via uv run --frozen --offline --group blog and blog/scripts/{atlas.py --check,test_atlas.py,test_experiments.py}. Rendered with jupyter nbconvert --to html --template classic under the same group. Verified the pre-L section and copied the final embedded notebook plot unchanged into scratch/pre-lr-forecast.png. Updated the local post and homepage. Next question concerns what the exit position and direction predict. No publication or causal claim.

### 2026-12-29T06:35:24+13:00 · 5c7e912 · intent
Does the first exit from the pre-L 5×5 field explain the later return forecast? Separate the ability to decide a local return from prediction among actual exits. Compare the heading alone, exact exit and the residual contribution of colours on fresh starts. No measurement yet.

### 2026-12-29T06:36:17+13:00 · 5c7e912 · decision
At 5c7e9129488005e71b1f53590cfda8cc24f2a8c7 listed the 35 pruning records and checked titles and predicates. Searched `rg -il 'RLLLRRLRRRLR|RLRLLLLLLRLR|2026122901|exit position|exit heading|third arrival|LR suffix|local replay|forecast' notes/pruning-index/entries`. NR-20261218-interior-area-spread is another panel. NR-20261224-{contour-traffic,depth-shuffle,fixed-exit-disk,later-phase,profile-forecast,shallow-score} concern depth passages and exit forecasts. NR-20261225-{boundary-counts,first-contact,phase-one} select later strip members. NR-20261228-{early-miss,lr-deadline,repeated-misses,colour-gain} concern other cohorts or the earlier marginal forecasts. No comparison on first exits of the pre-L picture. No 2026122901 hit in experiment Markdown or CSV. Run both literal rules, no pruning or reopening. Prior F2 parity checks apply.
Separate original gains restricted to exits, refits among exits, and refits among waits surviving 64. Frozen comparisons, seeds and gates in README before measurement.

### 2026-12-29T06:38:46+13:00 · db5972d · observation
Added direct stops and compared against reference paths in the snapshots property test. Release example test passed (seed 20261229), fresh release executable SHA256 6dfe6c172d1571eba2401a38727fdc907b5655dcee67ea7ca05d8d3483626aa1. Next validate on the previous focal panel.

### 2026-12-29T06:39:50+13:00 · 1a09108 · observation
Completed exit-check for the earlier starts. Require exact match on their input rows, lags and per-start counts and compare every replay with the actual path before fitting.

### 2026-12-29T06:42:02+13:00 · 1a09108 · observation
Known losses and planted signal passed. All 15,331 old focal rows and all direct stops agreed, including 2,282 hits, 13,049 exits, zero pending. Original training predictions matched. Focal exits 27,681 of 32,441 with 24,473 waiting at 64. Comparator exits 5,471 of 5,713. All outcomes supported. Freeze the training digests and score on 202612290101..116.

### 2026-12-29T06:42:30+13:00 · 3b9222e · observation
exit-fresh finished for both rules. Found 32 completion files. Scoring will recheck the manifest before comparing with the new paths.

### 2026-12-29T06:42:34+13:00 · 3b9222e · observation
Locked release suite finished successfully, 237 passed, two test threads and two Rayon workers.

### 2026-12-29T06:43:16+13:00 · 3b9222e · observation
Refit digests matched and all direct paths agreed. All 16 starts per rule supported. Focal 13,891 exits, 1,636 waits at 2^20. B−C .00105350 (SD .00074701, 16 wins), B−E .00004282 (.00023203, 8), E−CE .00112413 (.00082411, 15), H−E .00000628 (.00019073, 9). All three predictions failed. Among 12,301 lag-64 survivors B−E was negative on average. Shorter horizon and comparator show somewhat larger exit gains, still well below the respective colour gains.

### 2026-12-29T06:43:41+13:00 · e7dd234 · decision
Pruning index unchanged from 5c7e912 through 3b9222e. Searched `rg -il 'RLLLRRLRRRLR|2026122901|within.tile|within.exit|third arrival|paired forecast|exit heading|LR suffix' notes/pruning-index/entries`. Same NR-20261224, NR-20261225 and NR-20261228 IDs listed above, no within-exit comparison. Run the diagnostic, no reopening.

This is exploratory, prompted by the scores at e7dd234. On the same focal starts at 2^20, decompose the E−CE difference within each start into variation within groups and differences between group means. Group by exact tile and LLR/RLR, then also by exit lag. Repeat among lag-64 survivors. For each model average squared deviations of forecast errors from their group means, weighting events equally within a start. The remainder is mean squared group error. A forecast advantage purely between groups vanishes in the within component. Expect positive mean within-group savings even at fixed exit lag. No new parameter fits or deployable use of group outcomes.

### 2026-12-29T06:44:32+13:00 · cebc851 · observation
Known within-only and between-only errors passed, as did training hashes and every test loss identity. Within triple and tile .001115 ± .000822 (14/16), additionally matching lag .000950 ± .000774 (14/16). On lag-64 survivors .000782 ± .000777 (13/16), then .000639 ± .000700 (13/16). Exploratory, same starts.

### 2026-12-29T06:46:03+13:00 · 9d72a57 · observation
Executed notebook from committed CSVs, validated group identities and inspected the two deadline plots. Record NR-20261229-lr-crossing for this panel only. Keep the short-horizon association and the question of the first outside interval open.

### 2026-12-29T06:47:48+13:00 · 4dce4bd · decision
Atlas check, eight atlas tests and two experiment tests passed. Notebook rendered to HTML. Close this comparison with weak recovery at the later deadline and a small earlier benefit. The next question is time to first re-entry, separating travel outside from any further reads inside. No new re-entry measurement here.

### 2026-12-29T06:50:20+13:00 · ac0e793 · intent
At ac0e793eb72fad78e5466a62dc701c7cac802387 listed 36 records and checked titles and membership. Searched `rg -il 'RLLLRRLRRRLR|RLRLLLLLLRLR|2026122902|re-entry|reentry|third arrival|LR suffix|local replay|forecast' notes/pruning-index/entries`. NR-20261218-interior-area-spread uses another panel. NR-20261224-{contour-traffic,depth-shuffle,fixed-exit-disk,later-phase,profile-forecast,shallow-score} address depth passages, NR-20261225-{boundary-counts,first-contact,phase-one} address strip members, NR-20261228-{colour-gain,early-miss,lr-deadline,repeated-misses} and NR-20261229-lr-crossing address third visits. None tests first re-entry into the snapshot. No 2026122902 in experiment Markdown or CSV. Run both words, no skips or reopening. Same F2 checks as above.
Time the first uninterrupted outside excursion. Predict ≥.001 mean Brier gain across eight deadlines and a positive 2^16 gain, each winning ≥75% of starts. The edge landing ends the clock. Check overlapping patches against full paths.

### 2026-12-29T06:52:28+13:00 · b572382 · observation
The release example snapshot property passed against the sparse ant and a literal first-inside scan (32 cases). Fresh release hash 86D2995BFE863BC8AE435CCC6B6C4154DB04A9233A2FD095004B1261AA9D7993. Collect the old training events with an outside time clipped at 2^20+1.

### 2026-12-29T06:53:03+13:00 · 4b1d3ae · observation
All 48 training starts completed. Old training data available for comparison.

### 2026-12-29T06:53:36+13:00 · 4b1d3ae · observation
Analytic and planted controls passed. Exact rows and replay stops agreed. All eight fits supported on 27,681 focal exits. On 5,471 comparator exits only 68, 37 and 16 survived past powers 12, 16 and 20. Withhold those scores and the eight-horizon comparator average. Freeze hashes before collecting the fresh sample.

### 2026-12-29T06:54:05+13:00 · bced97b · observation
The fresh sampler finished. Compare the refit hashes and test replay stops, then read the paired scores.

### 2026-12-29T06:54:13+13:00 · bced97b · observation
Locked CPU release suite passed 237 tests with seed 20261229 and two workers.

### 2026-12-29T06:54:39+13:00 · bced97b · observation
Refit digests and all replay stops matched. 13,448 focal exits, 5,499 comparator, 16 starts each, all supported by test counts. Focal eight-deadline gain .00560865 ± .00104692 (16 wins), within .00503731 ± .00099940 (16), at 65,536 .00125263 ± .00066797 (15), both predictions passed. Comparator gains negative for 16, 64, 256 and unsupported later. The first two deadlines contribute heavily. Only 174/1,481 focal target waits at 2^20 were still on their first outside trip.

### 2026-12-29T06:55:00+13:00 · 29743c3 · decision
After seeing the main scores (29743c30a6101fa013501226b1604489cc0f77f5), searched `rg -il 'RLLLRRLRRRLR|re-entry|outside at|survivor forecast|2026122902' notes/pruning-index/entries`. Same NR-20261224, NR-20261225, NR-20261228 and NR-20261229 IDs as in the re-entry registration. No outside survival landmark. Run without reopening. Refit ED and CED on the same focal training starts restricted to first trips still outside at 2 and separately 64. Reuse the same test starts restricted likewise. Compare Brier loss at 65,536 and 1,048,576 moves from exit, same gates and settings. Expect a smaller but positive gain at 65,536 after conditioning at 64. This asks if the early decisions account for the association. It is exploratory and selection changes the outcome prevalence.

### 2026-12-29T06:55:38+13:00 · b9880d1 · observation
Conditional counts matched both horizons per start, all groups supported. After 2 moves, 65,536 gain .001350 ± .001211 (14/16). After 64, .001721 ± .003051 (11/16). The latter mean rose despite fewer wins, contrary to the expected decrease. Different prevalence and few events limit interpretation, especially at a million. Retain as exploratory. Primary predictions passed. Comparator mixed with no registered rejection criterion. No exclusion.

### 2026-12-29T06:56:43+13:00 · f82b430 · observation
Executed the notebook, checked the two clocks, paired losses and conditional denominators, and inspected the plot. A return to the perimeter can substantially precede a visit to the target.

### 2026-12-29T06:57:50+13:00 · ff3f7c1 · decision
Atlas validation, eight atlas tests, two experiment tests and HTML conversion passed. Retain the evidence of predictive information before any interior reread. The outside turns and later passages through the patch remain open.
