# Lab notebook: replica depth and same-territory SRW

Append-only; timestamps read with date in WSL.

### 2026-10-25T19:18:47+13:00 · 5a96cad · intent

Session start. Read AGENTS, ACTIVE Priority1, excursion-transit README including amendments/corrections,
and NOTEBOOK. Work on main, preserve concurrent edits. Consulted statistical-physics advisor before
design. Only this Stage1 runs before reporting back; no measurements yet.

### 2026-10-25T19:18:47+13:00 · 5a96cad · observation

Read-only provenance audit found actual .done markers/run_confirm.sh cap2^20,K16,gap64,reps8, unlike
preceding diagnostics cap2^22/K48. Radius-index-dependent shuffle RNG must be preserved. WSL accessible
with escalation; six CPUs, ample memory, no competing research jobs in process listing.

### 2026-10-25T19:18:47+13:00 · 5a96cad · decision

Preflight at5a96cad9592811d810777a1e944b5a950b820e30, exact queries in README. Sole candidate
NR-20261022-additive-laws-order-blind does not address transport; amplitude/exponent/excursion/shuffle/depth
query no matches. RUN development list only. Advisor safeguards adopted: model-dependent weights,
unbounded missing time, capped mean comparison, positive equivalence test, common depth support.
Commit registration before execution. Tools have no dedicated Write method; use apply_patch for files,
not shell heredocs. Copied experiment template; its placeholder notebook will be replaced on completion.

### 2026-10-25T19:26:25+13:00 · 2b1feee3e639198310e33e440e537757f10ae478 · observation

Ran calibration: `/home/tim/.venvs/turmite/bin/python3 /mnt/f/Code/turmite/experiments/2026-10-25-replica-depth/scripts/calibrate.py`; exit 0. Log results/calibration.log. No conclusion beyond this run.

### 2026-10-25T19:28:47+13:00 · 68d0535 · interpretation

Calibration passed: absolute planted slope biases <=0.003, paired contrast biases <=0.006,
disc nu2.031 with weighted bias0.000742. Deliberate time drift changes fitted log2 amplitude
from9.997 to9.074: weighting does not rescue nonexchangeable first-K samples. This is a serious
population-inference caveat, not a reason to treat the stationary calibration as a failure.
Appended provenance/weight/censor corrections to the preceding experiment without altering its results.

### 2026-10-25T19:29:29+13:00 · 68d053529c21a671d3d9ca59923dde48bb0e23f8 · observation

Ran release_tests: `cargo test --release --locked`; exit 0. Log results/release_tests.log. No conclusion beyond this run.

### 2026-10-25T19:29:48+13:00 · 0a32dcef3c1e8dac67b104aa6b81cfba154664bc · observation

Ran example_tests: `cargo test --release --locked --example replica_depth_sampler`; exit 0. Log results/example_tests.log. No conclusion beyond this run.

### 2026-10-25T19:29:54+13:00 · 0a32dcef3c1e8dac67b104aa6b81cfba154664bc · observation

Ran build: `cargo build --release --locked --example replica_depth_sampler --example boundary_return_map_sampler`; exit 0. Log results/build.log. No conclusion beyond this run.

### 2026-10-25T19:29:54+13:00 · 0a32dcef3c1e8dac67b104aa6b81cfba154664bc · observation

Ran pilot_old: `/mnt/f/Code/turmite/experiments/2026-10-25-replica-depth/scratch/build_v1/release/examples/boundary_return_map_sampler /mnt/f/Code/turmite/experiments/2026-10-25-replica-depth/scratch/pilot_old 1024 256 4 64 8 0,1,2,4,8,16,32,64,128,256 128,256 0a32dcef3c1e8dac67b104aa6b81cfba154664bc 1`; exit 0. Log results/pilot_old.log. No conclusion beyond this run.

### 2026-10-25T19:29:54+13:00 · 0a32dcef3c1e8dac67b104aa6b81cfba154664bc · observation

Ran pilot_new1: `/mnt/f/Code/turmite/experiments/2026-10-25-replica-depth/scratch/build_v1/release/examples/replica_depth_sampler /mnt/f/Code/turmite/experiments/2026-10-25-replica-depth/scratch/pilot_new1 1024 256 4 64 8 0,1,2,4,8,16,32,64,128,256 128,256 0a32dcef3c1e8dac67b104aa6b81cfba154664bc 1`; exit 0. Log results/pilot_new1.log. No conclusion beyond this run.

### 2026-10-25T19:29:54+13:00 · 0a32dcef3c1e8dac67b104aa6b81cfba154664bc · observation

Ran pilot_new2: `/mnt/f/Code/turmite/experiments/2026-10-25-replica-depth/scratch/build_v1/release/examples/replica_depth_sampler /mnt/f/Code/turmite/experiments/2026-10-25-replica-depth/scratch/pilot_new2 1024 256 4 64 8 0,1,2,4,8,16,32,64,128,256 128,256 0a32dcef3c1e8dac67b104aa6b81cfba154664bc 2`; exit 0. Log results/pilot_new2.log. No conclusion beyond this run.

### 2026-10-25T19:29:54+13:00 · 0a32dcef3c1e8dac67b104aa6b81cfba154664bc · observation

Pilot cmp passed for all legacy columns at registered radii and all new CSVs at one/two threads. Excluded pilot only; no development run.

### 2026-10-25T19:30:10+13:00 · d805510757ac573e3170a12be0d9ceef8d22ac92 · decision

Calibration and validation gates passed; all prior raw hashes and actual markers verified. Launch registered72 development specs, no exclusions, no new seeds. Two threads,2h cap.

### 2026-10-25T19:31:23+13:00 · d805510 · decision

Advisor code audit before any cohort analysis found two support-gate bugs: repeated bootstrap families
could multiply original-ID support counts, and a missing point fit could receive a verdict from its
bootstrap. Fixed to deduplicate support (not bootstrap mass) and require a finite point fit. This
implements the registered original-departure support rule; no threshold change and no outcome viewed.
Launcher now gives resumed runs a fresh log filename while retaining done-marker skips.

### 2026-10-25T19:32:38+13:00 · a1b0a3bfc5c431190986658d8ff7980bbe88b48c · observation

Ran analysis_test: `/home/tim/.venvs/turmite/bin/python3 /mnt/f/Code/turmite/experiments/2026-10-25-replica-depth/scripts/test_analysis.py`; exit 0. Log results/analysis_test.log. No conclusion beyond this run.

### 2026-10-25T19:33:27+13:00 · a1b0a3b · decision

Completed pre-analysis advisor audit: enforce one baseline/eight unique replicas per condition,
successful live replay and no missing population strata; include analysis input hashes and descriptive
band reproducibility. Sensitivity ant-disc contrasts are omitted because only the primary disc range
was calibrated; the registered r0 sensitivities remain. Calibration checks estimator bias under IID
first-K worlds, not confidence-interval coverage or the actual temporal gap64 selection. No cohort
outcome has been read. Support-regression checks passed.

### 2026-10-25T19:33:36+13:00 · a1b0a3bfc5c431190986658d8ff7980bbe88b48c · observation

Ran cohort: `/mnt/f/Code/turmite/experiments/2026-10-25-replica-depth/scratch/build_v1/release/examples/replica_depth_sampler /mnt/f/Code/turmite/experiments/2026-10-25-replica-depth/scratch/cohort 1048576 4096 16 64 8 0,1,2,4,8,16,32,64,128,256 32768,131072 0a32dcef3c1e8dac67b104aa6b81cfba154664bc 2`; exit 0. Log results/cohort.log. No conclusion beyond this run.

### 2026-10-25T19:33:36+13:00 · a1b0a3bfc5c431190986658d8ff7980bbe88b48c · observation

Cohort command completed; full legacy comparison and analysis still pending.

### 2026-10-25T19:34:18+13:00 · 878b7ac6c5916510a2e68865efd6709280d3cada · observation

Verified every cohort dep/hist byte and selected legacy rep byte against old run; reduced metrics to sufficient_stats.json and per_rule.json. Diagnostics and hashes committed before notebook use; inferential analysis pending.

### 2026-10-25T19:34:18+13:00 · 878b7ac6c5916510a2e68865efd6709280d3cada · observation

Ran build_results: `/home/tim/.venvs/turmite/bin/python3 /mnt/f/Code/turmite/experiments/2026-10-25-replica-depth/scripts/build_results.py`; exit 0. Log results/build_results.log. No conclusion beyond this run.

### 2026-10-25T19:35:06+13:00 · 1045c3e3dfecb6d453daa8ee8b93d25c44d54e58 · observation

Ran registered family bootstrap and per-rule support analysis; results/analysis.json records outcomes, interval valid counts, sensitivity and Stage2 gate. No fresh-seed data used.

### 2026-10-25T19:35:06+13:00 · 1045c3e3dfecb6d453daa8ee8b93d25c44d54e58 · observation

Ran analyze: `/home/tim/.venvs/turmite/bin/python3 /mnt/f/Code/turmite/experiments/2026-10-25-replica-depth/scripts/analyze.py`; exit 0. Log results/analyze.log. No conclusion beyond this run.
