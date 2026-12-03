# Lab notebook: exact read footprint of a certified highway (Ke four-cell port calibration)

Append-only. Newest entry last. Never edit an old entry; correct it with a new one
(`corrects: <timestamp>`). Tags: intent, assumption, observation, interpretation,
surprise, decision, dead-end, question, deviation. See `experiments/README.md`.

### 2026-12-04 08:55 (+1300) · 7757506 · intent
Session start (2026-12-03 19:55 UTC). Daily bounded run on the 2026-12-04 priority
(`notes/highway-persistence-priority-2026-12-04.md`). Plan: register the pilot (anchor, four controls, one archival
transfer case) and commit+push the registration alone on branch `exp/2026-12-highway-exact-footprint`; then stage 1
(calibration on Hao Ke's four-cell port) and, budget permitting, the exact-footprint check and the registered controls.
Informs whether checking the cells a certified highway actually reads certifies boards that the archived rectangle-strip
decider (`experiments/archive/2026-10-highway-decider`) refuses. Not new as an idea: Ke's Lemmas 4-5 (v0.2.1) and
Jillhewar's chronological-visit criterion already contain it; this is a port of their test to this repo's instruments.
Before this entry I ran only read-only orientation commands (git log/status, reading AGENTS.md, notes and the decider),
cloned Ke's artifact at the pinned commit into `/workspace/hwy-exact-scratch` (outside the repo) and downloaded the
v0.2.1 PDF from Zenodo to read the convention and Lemmas 4-5. No simulation or measurement has been run.

### 2026-12-04 08:57 (+1300) · 7757506 · decision
Pruning preflight at `77575064faeeeee589db5daf20b17273212a7704` (queries and candidates in README): no signature covers
highway persistence certificates, the RL port or RRLLRRLLLRLR; run. Registration drafted 08:55-08:57 NZDT in README
(anchor A1-A5, controls C0-C3, transfer T0-T2 only if controls pass, budget 60 min). No script exists yet; nothing has
been simulated. The registration commit (this commit) governs the timestamp; it is pushed alone before any measurement.
Convention map phi(x,y) = (x,-y) frozen from Ke v0.2.1 Section 1 text, not from any simulation.

### 2026-12-04 08:57 (+1300) · 7757506 · assumption
The archived decider's rectangle-strip condition will certify the port at some K <= 10 after 182 (A4). If it never
certifies, the controls cannot be run at a common checkpoint as registered. Status: untested.

### 2026-12-04 08:58 (+1300) · 55f37e5 · observation
Registration `55f37e58ec634589d6eed9cf1f24534a0acbba4a` committed 2026-12-04 08:57:27 NZDT (19:57:27 UTC), pushed 19:57:32
UTC; PR #46 opened. CI runs on the registration push (head 55f37e5), recorded before any check is run: Simulator checks
47190723314, Rust correctness 47190723326, Small reproducibility checks 47190723378, CUDA compilation 47190723592, Portable
GPU compilation 47190723652. Next: draft the stage-1 instruments (none existed at registration).

### 2026-12-04 09:00 (+1300) · 55f37e5 · intent
Stage-1 instruments drafted after the registration commit (09:00-09:00 NZDT): `scripts/hwy.py` (Python ant, plan
extraction, Methods A and B, required-initial set), `scripts/anchor.py` (A1-A5), `scripts/run_anchor.sh` (logs UTC start,
HEAD, build exit, exit status; appends sha256 + git status to provenance.txt), `examples/highway_exact_footprint_trace.rs`
(reference::Ant replay and decider-format dumps). The Rust example was compiled once (build check, no run). None of these
has been executed on any board. Committing them before the first execution.

### 2026-12-04 09:00 (+1300) · 1186c7c · deviation
First launch of run_anchor.sh (20:00:12 UTC) stopped before anchor.py executed: `uv run --frozen --no-project` refused a
PEP 723 script without a script lockfile (results/anchor.log of that attempt is overwritten by the next run; nothing was
computed). Launcher changed to the repo convention `uv run --frozen python` and the empty PEP 723 header removed
(stdlib only). No check, threshold or selection rule changed.
