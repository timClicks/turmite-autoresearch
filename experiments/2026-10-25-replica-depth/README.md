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
