# Replica depth and a same-territory random-walk interior

## Registration — 2026-10-25T19:18:47+13:00

Base `5a96cad9592811d810777a1e944b5a950b820e30`, main; timestamp read with date in WSL.
This is Stage 1 of the new sequence, distinct from the preceding excursion-transit study.
No new statistics or simulations have run. Statistical-physics advisor consulted before design.
Question: does shuffling shorten conditional excursion times by amplitude or exponent, and are ant
times longer or shorter than SRW on the SAME territory and departure state? No preferred outcome is
known. Compact exploration remains possible; Kac/renewal accounting is not mechanism evidence.

### Confounds and provenance corrections

Original scratch/confirm .done markers and run_confirm.sh specify cap=2^20, K16 per stratum, gap64,
eight replicas, board4096, area bands32768,131072, radii0,1,2,4,8,16,32,64,128,256. The preceding
analysis's cap2^22/K48 diagnostics are wrong. Verify all old raw input hashes before cohort use.
Shuffle RNG uses radius INDEX: r0,8,32 must retain indices0,4,6. BFS depth is uncapped u32; only
shuffle classes saturate at64. Overflow departures remain in hist but are never sampled.
Their small count cannot bound their missing time. First-K/gap is deterministic, so N_s/n_s are
poststratification weights requiring exchangeability, not design-unbiased Horvitz–Thompson weights.
Family intervals do not remove selection bias. Censor fractions do not bound missing mean time.
Conditioning on intervention depth is descriptive, not a causal effect at fixed baseline depth.

## Frozen cohort and instrument

Only results/dev_specs.txt (byte-copy of original confirmation list): 36 rules, 12 six-letter-prefix
families, existing seeds202610208001-2, both original bands. No fresh seeds/families, no rotor runs.
New example replica_depth_sampler preserves original dep/hist bytes and first15 rep columns for
r0,8,32; new metrics go in a sidecar. Same sampling and shuffle draws. Record duration, max BFS depth,
distinct INTERIOR cells, censor flag and displacement for baseline, each shuffle, eight SRWs.
Distinct sites include the initial position and the final interior landing on a capped path; exclude
the boundary exit cell. SRW stops at first boundary entry, same cap and departure cell as baseline.
Independent SRW seed: 2026102501 XOR spec_hash XOR (band<<56) XOR (dep<<40) XOR replica*0x9E3779B9.
Thread-independent keyed outputs, per-spec done markers, no overwriting old results.

### Estimation

Fit weighted bin means log2(T) against log2(h/16), each condition's OWN h, uncensored episodes in
4<=h<=2L, L=area/perim, edges[4,8,16,32,64,128,256,512]. c16=2^intercept is conditional GEOMETRIC
time at h16, not arithmetic E[T|h]. Weights N_s/n_s; divide by8 for replica rows. Baseline strata
always determine weights, including for SRW and shuffles. Contrasts use common bins with >=30
distinct ORIGINAL departure IDs per condition, >=3 bins spanning >=2 octaves, >=8 families overall.
Replica count cannot create support. Pair all conditions in a 2000-resample family bootstrap,
seed2026102502; percentile95% intervals; require >=1900 valid fits for a verdict. Report both bands
and pooled (primary), bin support, and sensitivity h<=L and h>=8. Flag any sensitivity verdict change.

Report observed restricted-time shares h<4, [4,L/2], (L/2,L], (L,2L], >2L, h>=512, censored, and
inside actual fitted bins for every condition. Full-time-budget interpretation requires >=90% in
fitted support in both contrasted conditions. Missing overflow time is still unbounded. Complete-case
fits with capping are not uncensored laws.

Theta: weighted survival at4,8,16,32,64,128,256, restricting denominator to runs with2L>=threshold;
>=30 distinct departures above threshold. Depths beyond2L still count in survival. Fit minus slope
log2 survival versus log2 threshold. Report ant interval, ant-disc contrast jointly resampling
independent disc batches and ant families, and paired ant-SRW contrast. Censored depth is a lower
bound. Disc geometry/start distribution remains a confound; same-territory SRW controls it.

### Predictions and decisions (95% intervals)

| Hypothesis | Rule |
|---|---|
| Amplitude shortening, primary r0 | Delta nu interval entirely inside[-0.2,0.2] AND c16_r0/c16_base upper<=0.8. |
| Exponent change | Delta nu interval entirely below-0.2 or above+0.2; amplitude may also change. |
| Unresolved | All other cases or failed support/calibration. Nonsignificance is not equivalence. |
| Ant slowdown versus SRW | R lower>=1.25. |
| Ant speedup versus SRW | R upper<=0.8. |
| Practical mean similarity | R entirely inside[0.8,1.25]; otherwise unresolved. |
| Theta gap | Ant-disc interval excludes0; report direction and ant-SRW comparison. |

R=sum(w*T_base)/sum(w*mean(T_SRW)), all four strata, restricted at2^20. Uncapped mean ratio is
unidentified if relevant censoring/overflow exists. Thresholds are competing operational predictions,
not mechanistic derivations. No confident sign is expected. r8/r32 are secondary descriptive contrasts.

### Calibration and validation gate BEFORE cohort runs

1. Oracle episode tests versus reference::Ant and reference::RandomWalk, seeded small frozen
territories, including caps: trajectories, stopping, depth, distinct sites. BFS independently checked.
Run cargo test --release --locked and example tests.
2. Excluded tiny pilot RL@301 and rw:301, bands128,256: cmp legacy dep/hist and rep projection,
plus new-output cmp at one/two threads. Preserve original radius indices.
3. Seed2026102503; planted nu1,1.5,2 with lognormal scatter: absolute mean bias<=0.15.
Paired worlds with replica depth varying, selection stratified by BASELINE T, K16: null,
amplitude ratio0.5 with Delta nu0, and Delta nu+/-0.5 with c16 ratio1. 200 worlds of72 runs:
absolute mean Delta nu bias<=0.1; mean log2 amplitude-ratio bias<=0.15. Report between-world sd.
Deliberately time-drifting world demonstrates first-K bias (diagnostic, no pass requirement).
4. SRW radius102 disc,60000 episodes in12 independent seeded batches, cap2^20, identical full-range
estimator: nu in[1.6,2.4], stratified-vs-unstratified nu bias<=0.2. Report theta rather than force1
near finite-disc cutoff; include independent disc uncertainty in ant-disc contrast.
Failed gates stop cohort; replacement requires a committed dated amendment first.

## Pruning-index preflight

Revision5a96cad9592811d810777a1e944b5a950b820e30. Read index README and sole entry in full.
`rg --files notes/pruning-index/entries`; query `rg -n -i -e return -e boundary -e excursion -e shuffle
-e depth -e random -e transit notes/pruning-index/entries` matched
NR-20261022-additive-laws-order-blind on random/transitions. Query amplitude/exponent/excursion/shuffle/depth
has NO matches. Membership length2..8 additive law groups, objective law discrimination, explicitly
not transport: no overlap with this test. RUN all original specs, exclude none by index. No new
invariant mechanism is proposed. No signature unless a controlled negative result meets index rules.

## Compute, reproduction and stage boundary

WSL Ubuntu cargo/uv frozen project environment, no dependency changes. Six available CPUs; no competing
research jobs at inspection. At most two sampler threads, reduce if contention. Fresh build directory
inside experiment scratch, record binary SHA256, revision, commands, input hashes. Logs in results;
bulk in scratch; per-spec done markers. Bound72 specs, original4e9-step per-spec safety cap,2h wall time.
Budget exhaustion is inconclusive. Scripts committed before use; exact commands recorded with outputs.

Per-rule early-band c16 and r0/base ratio are possible non-accounting features only with >=3 bins and
>=5 distinct departures/bin. Report missing otherwise, never fill from late data. Stage2 eligibility:
at least24/36 measurable rules, pooled contrast resolved with gates, and report existing-seed/band
reproducibility before recommending transfer. No predictor is forced from a pooled effect. At end:
advisor review, append results/NOTEBOOK, executed notebook using only committed results, ACTIVE pointer,
commit and report, then STOP. No blog or evidence-ledger claim without user permission.

## Results (append only)

Not run.

## Results appended — 2026-10-26T07:40:41+13:00

Measurements ran on October 25; reporting resumed October 26 after automatic approval review was
unavailable because of a usage limit. Registration above is unchanged. Evidence: measurements
`1045c3e3dfecb6d453daa8ee8b93d25c44d54e58`, analysis
`2161c09` (`results/analysis.json`, `sufficient_stats.json`, `per_rule.json`).

### Confounds first

The registered range does **not** cover the full observed time budget: fitted common bins contain
73.3% of baseline restricted time and 54.7% of r0 time, below the 90% gate. Even h<=2L omits
26.1% of baseline and 43.1% of r0 time. No range was enlarged after seeing this result.
Deterministic first-K/gap selection still requires exchangeability. Ten histogram departures have
T>=2^20 (the threshold includes exact-cap episodes, so this is not an exact overflow count);
unsampled overflow time is unbounded. Family intervals do not cover these selection errors.
Calibration establishes estimator bias in synthetic worlds, not confidence-interval coverage or
validity of the actual temporal selection. Conditional geometric-time fits do not identify a causal
fixed-depth effect, arithmetic conditional means, a growth mechanism, or a transferable predictor.

### Validation and cohort

All 72 specs completed: 36 rules, 12 families, two existing seeds, two bands, 8252 sampled departures.
Each departure has one baseline and eight records for each of r0, r8, r32 and SRW. All live replays
passed; no population stratum lacked a sample. Every old dep/hist byte and every selected legacy
replica byte matches. Pilot new CSVs match at one and two threads. The uncapped BFS and original
radius-index RNG streams are preserved. Sidecars in scratch/cohort record maxdepth and distinct
interior sites for every episode; their SHA256s are in sufficient_stats.json. They are regenerable
bulk outputs, not committed raw data. Distinct-site mechanism interpretation is deferred to Stage 3.

`cargo test --release --locked`, the example oracle tests, and analysis support-regression tests
passed. No GPU code changed or GPU test was required. Calibration passed: planted slope biases
+0.0025, +0.0013, -0.0021 for nu=1,1.5,2 (between-world sd 0.0195,0.0164,0.0242); absolute paired
slope bias <=0.0054 and log2 amplitude-ratio bias <=0.0016 across 200 worlds per case. Disc nu=2.031,
weighted bias +0.00074, between-world sd 0.00973, theta=1.160, no capped disc episodes. The deliberate
time-drift diagnostic shifts log2 amplitude from 9.997 to 9.074: weighting does not repair that bias.

### Registered primary outcomes

95% intervals use 2000 paired family resamples, seed 2026102502; all 2000 fits were valid.
Ant-disc theta intervals also resample the 12 independent disc batches.

| Quantity | Estimate [95% interval] |
|---|---|
| Baseline nu, common r0 support | 1.860 [1.776, 2.096] |
| r0 replica nu | 1.963 [1.951, 2.020] |
| r0 minus baseline nu | +0.103 [-0.108, +0.202] |
| r0 / baseline c16 | 1.094 [0.954, 1.169] |
| Ant / matched-SRW restricted mean T | 2.231 [1.509, 2.966] |
| Ant theta_h | 0.796 [0.679, 1.129] |
| Ant minus disc theta_h | -0.363 [-0.486, -0.028] |
| Ant minus matched-SRW theta_h | -0.444 [-0.545, -0.184] |

**Decision: unresolved amplitude-versus-exponent test.** Neither registered criterion holds.
This is not merely a slope interval barely missing equivalence: the amplitude-shortening requirement
fails independently. Its ratio interval is wholly above the operational shortening threshold 0.8.
The fitted conditional amplitude did not exhibit the proposed decrease in this range. The full-budget
coverage gate also fails, so this is not an explanation of all excursion time.

**The weighted sampled ant excursions are longer than matched SRW excursions**, satisfying the
registered restricted-mean slowdown criterion. Restricted mean times are baseline 358.77, r0 113.61,
r8 189.27, r32 305.35 and SRW 160.80 steps. No sampled baseline, r0 or SRW episode was capped, but
baseline eligibility/selection still prevents an unrestricted population assertion. The lower-band
ant/SRW ratio is 1.642 [0.987,2.630], unresolved; the upper-band ratio is 2.314 [1.592,3.028].
Thus the pooled result must not be presented as independently resolved in both bands.

**The theta gap is resolved against both references** under this estimator and sampling assumption.
The matched-territory comparison is stronger than the disc comparison because territory and departure
cell are held fixed. A changed depth-reach distribution is a plausible next target, not an established
explanation of the shuffle's arithmetic mean-time reduction.

### Time shares and secondary outcomes

Percent of observed weighted restricted time, including capped records at their cap:

| Condition | h<4 | 4<=h<=L/2 | L/2<h<=L | L<h<=2L | h>2L | Capped time share |
|---|---:|---:|---:|---:|---:|---:|
| Baseline | 0.63 | 4.92 | 6.90 | 61.46 | 26.08 | 0 |
| r0 | 2.15 | 14.91 | 12.70 | 27.10 | 43.15 | 0 |
| r8 | 1.20 | 11.79 | 12.74 | 38.69 | 35.59 | 1.03 |
| r32 | 0.74 | 6.78 | 11.74 | 54.06 | 26.68 | 6.28 |
| SRW | 1.62 | 13.92 | 11.52 | 43.59 | 29.35 | 0 |

No observed h>=512. Capped weighted departure shares are 0.000185% at r8 and 0.001830% at r32;
these are not bounds on missing time. Secondary r8/r32 amplitude ratios are 1.091 [0.990,1.155]
and 1.062 [0.998,1.097]; both conditional verdicts remain unresolved. Both area bands and the
registered h<=L and h>=8 sensitivities also return unresolved. No post hoc range fitting was run.

### Stage boundary and recommendation

Early-band features are measurable for 25/36 rules, but the primary contrast is unresolved, so the
registered **Stage 2 eligibility gate is false**. Among supported pairs, the median absolute log2
amplitude-ratio difference is 0.260 between seeds (20 rules) and 0.080 between bands (25 rules).
These are descriptive reproducibility checks, not prediction accuracy. No fresh confirmation seeds,
held-out families, predictor, or rotor cohort were run. Priority 1 is not complete.

Advisor final review found no remaining blocking implementation error and recommends stopping here.
The next proposed investigation is a separately registered full-range decomposition of depth-reach
probabilities versus conditional **arithmetic** times, with explicit treatment of selection and overflow.
That could test whether reaching deep territory, rather than slower motion at a given depth, accounts
for the mean-time difference. It has not been run or registered here. Do not force a predictor from c16.

No pruning-index signature is added: the operational fitted-range amplitude prediction failed, but
incomplete time coverage and deterministic selection do not justify a general mechanism exclusion.
No evidence-ledger claim or blog post was added.

### Exact reproduction and artifacts

From the repository root in WSL, with the project uv environment configured:

```text
uv run --frozen experiments/2026-10-25-replica-depth/scripts/run.py validate
uv run --frozen experiments/2026-10-25-replica-depth/scripts/run.py calibrate
uv run --frozen experiments/2026-10-25-replica-depth/scripts/run.py analysis_test
uv run --frozen experiments/2026-10-25-replica-depth/scripts/run.py cohort
uv run --frozen experiments/2026-10-25-replica-depth/scripts/run.py build_results
uv run --frozen experiments/2026-10-25-replica-depth/scripts/run.py analyze
# Commit the small result inputs before executing the notebook.
uv run --frozen experiments/2026-10-25-replica-depth/scripts/run.py build_notebook
```

Original executions are pinned by each results/*.log header and JSON provenance. The binary SHA256
is in validation.json; input hashes in sufficient_stats.json and analysis.json. Cohort runtime was
205.964 seconds on two threads; this is provenance, not a comparative benchmark. The runner resumes
completed specs using their done markers and allocates fresh log names. Validation requires a fresh
build directory; analysis refuses to overwrite result JSON. Use a separate clean reproduction copy
and regenerate the upstream return-map raw inputs with its pinned recipe if those gitignored inputs
are absent. Do not delete or overwrite the original results to rerun this experiment.
