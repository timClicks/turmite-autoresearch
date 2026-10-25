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
