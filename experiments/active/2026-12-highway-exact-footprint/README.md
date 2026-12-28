# Exact read footprint of a certified highway: calibration on Hao Ke's four-cell port

**Registration.** Drafted 2026-12-04 from 08:55 NZDT (2026-12-03 19:55 UTC) on base revision
`77575064faeeeee589db5daf20b17273212a7704` (branch `exp/2026-12-highway-exact-footprint`). The commit that adds this
file is the registration; its commit time governs. When it is committed, **no script in this folder exists and nothing has
been simulated or measured** (stage-1 scripts are written after the registration commit). Priority note:
[`notes/highway-persistence-priority-2026-12-04.md`](../../../notes/highway-persistence-priority-2026-12-04.md).

## Credit and what is not new

The test registered here is **not a new idea**. Hao Ke's v0.2.1 preprint already uses first differing reads
(Lemma 4, first-contact coverage) and an exact finite breakpoint test for an infinite translated word (Lemma 5, finite
parity test), and checks the port tail independently with A. Jillhewar's chronological-visit (periodic-realisability)
criterion. This experiment ports that test to this repository's conventions and instruments, compares it with the
archived rectangle-strip decider, and (only if the controls pass) asks whether it transfers to one archived multicolour
highway. Reproducing the classic port is calibration, not novelty, and nothing here is a held-out confirmation.

Pinned sources:

- H. Ke, *Four-Cell Ports and Composable Highway Scattering for Langton's Ant*, Zenodo, version 0.2.1 (2026-10-26),
  DOI [10.5281/zenodo.23675974](https://doi.org/10.5281/zenodo.23675974) (concept DOI 10.5281/zenodo.23402413);
  `paper.pdf` md5 `c4a5006aee22d6d229a69d1e5ae560b9` (Zenodo checksum), sha256
  `39cd2048aefa7957d812c0ce8c5710e45ccfe95ed07dd51713aa22789ec3fd69` (downloaded 2026-12-04). Lemmas 4 and 5 and the
  convention of its Section 1 are cited from this version.
- Artifact: [github.com/kehao95/langtons-ant-core](https://github.com/kehao95/langtons-ant-core) at commit
  `b3429c25c33519c14f58f0a7171a857092bbd4cc` (committed 2026-11-06 11:46:40 UTC), folder `four_cell_port/`.
  `four_cell_port/evidence/witness.json` sha256 `440ef4aff3be11f8ecc315fc29fbf3e71ad96148a125c3e76237ede80f9b4556`.
  The artifact README at that commit links a later Zenodo version (0.3.1, DOI 10.5281/zenodo.23844695); the port data
  (seed, 182-update endpoint, 36 black cells, word, 13-cell minimal tail seed) are compared against `witness.json` at the
  pinned commit. The artifact has no licence file, so no file of it is copied into this repository; scripts embed only the
  factual comparison data (coordinates and the 104-letter word) with this citation, and cross-check them against the
  pinned `witness.json` fetched into the gitignored `scratch/`.
- A. Jillhewar, *Finite-Support Periodic Highways of Langton's Ant*, v1.3, DOI 10.5281/zenodo.21716510 (cited by Ke for
  the periodic-realisability criterion; not re-read here).

## Question

The [translated-cycler decider](../../archive/2026-10-highway-decider/README.md) proves persistence when the strip ahead of
a rectangle `W` (the bounding box of one period's positions) is blank (clauses (a)-(d)). That is sufficient, not
necessary: a non-zero cell in the strip that the highway never reads blocks the certificate. Ke's Lemma 5 checks the
cells the periodic plan actually reads. **Can the exact read footprint certify boards the rectangle-strip decider refuses,
while still producing a specific first-hit witness when an edit lies on the footprint?**

## Conventions (frozen)

Repository frame (as `fast::run`, `reference::Ant` and `decide.py`): x right, **y down**, heading 0 = N = (0,-1),
1 = E, 2 = S, 3 = W; colour `c` turns by `rule[c]` (R = +1, L = +3), the cell becomes `(c+1) mod n`, then the ant
steps. Classic ant = rule `RL` (white turns right).
Ke's frame (v0.2.1 Section 1): y **up**, N = (0,1), right turn `(u,v) -> (v,-u)`; white turns right, black left;
toggle, then move; `t` counts states before update `t`. The registered map is the reflection
`phi(x, y) = (x, -y)` with the same heading labels (N, E, S, W = 0..3); it maps right turns to right turns.
Consequences: Ke's seed `G = {(0,-1),(1,1),(1,3),(2,2)}`, pose `(0,0)` E, becomes
`{(0,1),(1,-1),(1,-3),(2,-2)}`, pose `(0,0)` heading 1; Ke's drift `(2,2)` becomes `v = (2,-2)`; Ke's endpoint
`(5,1)` E becomes `(5,-1)` heading 1.

## Instruments (to be written after this registration)

- `scripts/` Python, stdlib only, its own ant written from the rule semantics (no import from `src/`), run under `uv`.
- `examples/highway_exact_footprint_trace.rs`: loads a finite board and pose into `reference::Ant` (the repo oracle),
  writes the per-update trace (position, heading, read colour) and, at listed times, dumps in the archived decider's
  format (including the `ref` line from a separate `reference::Ant` stepped P further).
- The archived `experiments/archive/2026-10-highway-decider/scripts/decide.py` is used **unchanged** (sha256 recorded);
  "the old checker".
- **Method A (relative, first-difference coupling; Ke Lemma 4 style).** Given a reference board `C0` already certified
  at pose `(a, h)` with period `P`, drift `v`, and first-period read offsets `r[i]` (i < P), and a candidate board `D`
  at the same pose: for each cell `z` where `D(z) != C0(z)` and each phase `i`, solve `z = a + r[i] + k v` for integer
  `k >= 0` (both coordinates). The earliest hit `k P + i` is the first differing read (a witness against the exact
  reference trace); no hit certifies that `D` has the reference trace forever.
- **Method B (direct; Ke Lemma 5 generalised to n colours).** Declared plan: offsets `r[i]`, drift `v`, declared read
  colours `w[i]`. Read colour at phase `i`, epoch `k`: `(D(a + r[i] + k v) + N(i,k)) mod n`, with `N(i,k)` the number of
  `(j, s)` with `r[j] - r[i] = s v`, `0 <= s <= k`, and `s > 0` or (`s = 0` and `j < i`). Evaluate at `k = 0`, every
  overlap threshold `s`, every initial non-zero hit epoch and its successor; these cover all `k >= 0` including the
  final constant interval. Two verdicts: **colour-exact** (read colour = `w[i]`) and **position-only** (turn of read
  colour = turn of `w[i]`). For `RL` they coincide. Reports the earliest failing `(k, i)` and the cells the plan
  requires to be initially non-zero (for RL, the analogue of Ke's 13-cell `K_182`).
- **Footprint** `F = {a + r[i] + k v : 0 <= i < P, k >= 0}`. **Replay horizon** of a finite check: `H = 10` periods.

## Stage 1: anchor (calibration on the classic port, rule RL)

- **A1 launch.** From `phi(G)`, pose `(0,0)` heading 1, both the Python ant and `reference::Ant` run 182 updates.
  Expected: identical traces (position, heading, read colour at every update); final pose `(5,-1)` heading 1; the
  final black set equals `phi` of Ke's 36 `black_after_182` cells **as complete sets**; every prefix position has
  `x >= 0`.
- **A2 reference tail.** The 104 turns from update 182 equal Ke's word; heading after 104 updates is 1 again;
  displacement `(2,-2)`; phase x-range `[4, 9]`. Independently, the blank-board ant from `(0,0)` heading 0 reads,
  from update 9977, the same 104-letter word. A `reference::Ant` replay from the port to update 182 + 20*104 matches
  the periodic plan at every update (finite corroboration only).
- **A3 full initial colouring.** Initial board = exactly the 4 cells of `phi(G)` (count and commutative hash, every
  other cell white). The 182-update field is compared as a full set, never a crop.
- **A4 baseline certificate (old checker).** `decide.py` unchanged, `P = 104`, `v = (2,-2)`, at `t1 = 182 + K*104`,
  `K in {0, 1, 2, 3, 5, 10, 30, 100}`; every verdict and failing clause recorded. Expected: `K = 0` refused (p ~ 0.6;
  the 23 dormant residual cells may sit in `W`); some `K <= 10` accepted (p ~ 0.85). The **common checkpoint**
  `t*` is the smallest accepted K. This does not change the launch-time claim (182). Oracle: the `ref` line must agree
  (`oracle = True`) at every K.
- **A5 exact certificate at 182 (Method B).** On the actual 36-cell board at 182 with the plan from A2: accepted; the
  required-black set equals `phi` of Ke's 13-cell `K_182` (p ~ 0.9). The number of breakpoint evaluations is reported
  next to Ke's 170 (information only; p ~ 0.5 that the counts agree, since deduplication may differ).

**Anchor pass** = A1, A2, A3, A5 as expected and A4 finds an accepted checkpoint. The convention map is frozen above;
if A1 fails under it, the anchor fails as registered (other reflections may be tried afterwards only as a labelled
diagnostic deviation) and nothing further runs.

## Stage 2-3: controls at the common checkpoint `t*` (only if the anchor passes)

`C0` = actual board at `t*` (certified by A4). Every edit is a single-cell flip `c -> (c+1) mod n` of `C0`.
For each case: old checker verdict and clause; Method A; Method B; **A and B must agree**; oracle = `reference::Ant`
replays of `C0` and `D` from `t*`, compared update by update.

| Case | Edit (frozen selection) | Old checker | Exact (A and B) | Oracle replay |
|---|---|---|---|---|
| C0 baseline | none | accept | accept | (by construction) |
| C1 off-footprint | `z = a - 50v` (50 periods behind) | accept | accept | identical for 30 periods |
| C2 on-footprint beyond horizon | `z = a + r[0] + 50v` | refuse, clause (d) | refuse; witness = earliest plan visit of `z`, at epoch `k_w` in `[40, 50]`, and A and B give the same `(k_w, i_w)` | identical for `H` = 10 periods; first differing observation at exactly `t* + k_w P + i_w` |
| C3 gain | smallest `(x, y)` (lexicographic, x first) cell of `W + 20v` that is outside `W`, outside `F`, and has `C0 = 0` | refuse, clause (d) | accept | identical for 30 periods |

`W` is the decider's rectangle at `t*`. If C3's candidate set is empty, C3 fails (no gain demonstrable on this port).
**Controls pass** = every row as stated. **Improvement over the old checker is established only by C3**; C1 alone does
not show that the exact check is sharper.

## Stage 4: one archival transfer case (only if the controls pass)

`RRLLRRLLLRLR`, `P = 118`, `v = (1, -1)`, onset 38,953,220 (`confirmed_v2.csv`); pinned receipt
[`decide_all.csv` at a9dfa4d](https://github.com/timClicks/turmite-autoresearch/blob/a9dfa4db41fd804621538207b652c955bd8db982/experiments/archive/2026-10-highway-decider/results/decide_all.csv):
K = 3, 10, 30 refused at (d), strip cell `(-49, -215) = 1` (dump frame, y down); K = 100 accepted.
Candidate frozen at **K = 3** (`t = 38,953,574`); positive comparison **K = 100** (`t = 38,965,020`). At most two
snapshots, from one run of the unchanged dumper `examples/highway_decider_dump.rs` (grid 8192, as archived).

- **T0** `decide.py` reproduces the archived K = 3 and K = 100 rows (clause, strip cell, `oracle = True`). p ~ 0.95.
- **T1** reference plan = K = 100 board's first period (offsets `r`, colour word `w`), certified by `decide.py` and by
  Method B. p ~ 0.95.
- **T2** K = 3 candidate: check the pose equals `a100 - 97v`, heading equal; Method B with the K = 100 plan from the
  K = 3 pose, colour-exact and position-only; report whether `(-49, -215)` is on `F`, and the first incompatible read if
  any. Prediction: **accepted, and `(-49, -215)` is off the footprint** (an unrelated cell inside the bounding strip),
  p ~ 0.6. Alternative: a witness at `(-49, -215)` (a true obstruction), which would mean the trace from K = 3 is not the
  K = 100 trace and the census onset needs another look.
- **T-oracle** the Python ant run from the K = 3 dump for 97 periods reproduces the K = 100 dump exactly (pose and full
  cell hash).

Do not select a different case to obtain a positive result. If the dumps cannot be regenerated within budget, record
a blocker.

## Compute limit and stop rules

- Anchor and controls: seconds to a few minutes of one core. Transfer: one dumper run to 3.9e7 updates (expected under
  2 min) plus Python checks; hard stop at 15 min for the dumper. Whole session: at most 60 min of compute; 2 threads.
- Stop after the anchor if it fails. **If the controls do not show the C3 improvement (or any control misbehaves), do not
  start the transfer case.** If the session budget would be exceeded, stop and record the transfer as the next step.
- Never tune a decision rule (methods, horizon, edit selection, checkpoints) after seeing data; departures are logged as
  `deviation` entries and reported.
- Out of scope: new census, scattering search, minimality claims, entry from blank, any generality claim.

## Pruning-index preflight

- Index revision `77575064faeeeee589db5daf20b17273212a7704` (2026-12-04 08:55 NZDT). Commands: `rg --files
  notes/pruning-index/entries` (8 entries); `rg -n -i -e highway -e footprint -e persistence -e certificate -e decider
  -e "four-cell" -e port notes/pruning-index/entries`; `rg -n -F -e RRLLRRLLLRLR -e "RL " notes/pruning-index/entries`.
- Candidates: matches only incidental words in `NR-20261025-crawler-window-single-letter` ("highway" as a drop-out
  reason, "position"), `NR-20261022-additive-laws-order-blind` (its exclusions leave highway questions open),
  `NR-20261025-kappa-exposure-classes-exposed-edge` ("preregistered"), and `NR-20261028-wall-vs-memory-bounded-random-fresh-compact`
  (`SET = RL` of a fresh-set walker). Titles and membership predicates of all 8 read: none covers highway persistence
  certificates, the RL four-cell port or `RRLLRRLLLRLR`.
- Decision: **run**. Objective (exact all-future persistence certificate of a given finite configuration) differs from
  every recorded signature. Compute budget as above.

## Commands

(Filled in as run.)

## Results, uncertainty and limitations

(None yet.)

## Commands and results (appended 2026-12-04 about 09:03 NZDT; the registration above is not edited)

**Timeline.** Registration `55f37e5` committed 08:57:27 NZDT and pushed alone (CI runs on that push: Simulator checks
47190723314, Rust correctness 47190723326, Small reproducibility checks 47190723378, CUDA compilation 47190723592, Portable
GPU compilation 47190723652). Instruments were drafted **after** it and each committed before its first execution:
anchor `1186c7c` (launcher fix `2c8fb8b`, first execution 20:00:28 UTC), controls `856e62b` (first execution 20:01:26 UTC),
transfer `3fef639` (first execution 20:02:37 UTC). The post hoc listing `scripts/posthoc_transfer.py` was written after
the transfer result. All deviations are in `NOTEBOOK.md` (a launcher fix and a speed-only index in `method_b`, checked
byte-identical on the anchor and control outputs). Total compute: seconds.

```bash
export CARGO_TARGET_DIR=...   # any fresh build directory; the scripts check the build exit status
E=experiments/active/2026-12-highway-exact-footprint
sh $E/scripts/run_anchor.sh     # results/anchor.json, anchor.log
sh $E/scripts/run_controls.sh   # results/controls.json, controls.log (reads t* from anchor.json)
sh $E/scripts/run_transfer.sh   # results/transfer.json, transfer.log (dumps in gitignored scratch/tdumps)
uv run --frozen python $E/scripts/posthoc_transfer.py $E/scratch/tdumps $E/results/posthoc_transfer.txt   # POST HOC
```

Each runner logs UTC start/end, `git rev-parse HEAD`, build exit and exit status, and appends script/binary sha256 and
`git status --porcelain --untracked-files=all` to `results/provenance.txt`.

### Pass/fail table

| Check | Registered expectation | Outcome | Verdict |
|---|---|---|---|
| Ke witness | pinned sha256 | `440ef4af...` matches; embedded targets equal | pass |
| A1 launch | traces equal, pose (5,-1) E, 36 cells as full set, x >= 0 | all as stated (Python ant = `reference::Ant` for 182 updates) | pass |
| A2 tail | Ke word, drift (2,-2), x in [4,9], blank word at 9977 | all as stated; `reference::Ant` follows the plan 20 periods | pass |
| A3 initial colouring | exactly 4 cells; full-set comparison | as stated | pass |
| A4 old checker | K=0 refused (p~0.6); some K <= 10 accepted | K=0 refused at (b), cell (6,-8); K=1..100 accepted; `oracle` True; **t\* = 286** | pass |
| A5 exact at 182 | accepted; required set = Ke's 13 cells | accepted; 13 cells = phi(K_182); **170 evaluations = Ke's 170** | pass |
| C0 baseline | old accept, exact accept | as stated | pass |
| C1 off-footprint (-93,97) | old accept, exact accept, replay identical | as stated (30 periods) | pass |
| C2 on-footprint (107,-103) | old refuse (d); witness epoch in [40,50]; A = B; replay agrees to H, then differs at the witness | old (d); A and B: offset 5128 = epoch 49, phase 32; replay identical for 10 periods, first differs at exactly update 5128 (read 0 vs 1) | pass |
| C3 gain (46,-51) | old refuse (d), exact accept, replay identical | 4 candidates; old refuses (d, "strip cell (46, -51) = 1"); A and B accept; replay identical 30 periods | **pass: improvement shown** |
| T0 archived rows | K=3 (d) at (-49,-215); K=100 accept | reproduced; `oracle` True | pass |
| T1 K=100 plan | certified | decider and Method B (322 evaluations) accept | pass |
| T2 K=3 candidate | accepted and strip cell off footprint (p~0.6) | pose = a100 - 97v; **colour-exact refused**: first incompatible read at offset 1982 (epoch 16, phase 94), cell (-66,-198), colour 1 vs declared 0; **position-only accepted**; strip cell (-49,-215) **on** the footprint (epoch 33, phase 94) | **prediction failed** |
| T-oracle | K=3 run for 97 periods = K=100 dump | pose and every cell equal | pass |

### What this shows

- **Calibration.** The classic port is reproduced in this repository's frame by two implementations, Ke's word, endpoint,
  13-cell required set and even his count of 170 breakpoint evaluations are recovered, and the old checker certifies the
  port from update 286 (K=1). The launch-time claim (182) is Ke's and is reproduced by Method B directly; the old checker
  cannot certify 182 because a wake cell inside `W` is not shift-periodic.
- **Controls.** The exact footprint check behaves as registered on all four controls, and on C3 certifies a board the
  rectangle-strip checker refuses. C2 shows why a finite replay is not enough: an edit 49 periods ahead is invisible to a
  10-period replay and is reported at its exact update.
- **Transfer (negative for the registered prediction).** At K=3 the cell that blocks the old checker is **read** by the
  highway, so it is not an unrelated cell inside the strip. But it is not an obstruction to the motion either: post hoc
  (`results/posthoc_transfer.txt`) the K=3 board differs from the K=100 colour word at exactly six reads, all on the
  fresh phase-94 ray (epochs 16, 21, 23, 24, 32, 33), each reading an old debris cell of colour 1 where the clean highway
  reads 0. Letters 0 and 1 of `RRLLRRLLLRLR` are both R, so the turn is unchanged; each cell is visited once, so the
  offset never feeds back. The position-only exact test therefore **certifies the same positional highway forever from
  t = 38,953,574** (K=3), 97 periods earlier than the old checker's K=100, while the colour-exact certificate of the
  K=100 word fails there. This is the case the priority note warned about (colours that share a turn), and my T2 outcome
  list omitted it.

### What it does not show

- Nothing about entry from blank, minimality, other rules or the census as a whole; one archival case only.
- The port and the planted edits are calibration, not held-out confirmation. The T2 reading (turn-neutral debris) is
  post hoc description of one board.
- Method B's verdicts are exact given the plan and the board, but the instance checks run in Python; there is no Lean
  replay. Methods A and B and the old checker share no code with each other except the board loader in `decide.py`.
- The colour-exact refusal at K=3 is a statement about the K=100 colour word, not a claim that K=3 has no
  colour-periodic future: after epoch 33 the reads coincide with the word again, but the six written cells differ from the
  clean wake permanently.

### Correction, 2026-12-06 (review of PR #46)

The results paragraph above says the position-only test certifies the motion "97 periods earlier than the old
checker's K=100". That compares K = 3 with the archived K grid (3, 10, 30, 100), not with the old checker's first
acceptance. A per-K scan (`scripts/scan_k.py`, registered in NOTEBOOK.md before it ran; `results/scan_k.json`,
`results/scan_k.log`) runs the unchanged `decide.py` on unchanged dumps at every K from 3 to 100: the old checker first
accepts at **K = 38** (t = 38,957,704) and accepts at every K from 38 to 100, with the oracle true throughout. The gain
of the position-only certificate on this board is therefore **35 periods**, not 97. This matches the reviewer's
independent scan. The K = 3 and K = 100 dumps from the scan are byte-identical to those in `results/transfer.log`.
Refusals below K = 38 are at clause (d) on the strip cell (-49,-215), clause (b) on the debris cells and their
neighbours, or clause (c) at K = 27 and 36. Any census follow-up must compare against a per-K scan, not the archived grid.

### Oracle test for Method B, 2026-12-06 (review of PR #46)

The review noted that no control exercised Method B's position-only path or a rule with n > 2, although the transfer
conclusion rests on that path. A seeded test now compares `method_b` with brute-force `hwy.run`, including the first
failure (time, cell, colour read, colour wanted) for both verdicts. Both designs were registered in NOTEBOOK.md first.
The first design (`scripts/oracle_method_b.py`, random closing plans) **failed its coverage prediction**: no random plan
is realisable on a finite board, so all 400 boards were refused by both tests and the position-only branch was never
reached (it agreed with brute force on all 400 first failures). Amendment A1 (`scripts/oracle_method_b_a1.py`;
`results/oracle_method_b_a1.json`, `results/oracle_method_b_a1.log`) takes plans from the 18 archived certified highways
with n from 3 to 7 and tests 1,116 boards: each certified board, its `required_initial` board, and 60 debris boards per
rule. All predictions held: 0 disagreements; every certified and required board certified colour-exact; 39 boards
certified by both tests, 32 refused colour-exact but certified position-only (in 9 of the 18 rules), 1,045 refused by
both, and none certified colour-exact but refused position-only. A rerun gave byte-identical output. Limits: the oracle
is the Python `hwy.run`, not Rust `reference::Ant`, and the debris boards are synthetic.

## Pruning-index outcome and next question

No signature: the controls are positive, and the transfer failure is a failed outcome prediction, not a disproved
mechanism or a trivial family. Related signatures re-checked: none (preflight above). Next questions, not registered:
(1) how many of the census highways refused at small K by the old checker are certified at that K by the position-only
exact test, and how many need a colour-exact distinction (a census-wide run is out of this pilot's scope and needs its
own registration); (2) whether a colour-exact certificate with a phase-dependent finite exception list is the right
object for turn-sharing colours.

### Correction, 2026-12-07 (second review of PR #46)

The paragraphs above are not edited; these corrections are appended.

- **Count.** "in 9 of the 18 rules" (Oracle test section) should be **8 of the 18 rules**. `summary.by_rule` in
  `results/oracle_method_b_a1.json` gives RLRL 7, RLRLRL 11, RRLRRL 7, RRLRRLL 3 and one each in RRL, RRLLRLR, RRLR and
  RRLRRLR: 32 boards.
- **Limits of the oracle test (added).** The A1 rules have n = 3 to 7, so the 12-colour transfer case (n = 12) is not
  covered by the test; its position-only verdict rests on the same code, not on a test at that n. 25 of the 32
  colour-refused-but-position-certified boards come from three rules that repeat a shorter word (RLRL, RLRLRL, RRLRRL),
  where colours that share a turn are trivially paired; only 7 come from the five other rules.
- **Independence.** "Methods A and B and the old checker share no code with each other except the board loader" is
  wrong for A and B: both use `solve_k` and `plan_from_board` (A through `on_footprint`), so their agreement on C0-C3 is
  not independent evidence. The independent checks are the `reference::Ant` replays, the Python-ant replay (T-oracle)
  and the old checker, which shares only the board loader with A and B.
- **T2 label.** `results/transfer.json` labels T2 "witness: true obstruction". That label is chosen from the
  colour-exact verdict only; position-only certifies the motion, as the text above says. The frozen JSON is not edited; a
  regeneration with a position-aware label is registered in NOTEBOOK.md (2026-12-07) and reported below when run. The
  pass/fail table scores the T2 prediction ("accepted") against the **colour-exact** verdict, the stricter reading.
- **Anchor expectations.** The A1-A5 targets (Ke's word, endpoint, 36 cells, 13-cell set, 170 evaluations) were read
  from Ke's artifact and paper before the registration, so the anchor's "p ~" values are calibration expectations, not
  blind predictions.
- **Timeline.** "Instruments were drafted **after** it" (Commands and results, Timeline) claims more than the record
  shows: the instruments were committed after the registration push and each was executed after its commit; when they
  were drafted is not recorded. Likewise the two 2026-12-06 oracle-test registrations were frozen and pushed before
  their runs, but nothing shows the scripts were written afterwards, and `oracle_method_b.py` ran before it was committed
  (its log says so; committed with the results in `fe4a79e`). Details and commit times: NOTEBOOK.md, 2026-12-07.

### Review-round-2 checks, 2026-12-07 (registered in NOTEBOOK.md at `b1d8583` before their code; run at `79aba8f`)

- **H, amendment A2 to the oracle test** (`scripts/oracle_method_b_a2.py`; `results/oracle_method_b_a2.json`,
  `results/oracle_method_b_a2.log`). A1's brute-force horizon came from `hwy._thresholds`, part of the method under test.
  A2 rebuilds A1's 1,116 boards exactly and reruns brute force for `(k_ext + 40) P` updates, where `k_ext` comes from the
  board's extent along `v` and the plan's offsets only. All three predictions held: every board reproduces A1's row,
  0 disagreements with `method_b` (and 0 changed brute-force results), and the new horizon is never shorter than A1's
  (3.1 to several times longer; max 21,504 updates). Same limits as A1: n = 3 to 7, synthetic debris, Python oracle.
- **G, anchor gated on Ke's witness** (`scripts/anchor.py`, `scripts/run_gate.sh`; `results/anchor_gate.log`,
  `results/anchor_gated.json`). `anchor_pass` now also requires the pinned witness sha256 and embedded data. With the
  cached witness, offline, the output is byte-identical to `results/anchor.json`; a copy with one byte appended fails
  the anchor (A1-A5 still pass), and a missing witness offline fails it without a network fetch. Offline rerun: put the
  pinned `witness.json` (sha256 `440ef4af...`) at `scratch/ke_witness_b3429c2.json` or point `KE_WITNESS` at it, and set
  `ANCHOR_OFFLINE=1`.
- **L, position-aware T2 label** (`scripts/transfer.py`, `scripts/run_review2.sh`; `results/transfer_labelled.json`,
  `results/transfer_labelled.log`). Regenerated from the hash-checked dumps: identical to `results/transfer.json` except
  for `verdict_position_aware` = "colour word refused; motion certified (position-only)".

```bash
export CARGO_TARGET_DIR=...   # fresh build directory
E=experiments/active/2026-12-highway-exact-footprint
sh $E/scripts/run_gate.sh       # G (needs the cached witness or network)
sh $E/scripts/run_review2.sh    # H and L (needs scratch/tdumps from run_transfer.sh)
```

Still open: whether Method B's earliest colour-exact certificate from K = 3 is about K = 34 (not measured); the oracle
test at n = 12 and on rules that are not repeated words.

### Correction, 2026-12-08 (third review of PR #46)

The paragraphs above are not edited. In the review-round-2 H bullet, "3.1 to several times longer" should give the
committed range: H_ext / H_A1 runs from **3.1 to 11.0** over the 1,116 boards (min 3.105, max 11.0, computed from the
`rows` of `results/oracle_method_b_a2.json`).

### Registration N8, 2026-12-08 08:58 NZDT (review round 3; not yet run)

Method B oracle check at n >= 8: the prediction text, board-selection rule (seeded sample of up to 6 archived certified
highways per n = 8..12, plus the archival n = 12 transfer boards), sample cap (1,860 + 63 boards), horizon rule (board
extent, as A2) and pass/fail/uninformative criteria are registered in NOTEBOOK.md, entry "2026-12-08 08:58 (+1300) · registration".
Results will be appended below when run.

### Review-round-3 check N8, 2026-12-08 (registered at `9ffda72` before its code; run at `9a9a2ec`)

`scripts/oracle_method_b_n8.py`, `scripts/run_n8.sh`; `results/oracle_method_b_n8.{json,log}`. Method B compared with
brute force (A2's extent horizon) on 30 archived certified highways with n = 8..12 (6 per n, seeded sample from pools of
16, 24, 54, 98 and 197 rules) and on the archival n = 12 transfer case (K = 100 board, K = 3 board, required board and
60 debris boards): 1,923 boards. All registered predictions held: **0 disagreements**; every certified and required
board certified colour-exact; on the K = 3 transfer board brute force reproduces Method B's colour-exact refusal at
update 1982 and its position-only certificate. 54 boards were refused colour-exact but certified position-only (14 of
them from the repeated word (RL)^6), none the other way round. Limits: 16 of the 30 sampled plans read fewer than n
colours (6 to 11); the oracle is Python `hwy.run`; debris is synthetic. Details: NOTEBOOK.md, 2026-12-08.

### Correction and additions, 2026-12-09 (fourth review of PR #46)

The N8 section above is not edited, but its coverage is narrower than "0 disagreements on 1,923 boards" suggests. 1,805
of the 1,923 boards (94%) are refused both ways, so they test only that the two methods name the same first failures.
By kind: certified and required boards 62, all certified both ways; the K = 3 transfer board, colour refused and position
certified; S debris 1,800 = 1,745 both refused, 53 colour refused / position certified, 2 both certified; T debris 60, all
both refused. Only one sampled n = 12 plan (RRRLLLRRLRRL) reads all 12 colours, and none of its boards splits the two
verdicts; the 23 split boards at n = 12 come from plans reading 6 to 11 colours (14 from (RL)^6). So **for a plan that
reads all 12 colours, a position-only certificate that differs from the colour-exact verdict is checked against brute
force on one board: the K = 3 transfer board itself (N3).** That checks the conclusion's own case, but it is n = 1; N8
does not show the position-only path is oracle-tested at n = 12 in general.

Post hoc and descriptive (`scripts/posthoc_n8_failure_timing.py`, committed before it ran; `results/posthoc_n8_failure_timing.{json,log}`):
of the 1,805 both-refused boards, 803 (44%) fail colour-exact and position-only at the same update and 1,002 (56%) fail
colour-exact first (median gap 20 updates in S, 68 in T). Script fixes: `oracle_method_b_n8.py` now reports
"uninformative_T" (exit 3) instead of "fail" when the transfer dumps are absent, as registered, and no longer writes wall
time to its JSON; `run_gate.sh` removes the build directory it created. The committed results did not change (rerun
identical apart from the old `seconds` field).

### Additions, 2026-12-10 (fifth review of PR #46)

Nothing above is edited. **Provenance note on the 2026-12-09 section:** its closing sentence, "The committed results did
not change (rerun identical apart from the old `seconds` field)", rests on a rerun of N8 that was not logged to
`results/` (dated only by file mtimes; NOTEBOOK.md, 2026-12-09 08:52). The round-5 reviewer's independent rerun with no
dumps (exit 3) confirmed the S half (all 1,860 S rows identical); the logged runs below confirm the rows again, both
halves, through the post hoc script's row check.

Post hoc script fixes: `scripts/posthoc_n8_failure_timing.py` now tabulates stratum S alone and exits 3 when the
transfer dumps (gitignored `scratch/tdumps`) are absent, instead of tabulating nothing and exiting 1; its gap `median` is
now `statistics.median` (the earlier figure was the upper median, kept as `upper_median`); `scripts/run_posthoc_n8.sh`
logs the command, arguments, output paths, UTC start, HEAD, sha256s and exit status. Logged runs at `f505274`:
from a fresh clone with no `scratch/` (`results/posthoc_n8_failure_timing_r5_fresh_noT.{json,log}`, exit 3) S
reproduces 779 / 842 / 124 with gap n = 966, median 20; with the hash-checked dumps
(`results/posthoc_n8_failure_timing_r5.{json,log}`, exit 0) T reproduces 24 / 31 / 5 with gap n = 36, median 68.0.
**No committed number changes**: the conventional medians equal the upper medians (20 and 68). The round-4 files are
not rewritten.

Post hoc and descriptive (no prediction, changes no verdict): the 129 both-refused boards whose first colour-exact
failure is earlier and at a different cell from the first position-only failure are **spread across plans, not
concentrated**: 28 of the 31 plans (30 S plus the T rule) have at least one, at most 12 per plan (of 46 to 60
both-refused boards each); the top three plans hold 32 of 129 (RRLRRLLRRL 12, RLRLRLRLRRLL 11, RLRLRLRR 9). (RL)^6
itself has 6 of its 46 both-refused boards; the four plans starting RLRLRL hold 33 of their 220 both-refused boards. The
T rule has 5 of 60. Per-plan table: `colour_earlier_other_cell_by_plan` in `results/posthoc_n8_failure_timing_r5.json`.
So this table gives no short list of plans that would most exercise the position-only path. A registered check that
places edits only where position-only and colour-exact disagree is a possibility for later; nothing is registered or run.

Review round 6 (Minor 1), post hoc and descriptive (no prediction, changes no verdict): "spread across plans, not
concentrated" above means no short list of plans, **not** homogeneous rates. Against the pooled rate 129 / 1,805 = 7.1%,
the Pearson χ² of the 2 × 31 plan table is 77.0 on 30 df (71.5 summing the "yes" cells only, the reviewer's figure);
the 99.9th percentile of χ²(30) is 59.7, so the per-plan counts are more uneven than binomial scatter. By colours read
the rate leans lower for plans reading more colours, but not monotonically: 6 colours 46 / 521 (8.8%), 8 37 / 468
(7.9%), 9 7 / 117 (6.0%), 10 19 / 401 (4.7%), 11 14 / 178 (7.9%), 12 6 / 120 (5.0%). Script
`scripts/posthoc_plan_heterogeneity.py` (committed `33fbc6f` before its run), output and log
`results/posthoc_plan_heterogeneity_r6.{json,log}`. If a position-only check is ever registered, stratify it by colours
read rather than by plan family. Nothing is registered or run.

Review round 7 (Minor 1), appended 2026-12-14, post hoc and descriptive (not a registered test, changes no verdict):
every plan's expected "yes" count under the pooled rate is below 5 (smallest 3.3), so the χ²(30) reference above is a
weak approximation; a permutation test that shuffles the 129 "yes" labels over the 1,805 both-refused boards (plan
sizes fixed; 20,000 draws, `random.Random(20261214)`) gave 0 draws with Pearson χ² ≥ the observed 76.99 (largest
draw 74.67), p = (0 + 1) / (20,000 + 1) ≈ 5.0 × 10⁻⁵, so "more uneven than binomial scatter" stands. Script
`scripts/posthoc_plan_heterogeneity.py` with `scripts/run_plan_heterogeneity.sh` (committed and pushed alone as
`5b77903` before the run), output and log `results/posthoc_plan_heterogeneity_r7.{json,log}`; the χ² fields match
`results/posthoc_plan_heterogeneity_r6.json` exactly (r6 file not rewritten).

### Two external onset fixtures

Liam Welsh (lcww1), Turmite Highway Atlas. Both runs start on a blank plane at (0, 0) facing north. Clocks count completed moves before departure. Coordinates here use this repository’s east/south frame.

| Rule in this runner | Period | Drift | First position | First pose | First full event | Atlas record and period trace |
|---|---:|---|---:|---:|---:|---|
| `RLLRLRLLRLRR` | 308 | (−2, +2) | 501,869,307 | 501,869,308 | 501,869,324 | [Mirrored atlas rule](https://github.com/lcww1/turmite-highway-atlas/blob/23786f9438032df2bbf0f452f8ab4bc7c3b3c11b/rules/12/LRRLRLRRLRLL.md) · [Trace](https://github.com/lcww1/turmite-highway-atlas/blob/23786f9438032df2bbf0f452f8ab4bc7c3b3c11b/data/traces/LRRLRLRRLRLL.csv) |
| `LLRLLLLRLLRLLRRR` | 2,788 | (−8, +8) | 126,542,106 | 126,542,107 | 126,542,108 | [Atlas rule](https://github.com/lcww1/turmite-highway-atlas/blob/23786f9438032df2bbf0f452f8ab4bc7c3b3c11b/rules/16/LLRLLLLRLLRLLRRR.md) · [Trace](https://github.com/lcww1/turmite-highway-atlas/blob/23786f9438032df2bbf0f452f8ab4bc7c3b3c11b/data/traces/LLRLLLLRLLRLLRRR.csv) |

The last failed P308 comparisons pair each departure with the one 308 moves later.

| Quantity | Last failing move | Observed pair |
|---|---:|---|
| Position | 501,869,306 | (−639, −175) to (−639, −173) gives (0, +2). The highway requires (−2, +2). |
| Pose | 501,869,307 | Positions now differ by (−2, +2). Incoming headings are east and west. |
| Full event | 501,869,323 | Both heads face east at translated positions. The reads are 11 and 0. Both turn right. |

Run from the repository root:

```sh
uv run --frozen python experiments/active/2026-12-highway-exact-footprint/scripts/check_atlas_onsets.py
```

Each fixture starts one move before the first periodic position. Each comparison records `[x, y, incoming heading, read colour]` at the failing move and one period later, with headings numbered north, east, south, west from zero. Its hexadecimal rows store the starting colours needed by the short lead-in and the periodic read footprint. Missing cells are zero. Method B certifies motion from the pose onset and exact colours from the full onset. The preceding pair of translated positions extends the motion result back one move. To regenerate the source checkpoints from blank with this branch’s Rust reference walker:

```sh
cargo run --release --locked --example highway_exact_footprint_trace -- RLLRLRLLRLRR - 0 0 0 501869324 - 501869306,501869324 308 dumps/atlas-p308
cargo run --release --locked --example highway_exact_footprint_trace -- LLRLLLLRLLRLLRRR - 0 0 0 126542108 - 126542105,126542108 2788 dumps/atlas-p2788
```

P308 uses the whole-word mirror of the atlas literal, whose east/north drift is (+2, −2). P2,788 uses the same literal as the atlas, whose east/north drift is (−8, −8).

### Shared RL certificates · 2026-12-25 12:21 NZDT

Regression plan written before local replay. The published answers were already visible.
[Discussion](https://github.com/nasqret/langton/issues/1) and
[format](https://github.com/oliverboersma/langtons-ant-4x4/blob/c09b942eca309b42155520e734fb7dbe9d6dfb76/certificates/FORMAT.md).
Use Method B unchanged on deterministic, sparse, unbounded RL boards. No random seeds.

* Expect all nine [Baris Ari examples](https://github.com/barislabs/langtons-ant-highway-certificates/blob/6fc0e69b4950975d86c39873eecfaa5653de3b6c/window/interop-24/samples.json)
  to certify at their supplied T with first pose onset T, including the exception at 87,519.
  Expect a later T to give the same onset. Reject a wrong shift and an obstacle on the future path.
* Expect blank (north) to give first position 9,976 and first pose 9,977. Reject T = 9,976.
* At [Peiyuan Cai's start](https://github.com/Peiyuan-Cai/langton-ant-spiral-12/blob/b0007b39cd980a59b46b1d0194fa29df2045ddce/seed.json)
  expect (33,4) east in north-positive coordinates at 17,393 and the first two double laps of
  [§2](https://github.com/Peiyuan-Cai/langton-ant-spiral-12/blob/b0007b39cd980a59b46b1d0194fa29df2045ddce/paper/main.tex)
  to end four cells farther east each, after 4,536 and 5,048 moves respectively.
  Reject a 104-step highway claim there. Rejection at one time cannot prove aperiodicity.

Index at `de818dd1d193580089bdfe5ceeb354ad03c3d71e`. Listed the entries, checked membership and ran
`rg -il 'interop|Cai|period.?104|spiral|footprint|RRRLL\b|ising model' notes/pruning-index/entries`.
Only `NR-20261026-wall-vs-memory-no-wall-porous` matched (a longer word ending in RRRLL).
Its 48 fresh-turn noise runs have a different model and objective. No match for certificate
interoperability or Cai's spiral. Run all fixed fixtures, exclude none. No rule search or new fit.

**Replay at `1ec3703` after registration `9d0234e`.** All five tests passed, including 9/9 published
pose onsets and their late copies at T+105. Blank gives 9,976 for position and 9,977 for pose.
The obstacle ten periods ahead fails the all-future test. The spiral prefix matches.
Run the tests or check a single certificate from the [external fixtures](fixtures/README.md) from the repository root.

```sh
uv run --frozen experiments/active/2026-12-highway-exact-footprint/scripts/test_rl_certificate.py -v
uv run --frozen experiments/active/2026-12-highway-exact-footprint/scripts/check_rl_certificate.py certificate.json
```

Supply a JSON object with `ant`, `heading`, `black`, `T`, `shift` in east/north coordinates.
The nested `certificate` object of any sample is such a file. T counts completed moves.
Both y coordinates and drift y change sign. The incoming heading number stays fixed.
We check every pair of departures 104 apart starting before T, then require the claimed
drift, closed heading and Method B colour certificate from T onward. For RL, matching
incoming and outgoing headings determine the read. The pose onset therefore also starts
the exact colour trace. The position at the preceding move already matches by stepping
back along the matching heading. Its own incoming heading can still differ.
This explains the one-move difference from `tests/onset.rs`.

### Cai fold regression · 2026-12-25 12:24 NZDT

Added after checking the prefix. Before evaluating the fold locally, expect all 2,264 label
sets in Cai §2 to pull back exactly, 1,600 distinct sites in the first double lap, 283 initial
discrepancies and 361 distinct forward images of them, none in the first read set. Expect
turn seven of V and W1 to differ. All targets come from the paper. Use the same seed and
first two double laps above. This checks the published arithmetic independently of the
upstream program. It does not replay Lean.

Index `1ec3703939d2dfb39ccf62f4f0d77ed8920946a9`, query `rg -il 'Cai|spiral|fold|double lap' notes/pruning-index/entries`.
Incidental matches NR-20261022-additive-laws-order-blind, NR-20261025-crawler-window-single-letter,
NR-20261028-excursion-score-compact-d-calibrators, NR-20261218-bounded-passage-delays,
NR-20261224-contour-traffic and NR-20261224-fixed-exit-disk. None covers a growing RL double lap
(checks of additive laws, blob mutants, calibrators, uniformly bounded passages or boundary statistics).
Run the single published seed, no exclusions.

### Why the spiral keeps working

[Peiyuan Cai's proof](https://github.com/Peiyuan-Cai/langton-ant-spiral-12/blob/b0007b39cd980a59b46b1d0194fa29df2045ddce/paper/main.tex)
builds on [Benjamin Gundersen's counterexample](https://hexagonmath.org/2612.04270v1)
and [offroad-ant's construction](https://github.com/gtjmpaamgdgtpdj/langton-ant-97/tree/f02fb32c62cf7a0e931552ffb3171c3bc4741d56).
Twelve is an upper bound on the minimum number of black cells. The proof concerns this
prepared start. The blank RL trajectory still has its certified highway.

Reproduce the finite part at `dbeba6aba127eda3ae8f011931c47830fae15395` from the repository root.

```sh
uv run --frozen experiments/active/2026-12-highway-exact-footprint/scripts/check_cai_fold.py
```

The checks passed on 2026-12-25. Each of 16 segments contains copies of a common
32-turn word V followed by a fixed bridge. Double lap m adds m copies in each segment.
The first starts at (33,4) facing east after 17,393 moves. V preserves heading and moves
four units sideways. Thus the endpoints are affine in m and the first two laps determine
the start of every proposed lap, (33+4m,4) facing east. The duration is 4536+512m.

Here is the mathematical step between the computation and the conclusion, following §§2–3.

1. Fold each coordinate outside the fixed intervals four cells inward.
   Give each offset within a segment's V one label across copies, and each bridge step
   its own label. For all 2,264 labels, the second set of sites equals the full inverse
   image of the first. Each coordinate of a label ranges over an interval within one
   residue class mod four (possibly a singleton). Under inverse folding the lower and
   upper endpoints each keep moving by the same increment, since they stay on the same
   side of their respective cut. These affine endpoints agree with the proposed ones
   at m = 0 and 1, hence always. Within a repeated run the copy-index shift for visits
   to one site is fixed by its displacement under folding and the run's start shift.
   So order is preserved too.
2. Let B0 and B1 be the boards entering the first two double laps. B1 differs from
   the pullback of B0 at 283 sites. The union of **positive** forward iterates of these
   sites under the fold has 361 elements, disjoint from the first 1,600 read sites.
   A future read at a differing site would fold back into that intersection.
3. On all sites still to be read, corresponding colours agree at entry. Each site
   receives the same ordered turns as its folded partner, hence the same number of
   flips. Agreement persists on the remaining future footprint. Induction gives
   the proposed walk. For any putative eventual period P, take a sufficiently late
   lap with at least P initial copies. The seventh turn of the first bridge differs
   from the turn 32P moves earlier in V. This contradicts periodicity.

The [upstream Lean theorem](https://github.com/Peiyuan-Cai/langton-ant-spiral-12/blob/b0007b39cd980a59b46b1d0194fa29df2045ddce/lean/Counterexample.lean)
is external. The script checks the finite premises of the written argument. No local Lean replay
or falsification-harness run. No claim about the prevalence of these starts.

**Link to Q23 and Q24.** For n colours, equal entry phases and identical ordered visits still
suffice, since both phases advance by the same count mod n. This is stronger than agreement
of turns when several phases turn alike. A candidate fold for the two observed octagonal
spirals would have to handle the diagonal runs, seams and all phases of the revolution clock.
Neither a timing fit nor a high fraction of matching band cells establishes those conditions.

## Finite colour exceptions · registration 29 December 2026, 06:52 NZDT

Separate instrument check following notes/ACTIVE.md, drafted before code
and execution. The six differences in results/posthoc_transfer.txt are
known targets. This cannot rescue T2 or count as independent confirmation.

Given a finite board, pose and P, infer the eventual word from the
geometry of the first P moves alone. Predict that every translated pose
plan with nonzero drift on a finite-support board admits exactly one
eventual colour per phase and only finitely many exceptional (epoch,
phase, actual colour) triples. Require the same turn even at an exception.
Verify the proposed certificate independently by constructing the board
required by the unmodified word, then accounting for every visit to
every initially different cell. Reject any incomplete or inaccurate list.

1. Gate on Ke's RL board at 182 (embedded seed, east, y down, P=104).
   Expect zero exceptions. Also lift its colours literally to RLRL.
   Adding two modulo four preserves every turn, even on revisits.
   Test all distinct first-period read cells individually with this edit.
   Require at least one multiply read edit and exact agreement on every
   exception with plain replay over 32 periods, then strict Method B at
   that boundary. A changed parity at the starting cell must invalidate
   the original plan. Include a +2 edit on phase zero's ray at epoch
   10^12, verified by translation arithmetic without long replay.
2. Only after the gate, regenerate the two original RRLLRRLLLRLR dumps
   from blank north, grid 8192, times 38953574 and 38965020, P=118.
   Require original SHA-256s. Generate from K=3 without K=100 input.
   Expect drift (1,-1), eventual word equal to K=100, exceptions only at
   phase 94, epochs 16,21,23,24,32,33, reading 1 instead of 0. Compare
   every read and pose over 97 periods with ordinary replay, the whole
   ending board and pose with K=100, then check strict periodicity there.
   Reject deleting any triple, substituting a wrong colour, adding a
   spurious triple, duplicating one or changing the eventual word.
   Derive the first offset after which the P-shifted reads always agree.

Stop at a failed gate or this one transfer. Deterministic, no sampling,
no census, new starts or classification. One CPU run, 900 seconds for
the dumper and 300 for Python checks, excluding build. No new fit.

Pruning index at b57238262f8128e2b80f03a9d81a8bd6370bbee1, files and
membership predicates reviewed. Ran `rg -il 'RRLLRRLLLRLR|colour.exact|exact footprint|highway persistence|phase.dependent exception' notes/pruning-index/entries`
(no matches), then added `|\bRLRL\b|\bRL\b` for controls.
NR-20261022-additive-laws-order-blind concerns additive invariants,
NR-20261028-wall-vs-memory-bounded-random-fresh-compact concerns random
fresh turns (timing amendment only). Neither covers exact deterministic
reads. Run all listed cases, exclude none. No family pruning.

### Why a finite list suffices

Fix a starting pose, period P, nonzero drift v and a finite-support
board on a blank plane. Suppose the poses repeat up to translation
from this checkpoint, including the heading at the join. For a fixed
P and checkpoint the colour sequence has a unique representation by
an eventual word and a finite list of substitutions at individual reads.

Group the P read positions modulo **integer multiples of v**. In one
group write each position as b + mᵢv, with a common representative b.
At b + sv phase i occurs once, at epoch k = s − mᵢ, provided k ≥ 0.
Thus the chronological visit list there is the list sorted by (−mᵢ, i)
with a prefix removed. Beyond the largest mᵢ no prefix is removed.
Beyond the finite board support the initial colour is zero too.
Hence the eventual colour at phase i is its zero-based rank in the
full list modulo the number of colours. Every phase occurs infinitely
often, so no other eventual word can work.

[Generation](scripts/colour_exceptions.py) needs only the first P moves.
Check the rank colours give those same turns, then inspect the short
range from the smallest mᵢ up to but excluding the largest, and each
initially marked site in the group. Record the actual colour on every
discrepant visit. If even one turn differs, reject the pose plan.
Otherwise induction on updates gives the proposed path and colours.
The work does not scale with the distance to an isolated mark.

For a second construction, put the length of the removed prefix modulo
the colour count at every site with a nonempty shortened list. This
finite board realizes the rank word from the outset. The verifier
instead obtains that board via Method B's prior-visit thresholds and
checks the strict word on it. It rebuilds the geometry from the supplied
word and checks closure and drift. On any other board, each cell's
initial colour difference persists modulo n through **all** its reads
as long as the turns agree. Solve for every hit of every changed cell
on the proposed rays, reject a changed turn and compare the sorted
triples exactly. This proves sufficiency by induction and necessity
by the first disagreement. At most P reads per changed cell can occur.
Infinite support or zero drift would defeat the finiteness argument.

For the fixed P, the first offset of a strictly periodic suffix is zero
for an empty list, otherwise one past the final exceptional read. That
last read disagrees with the read P steps later and every subsequent
read agrees with its own successor at lag P. This gives no earlier
pose onset or minimal period.

### Replay and outcome · 29 December 2026

Registration [3efeb2b](https://github.com/timClicks/turmite-autoresearch/commit/3efeb2b7f87ec8ae6601e9a76ed0477b55c1bb5d)
preceded implementation. The [first run](results/exceptions/provenance.txt)
used b4bf7e3955eaaf3062e5b5f3e1e36e79a7fd4404. From the repository
root with a fresh CARGO_TARGET_DIR, run the following (Windows adds
.exe to the binary name). The runner uses a temporary dump directory
and writes only to scratch/exceptions. Compare certificate.json with
[the saved result](results/exceptions/certificate.json). The log includes
machine details, UTC times, file hashes and worktree status.

```sh
uv sync --frozen
cargo build --release --locked -j 2 --example highway_decider_dump
E=experiments/active/2026-12-highway-exact-footprint
uv run --frozen "$E/scripts/check_exceptions.py" "$CARGO_TARGET_DIR/release/examples/highway_decider_dump"
cmp "$E/scratch/exceptions/certificate.json" "$E/results/exceptions/certificate.json"
```

The [runner](scripts/check_exceptions.py) invokes
`highway_decider_dump RRLLRRLLLRLR 38953574,38965020 118 8192 SCRATCH`
only after the controls pass. To verify a saved certificate separately,
load the matching sparse board from the first dump with
`anchor.load_decide().load(path)["cells"]`. With the scripts directory
on the import path and t equal to the JSON transfer object, call
`colour_exceptions.verify(t["rule"], board, t["pose"], t["period"], t["drift"], t["certificate"])`.
This checks the supplied claim against that board. Establishing the
board's origin separately requires the blank-start replay.

* **Gate passed.** Ke's two-colour port required zero exceptions.
  Keeping the same literal seed colours **at 182** under RLRL required
  eleven. All 40 single-site edits agreed with direct simulation through
  32 periods and a strict tail check. Of those cells, 34 were visited
  more than once. The changed parity was rejected. At the distant edit,
  three of the five additional reads actually occur one epoch before
  the targeted phase-zero visit. This last control was arithmetic only.
* **Transfer passed.** Both dump hashes matched the pilot. From K=3,
  pose (−89, −181, south), drift (1, −1), all six exceptions are 1 for
  0 at phase 94 (both R), epochs 16, 21, 23, 24, 32 and 33. All ten
  corrupt certificates were rejected. Ordinary replay matched all
  11,446 poses and reads, the full K=100 board and end pose, and the
  eventual word checked strictly there. Last exception at offset
  33 × 118 + 94 = 3,988, so the strict 118-step read suffix starts at
  **38,957,563** updates, counting the initial read as time zero.

One deterministic archival case, selected for a known discrepancy.
No sampling uncertainty or prevalence estimate. T2 still fails for the
unmodified word. The extra information is an exhaustive certificate for
the intervening reads, without requiring a later snapshot to generate it.
No falsification-harness run or inference about other starts.

## Census comparison registration

Drafted 2026-12-29 11:36 NZDT after reading the old decider README and
code, before inspecting census rows or executing this extension. Commit
time governs. The user requested the next step in notes/ACTIVE.md.
The earlier archive reported 568/571 rectangle passes at K=3, two more
by 10 and the last by 100. The transfer and its gain of 35 are known.
These are calibration facts, never new predictions.

Pruning preflight at 1533c445f0ad9df7df4472f76e591773f5267311.
Read notes/pruning-index/README.md, listed entries and checked titles and
membership predicates, including the two new driven-square exclusions.
`rg -il 'RRLLRRLLLRLR|colour.exact|exact footprint|strip refusal|highway persistence|confirmed_v2|confirmed_1B|translated.cycler|census highway' notes/pruning-index/entries`
gave no matches, hence no candidate IDs. The broad bounded-passage and
positive-speed exclusions concern nonperiodic escapes. The additive-law,
forced-row, growth and forecast tests do not address persistence from
these specific boards. Run every confirmed_v2 highway in the archived
decider frame, no equivalence or outcome filter. The unconfirmed rows,
separate 1B and later panels are outside that frame.

**Fixed panel.** Reproduce [the archived comparison population](../../archive/2026-10-highway-decider/README.md)
at 1533c44. Use every literal confirmed=true row in
experiments/archive/2026-10-census-sweeps/results/confirmed_v2.csv
(expected 571 unique rules), blank north at the origin, y down, archived
P, drift and onset, no random seeds. Save the input manifest and reasons.
Check the rule set and parameters against the archived decide_all.csv.
No new search, reserved inputs, model fit, perturbed start or harness claim.

**Comparison.** At t = onset + K P check K = 0,1,2,3 for every rule and
continue in unit steps through the first rectangle success if later.
Use the first known passing K in the archive only as an upper bound
(38 suffices for the previously scanned transfer). No interpolation
between sparse checkpoints. The rectangle theorem propagates a success.
Primary per-rule measure is first rectangle K minus first translated
pose K. Also report the gain for strict reads. For every refused K
separate (i) already strict, (ii) pose with nonempty finite exceptions,
(iii) no pose certificate. A pose includes incoming heading, as in
Method B. Also count literal translated positions without requiring
the first heading. Give same-K counts for 0 through 3, all refusal
pairs and distinct rules. Report by number of distinct colours in the
eventual period, including full versus partial alphabet and the joint
table with rule length. Epochs on the same rule are dependent.

**Predictions.** A strip may be dirty where the ant never reads,
especially at the first complete lap. On the 570 other rules, excluding
only RRLLRRLLLRLR from these predictions, I expect (P1) at least one
strict gain in the sense of earlier pose acceptance, and (P2) more than
half of the pose winners to have an empty exception list at their first
pose K. No winners makes P2 uninformative. Report exact counts, no
sampling errors or population extrapolation. A failure is specific to
this finite comparison. The number of other exception cases is open.

**Gates and budget.** First repeat the existing controls and the known
transfer (six phase-94 substitutions from K=3, old first K=38). Use
the existing release highway_decider_dump, grid 8192, oracle after P
on every checked snapshot via the unchanged archived decider. Check
successive boards and poses by direct replay. Compare the finite
exception generator against a separate all-future argument, namely
ordinary replay to the first passing rectangle and translation from
then on. Check Method B on early refused poses with P ≤ 512. Require
agreement and archive K=3 reproduction. Stop and investigate on a failed
gate, missing dump, disagreement or timeout, never silently drop a row.
Three CPU workers at most, 30 minutes excluding build, each rule
checkpointed with a .done marker, deterministic input order. No new
controls selected from the outcomes. Stop with this table.

### Census reproduction

Registration [c62d62b](https://github.com/timClicks/turmite-autoresearch/commit/c62d62b5460b0b30a2bd47432eb4b0c933659a48)
was committed at 11:36:39 NZDT on 29 December. Input inspection followed.
The first execution began at 11:39:15 NZDT with a clean tree at
[6f75925](https://github.com/timClicks/turmite-autoresearch/commit/6f759250aeb24a17778167f110caa722431287b6).
From the repository root, set CARGO_TARGET_DIR to a fresh build directory.
On Windows the executable ends in .exe.

```sh
uv sync --frozen
cargo build --release --locked -j 2 --example highway_decider_dump
E=experiments/active/2026-12-highway-exact-footprint
uv run --frozen "$E/scripts/census.py" "$CARGO_TARGET_DIR/release/examples/highway_decider_dump" --workers 3
```

The [driver](scripts/census.py) prints a cache key made from input,
program and binary hashes. Compare the CSV and JSON files in
`$E/scratch/census/<key>/output/` byte for byte with
[results/census](results/census/). Restart with the same command to
reuse completed per-rule markers. Changing a worker count preserves
row order. UTC timestamps, Git status and local tooling in
[provenance.txt](results/census/provenance.txt) describe this run only.
Dumps are temporary. Per-rule calls use
`highway_decider_dump RULE TIMES P 8192 DIR` with comma-separated update
times. Include every integer K through the first archived acceptance,
capped at 38 for the known transfer. Analyse through the first success
or K=3, whichever is later.

**Why the scan can stop.** At a rectangle success, all later laps
are translates of this lap, including its reads and its rectangle.
The overlap and leading edge conditions translate too. A future strip
cell outside the next rectangle cannot have been written in any earlier
lap, since the translates containing a given point form an interval
of epochs. Thus the strip remains clear. The scan does not assume
that a failure persists until the next archived grid point.

**Independent check.** Align each earlier lap with the certified tail
by subtracting the known drift per lap. From K onward, all positions
agree exactly when all remaining aligned positions agree. Require the
incoming headings too for a pose certificate. With matching poses,
list every read differing from the terminal word. Nothing after the
terminal lap can add another discrepancy. This checks the generator
without its visit-rank calculation. Strict means pose with zero
discrepancies. In particular the word inferred from the first lap
alone can fail. The number of colours is the cardinality of the
eventual word's alphabet, excluding exceptional reads.

The archived checker compares the configuration after P moves with
Rust reference::Ant from each dump by pose, nonzero count and hash.
The Python replay also compares the entire next board with the next
dump wherever available. These checks condition on the original
blank-start simulator. They do not independently replay every prefix
from zero on the sparse ant or attack any claim about other starts.

### Census results

**53 of 571 rules gained an earlier pose certificate.** Of these 53,
49 already repeated the exact colours. Four needed finite exceptions
to describe all reads at that same checkpoint. Requiring strict
colours still beat the rectangle on 50 rules, since the original
transfer becomes strict one checkpoint before its rectangle passes.

[Same-K comparison](results/census/paired.csv) on the
[fixed panel](results/census/manifest.csv). K counts complete periods
after the recorded onset. The last three columns partition refusals.

| K | Tested | Rectangle refused | Strict already | Pose with exceptions | No repeating pose |
|---:|---:|---:|---:|---:|---:|
| 0 | 571 | 571 | 0 | 0 | 571 |
| 1 | 571 | 53 | 49 | 4 | 0 |
| 2 | 571 | 9 | 8 | 1 | 0 |
| 3 | 571 | 3 | 2 | 1 | 0 |
| All checked pairs | 2324 | 673 | 63 | 39 | 571 |

At K=0 **positions alone already repeat for all 571**. The heading
entering the first square differs. This is why Method B refuses that
pose. One move later the incoming heading is fixed by the preceding
displacement, so the actual pose delay is one move. K=1 is simply the
first positive whole-period checkpoint. The 571 clause-a refusals
should never be counted as dirty strips. Among the 102 remaining
refusals (clauses b–d), every pose was certified. Counts by K above 3
can be reconstructed from [the per-checkpoint rows](results/census/steps.csv).

[Registered predictions](results/census/summary.json), excluding the
known transfer only here. **P1 held** with 52/570 earlier poses.
**P2 held** with 49/52 already strict at their first pose checkpoint.
The 52 gains total 65 periods. Adding the known transfer adds 37 more,
giving 102 periods across 53 rules. A period has a different length
on different rules. These totals count refused checkpoints, not time
saved by computation or independent replicates.

[All substitutions](results/census/exceptions.csv) use zero-based
phase and K relative to the archived onset. For the three new cases
one read in the first complete lap starting at K=1 is exceptional.
Each becomes strict at K=2 when the rectangle also passes.

| Rule | P | K and phase | Stable → actual | First strip K |
|---|---:|---|---|---:|
| RLRLLLRLL | 172 | 1 at 159 | 4 → 5 | 2 |
| RRLLRRRLRLL | 62 | 1 at 0 | 0 → 1 | 2 |
| RRRRRLLRLLRL | 110 | 1 at 3 | 3 → 4 | 2 |
| RRLLRRLLLRLR | 118 | 19, 24, 26, 27, 35, 36 at 94 | 0 → 1 | 38 |

The last rule alone accounts for 36 of the 39 refused checkpoints
with nonempty lists. Its first strict K is 37. The previous gain
of 35 periods was measured from K=3. The other two K=3 refusals,
RRLLLRRLRLRR and RLRLRLLRLLLR, pass the rectangle at K=4 and 7
respectively, both strict from K=1. See [all four clocks](results/census/rules.csv).

**Colour coverage.** Among plans reading all n colours, 49/355 gained
earlier poses and four needed exceptions. Among plans reading fewer
than n, 4/216 gained earlier poses and none needed exceptions. The
[breakdown](results/census/strata.csv) includes exact colours read
and the joint split by n. No wins among the 131 plans reading six
colours. Shared prefixes, length and shape could account for the
contrast. No causal or family-wide claim.

All 2324 oracle checks passed, including agreement with the archived
K=3 clauses. No disagreement with direct reconstruction or in 587
additional Method B checks. No incomplete rows or new fit. Exact
enumeration of this selected panel gives no between-seed uncertainty
estimate. These counts do not extend to later panels or other seeds.
