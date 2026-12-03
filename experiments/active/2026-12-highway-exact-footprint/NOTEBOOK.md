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
