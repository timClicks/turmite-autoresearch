# Does the shallow two-write escape mechanism transfer to fresh cube-root rules?

- **Status:** Registration only — committed before any implementation or measurement (**zero implementation code and zero ant simulations or measurements have been run on the selected rules or seeds**; `notebook.ipynb` pending implementation).
- **Initial registration:** 2026-12-25T17:11:26+13:00 (NZDT, Pacific/Auckland) / 2026-12-25T04:11:26Z (UTC)
- **Pre-implementation revision:** 2026-12-26T11:04:10+13:00 (NZDT) / 2026-12-25T22:04:10Z (UTC) — moved to `experiments/proposed/`, restored `2026-12-fixed-exit` escape windows/cap/armed launches, excluded rotation and mirror equivalence classes to draw two fresh Group B comparators, committed `scripts/select_rules.py`, and tightened P2 and S1.
- **Pre-implementation review fix:** 2026-12-27T09:05:07+13:00 (NZDT) / 2026-12-26T20:05:07Z (UTC) — restored exact 23-entry pruning-index preflight dispositions (removing 2 phantom IDs and restoring `NR-20261224-fixed-exit-disk`, `NR-20261224-later-phase`, and `NR-20261224-depth-shuffle` wording), replaced S1's underpowered point-estimate ceiling with a 90% start-bootstrap equivalence CI inside $\pm 0.03$, clarified dev-seed support vs B2 low-leverage handling, restored append-only `NOTEBOOK.md` first entry, and hardened `scripts/select_rules.py`.
- **Base commit (`origin/main` at initial registration):** `635c1182387e1b2f95c8b9ebbdae8721e030f8c1`
- **Target question:** Cube-root growth ($R \sim T^{1/3}$, visited area $A \sim T^{2/3}$) in generalised Langton's ants.

## 1. Scientific motivation and link to $R \sim T^{1/3}$

In `experiments/active/2026-12-fixed-exit/` (PR #54), local movement inside a growing territory did not slow down: across six rules at depth $m = 48$ ($\pm 16$), the diamond clock ratio stayed flat ($0.986$–$1.018$) while the chance of exiting inward rose by $8.4$–$20.3$ percentage points, and waiting to return from $64$ to $48$ accounted for $73$–$94\%$ of the extra return time. Thus, extra return time — the dynamical bottleneck behind $R \sim T^{1/3}$ — came from deeper inward excursions and harder escape rather than slower local stepping.

Follow-up intervention stages in `2026-12-fixed-exit` then found a candidate mechanism on one focal rule (`RLLLRRLRRRLR`):
1. Preserving the depth-dependent colour distribution in a randomised annulus (`D`, or the coarse independent immediate-turn profile `T`) produced a substantially larger escape decline than a pooled annulus shuffle (`P`).
2. Restricting the depth-dependent immediate-turn profile to the shallow band $d \in [25, 40]$ (`S`) recovered most of the `T - P` shift, whereas restricting it to $d \in [41, 87]$ (`J`) did not.
3. At depth $25$ (in the $25$–$32$ strip), the large-window rise in cells with fewer than three interior writes was $95.3\%$ accounted for by cells with **exactly two total writes** ($b + i = 2$, boundary departures at $d = 0$ plus interior departures at $d \in [1, 24]$), sitting at phase $2$ (`rule[2] = L`, opposite to the $7/12$ bulk `R` majority).

However, PR #54's review identified four methodological limits that prevent generalising from that single study:
- **Single post-hoc focal rule:** ten sequential stages centred on `RLLLRRLRRRLR`, chosen because it was the outlier.
- **Near-automatic comparator:** `RLRLLLLLLRLR` had a natural escape decline of only $0.024$ (and low census fill $0.7302$, with zero $b + i = 2$ mass at depth $25$), so $|T - P| \le 0.03$ could hardly fail.
- **Unreported interval on localisation share:** the $86\%$ shallow localisation ratio $(S - P)/(T - P)$ was reported as a ratio of means without paired $T - S$ or a start-level bootstrap interval.
- **Instrument & provenance gaps:** the diamond clock was only oracle-tested at width $1$, example oracle tests did not run in CI, and run wall-clock times / POSIX recipes were missing.

This registration tests whether the **depth-colour / shallow-turn / two-write boundary mechanism** transfers to a **pre-specified panel of six fresh $n = 12$ cube-root rules**, spanning both turn polarities of phase-2 opposition (Group A) and two compact (`fill >= 0.85`), non-trivial phase-2-aligned comparators (Group B), with zero rotation or mirror equivalence collisions against prior studies or within the panel.

## 2. Pre-specified rule selection criterion

Rules are selected deterministically by `scripts/select_rules.py` (verified with `uv run --frozen experiments/proposed/2026-12-fixed-exit-transfer/scripts/select_rules.py --check`) from the committed census table `experiments/archive/2026-10-kappa-rule-space/results/rules_census.csv` (2,622 canonical `blob` rules, no new simulations):

1. **Base eligibility filter (210 rules):**
   - $n = 12$, `cls == "blob"`, `bursty == false`
   - Cube-root width exponent $0.30 \le \alpha \le 0.36$ using census column **`alpha`** (not `alpha_w` or `alpha_rg`)
   - Compact territory `fill >= 0.85` (so depth $88$ is reached cleanly in $W_0$ and $W_1$ without porous fragmentation, and comparators are compact rather than sparse)
   - Moderate growth prefactor $0.40 \le \kappa \le 2.00$
   - At least $4$ maximal `L`/`R` runs in the linear rule word (`runs >= 4`, excluding two-run $R^a L^b$ families)
2. **Equivalence-class freshness exclusion (171 eligible rules):**
   - Exclude the entire **cyclic-rotation and `L`/`R`-mirror equivalence class** (up to $2n = 24$ words per rule: all cyclic shifts of $w$ and of $\overline{w}$) of all $60$ prior rules ($55$ distinct equivalence classes) from:
     - `experiments/active/2026-12-fixed-exit/rules.txt` (6 rules)
     - `experiments/active/2026-12-return-transfer/rules.txt` (48 rules)
     - `experiments/active/2026-11-late-highway-1e8-board-check/results/census_rows.csv` (12 rules)
     - `RLLRLRLLRLRR` (known late highway at $501{,}869{,}307$ steps, PR #49)
   - Exact-string freshness alone would leave $204$ rules; full rotation-and-mirror class exclusion leaves **$171$ class-fresh eligible rules** ($34$ in A1, $12$ in A2, $29$ in B1, $1$ in B2).
3. **Stratified deterministic pick:** Define the phase-2 vs bulk turn contrast $\Delta_2 = \mathbf{1}(\text{rule}[2] = R) - n_R / 12$. Sort each stratum lexicographically by rule word and pick in stratum order (A1, A2, B1, B2), requiring **6 globally distinct rotation/mirror equivalence classes** across the panel and **distinct 4-letter prefixes within each group** (preferring globally distinct 4-prefixes whenever the stratum contains one):
   - **Stratum A1 (2 rules — phase-2 `L` opposing `R`-majority, direct `RLLLRRLRRRLR` polarity):** `rule[2] == 'L'` and $n_R \ge 7$ ($|\Delta_2| \ge 7/12 = 0.583$).
   - **Stratum A2 (2 rules — phase-2 `R` opposing `L`-majority, flipped polarity):** `rule[2] == 'R'` and $n_R \le 5$ ($|\Delta_2| \ge 7/12 = 0.583$).
   - **Stratum B1 (1 rule — compact phase-2 `L` aligned with `L`-majority comparator):** `rule[2] == 'L'` and $n_R \le 4$ ($|\Delta_2| \le 4/12 = 0.333$).
   - **Stratum B2 (1 rule — compact phase-2 `R` aligned with `R`-majority comparator):** `rule[2] == 'R'` and $n_R \ge 7$ ($|\Delta_2| \le 5/12 = 0.417$).
   - *Note on lexicographic ordering & prefixes:* Deterministic lexicographic selection avoids any RNG dependence on census row order and preserves Group A identically across the pre-implementation revision. A1's `RLLLLRLRRRRR` shares the `RLLL` 4-prefix with the focal rule `RLLLRRLRRRLR`, while the other three Group A rules use distinct 4-prefixes (`RLLR`, `RLRR`, `RRRL`). In Group B, B1 (`RRLLLLLRLLLL`, `RRLL`) takes a globally distinct 4-prefix; B2 (`RLRRLLLLRRRR`, `RLRR`) is the sole class-fresh rule in stratum B2 in the census, distinct from B1's prefix and in a distinct rotation/mirror class from A2's `RLRRLLLLLLRR`.

Together, **Group A** (4 rules: A1 + A2) tests transfer across both turn polarities; **Group B** (2 rules: B1 + B2) supplies two compact (`fill >= 0.85`), equivalence-class-fresh phase-2-aligned comparators.

### Selected panel (`rules.txt`) and static algebra preflight

Static conservation-law preflight was run with `uv run --frozen experiments/_lib/lawmod.py <rules> --family F2` (pure rule algebra, no ant simulation). Five rules have `extra index = 1` (universal $n = 12$ laws only); `RRRLLLLLLRLL` has `extra index = 2` at $m = 2$ and `extra index = 4` at $m = 4$. No transport law is assumed from this check.

| Rule | Stratum | 4-prefix | `rule[2]` | $n_R$ | $\Delta_2$ | Polarity $s_2$ | Runs | Census `fill` | Census $\alpha$ | Census $\kappa$ | `lawmod F2` extra index ($m=2,4$) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `RLLLLRLRRRRR` | A1 (transfer) | `RLLL` | `L` | 7 | $-0.583$ | $+1$ | 5 | 0.9509 | 0.3364 | 0.4668 | 1, 1 |
| `RLLRRLLLRRRR` | A1 (transfer) | `RLLR` | `L` | 7 | $-0.583$ | $+1$ | 5 | 0.9578 | 0.3039 | 1.0793 | 1, 1 |
| `RLRRLLLLLLRR` | A2 (transfer) | `RLRR` | `R` | 5 | $+0.583$ | $-1$ | 5 | 0.9748 | 0.3192 | 1.7336 | 1, 1 |
| `RRRLLLLLLRLL` | A2 (transfer) | `RRRL` | `R` | 4 | $+0.667$ | $-1$ | 4 | 0.8674 | 0.3490 | 0.7011 | 2, 4 |
| `RRLLLLLRLLLL` | B1 (comparator) | `RRLL` | `L` | 3 | $-0.250$ | $+1$ | 4 | 0.8635 | 0.3384 | 0.7472 | 1, 1 |
| `RLRRLLLLRRRR` | B2 (comparator) | `RLRR` | `R` | 7 | $+0.417$ | $-1$ | 5 | 0.9344 | 0.3294 | 0.6612 | 1, 1 |

## 3. Pruning-index and seed-freshness preflight

Checked against all 31 entries in `notes/pruning-index/entries/` at `origin/main` SHA `635c1182387e1b2f95c8b9ebbdae8721e030f8c1` (re-run live from `rg` on 2026-12-27 at head `00db955c`, where the 31-entry index is unchanged).

- **All 31 entries** in `notes/pruning-index/entries/` were listed and inspected by title and scope.
- **Exact-word rule check:** `rg -w 'RLLLLRLRRRRR|RLLRRLLLRRRR|RLRRLLLLLLRR|RRRLLLLLLRLL|RRLLLLLRLLLL|RLRRLLLLRRRR'` returned **0 hits** in `notes/pruning-index/entries/` and **0 hits** in `experiments/active/`.
- **Equivalence-class freshness check:** `scripts/select_rules.py --check` verified **0 rotation/mirror equivalence collisions** with all 60 prior rules and **6 distinct classes** within the panel.
- **Seed-prefix check:** `rg '202612257' experiments/` returned **0 hits** outside this registration folder.
- **Topic-keyword check:** `rg -il 'first.exit|fixed.exit|transport|depth|escape|shuffle|profile|phase|shallow|right.turn|two writes|boundary departures|gradient|202612257' notes/pruning-index/entries` returned **23 entries**. Every match and its disposition:
  - `NR-20261224-fixed-exit-direction`: defers identical primary P1 / broad-slowing test on the original six-rule `fixed-exit` panel at $[16384, 32768)$ and $[65536, 131072)$. Here S2 checks flat diamond clock ($[0.85, 1.15]$) alongside a $\ge 0.05$ increase in deep-exit probability on six fresh rules in the larger $[49152, 98304)$ and $[110592, 221184)$ windows, so the rules and windows differ and we do not re-test broad slowing. **No exclusion.**
  - `NR-20261224-fixed-exit-disk`: defers identical joint disk-geometry $H$ forecast. Not tested here. **No exclusion.**
  - `NR-20261224-contour-traffic`: defers median relative error $\le 0.15/0.20$ for naive $b/R$ crossing-rate and $b^2/R$ time-per-site forecasts on the original 6 rules. Not tested here. **No exclusion.**
  - `NR-20261224-depth-shuffle`: defers identical prediction of a reduction by $\ge 0.05$ from shuffling separately within depth (mean original minus depth-shuffle $D \ge 0.05$; observed direction was opposite). Here P1 contrasts depth-shuffle `D` against pooled `P`, and $g(U) - g(D)$ is reported descriptively in S3 without predicting a reduction. **No exclusion.**
  - `NR-20261224-later-phase`: defers identical prediction of dominant conditional phase contribution $H > T$. Here we test the immediate-turn profile `T` vs `P` and shallow `S` vs deep `J`, not $H > T$. **No exclusion.**
  - `NR-20261224-profile-forecast`: defers uncalibrated site-profile natural-exit forecast P/Q. We do not register a natural-exit Brier/MAE forecast here. **No exclusion.**
  - `NR-20261224-shallow-score`: defers identical $0.002$ Brier-gain threshold test on `RLLLRRLRRRLR`. Not re-tested here. **No exclusion.**
  - `NR-20261225-phase-one`: defers $90\%$ phase-1 prediction at depth 1; the three-write contribution itself passed. Not re-tested here. **No exclusion.**
  - `NR-20261225-first-contact`: defers $75\%$ first-departure prediction on `RLLLRRLRRRLR`. Not re-tested here. **No exclusion.**
  - `NR-20261225-boundary-counts`: defers identical joint $90\%$ conditional write-count and $0.025$ TV-distance tolerance gates on `RLLLRRLRRRLR`; the unconditional exactly-two contribution passed. Accordingly, P3 tests the unconditional $b + i = 2$ contribution and polarity-aligned turn shift on fresh rules, while conditional shares and 12-bin TV distance are recorded descriptively in S3 without hard $90\%$ / $0.025$ pass/fail gates. **Respected; no exclusion.**
  - `NR-20261025-crawler-window-single-letter`, `NR-20261025-kappa-exposure-classes-exposed-edge`, `NR-20261026-wall-vs-memory-no-wall-porous`, `NR-20261028-wall-vs-memory-bounded-random-fresh-compact`, `NR-20261205-excursion-linear-scale`, `NR-20261218-interior-area-spread`, `NR-20261218-nine-letter-swap`, `NR-20261218-positive-speed-retrieval`, `NR-20261218-record-time`, `NR-20261218-seven-slow-comparisons`, `NR-20261224-return-transfer-moving`, `NR-20261225-driven-rows`, `NR-20261225-rrllr-local-matching`: cover single-letter flips, exposure classes, porous fresh-cell randomisation, excursion quartiles, area spread, 9-letter swaps, unbounded highway/retrieval proofs, slow-comparison rates, moving duration thresholds, driven square patches, and `RRLLR` local crossing matching. Distinct objectives and rule sets. **No exclusion; no retired signature reopened.**

## 4. Exact experimental protocol

### 4.1 Walker, board, windows, and caps
- **Walker:** radius-2 `PatchedAnt`, no noise, deterministic per-start RNG streams.
- **Board:** $4096 \times 4096$ square grid (matching `2026-12-fixed-exit`).
- **Caps:** main trajectory step cap **$2^{29}$**; per-launch replay arm cap **$2^{20}$** (matching `2026-12-fixed-exit` escape and write-count stages).
- **Paired area windows (within start):** small window **$W_0 = [49152, 98304)$** and large window **$W_1 = [110592, 221184)$** by visited site count (planned radius ratio $1.5$, matching `2026-12-fixed-exit` lines 51, 312, 406, 491 so depth $88$ has clean geometric support in $W_0$).
- **Depth definition:** $d(x, y)$ is the $L_1$ distance to the visited boundary including interior holes (boundary cells have $d = 0$). No territory growth occurs inside an interior excursion.

### 4.2 Seeds (unused, strictly separated)
- **Development / validation / depth-reach & comparator-leverage precheck seeds (never pooled into confirmation):** `202612257001..202612257002` ($2$ starts per rule, $12$ starts total).
- **Confirmation (production) seeds:** `202612257101..202612257116` ($16$ starts per rule, $96$ starts total). Untouched until all Section 7 offline oracle, dev-seed depth-reach, and validation gates pass.
- **Offline oracle / synthetic calibration RNG seed:** `202612257900`.

### 4.3 Escape launch sites and intervention arms
- **Armed passage and late-40 launch event (verbatim from `2026-12-fixed-exit`):**
  1. At each inward crossing $24 \to 40$, arm a $24 \to 40 \to 24$ passage until first return to $d = 24$. Disarm immediately on any boundary/hole jump that breaks depth continuity (per `2026-12-fixed-exit` hole-jump audit).
  2. Inside an armed $24 \to 40 \to 24$ passage, on every return to $d = 72$ after reaching $d = 88$ ($88 \to 72$), track the escape attempt through $d = 56$ to first arrival at $d = 40$ ($88 \to 72 \to 56 \to 40$, before hitting $d = 88$ again).
  3. At that first arrival at $d = 40$, freeze the exact dynamical state (board, position, heading) and measure the binary outcome: **escape = 1** if $d = 24$ is reached before $d = 88$, else **0**.
- **Per-start estimand:** For any arm $X$, let $p_0(X)$ and $p_1(X)$ be the mean escape probability over all valid launches in $W_0$ and $W_1$ within a start, and define the per-start escape decline $D_k(X) = p_{0,k}(X) - p_{1,k}(X)$ (positive means harder escape in the larger territory). Let $g(X) = \frac{1}{n} \sum_{k=1}^n D_k(X)$ be the equal-start rule mean.
- **Six ant arms + geometry walk benchmark** (all launched from the exact same saved launch states; $4$ independent seeded draws per randomised arm per launch site):
  1. `U` (**Unedited**): factual ant trajectory on the unedited tape (1 deterministic replay; must match natural outcome and elapsed steps on $100\%$ of launches).
  2. `D` (**Depth-preserving shuffle**): permute phases without replacement independently within each exact depth $d \in [25, 87]$ as sites are first read; repeated reads advance the edited cyclic clock normally.
  3. `P` (**Pooled annulus shuffle**): permute phases without replacement across the entire mutable annulus $d \in [25, 87]$, preserving the global annulus phase histogram while removing depth dependence in expectation.
  4. `T` (**Full depth-dependent immediate-turn profile**): independent-site model over 8-cell depth bins ($25$–$32$, $33$–$40$, $41$–$48$, $\dots$, $81$–$87$; note $33$–$40$ ends cleanly at $40$). Each newly read site draws its immediate turn ($R$ vs $L$) from its depth bin's empirical turn fraction, then draws a full phase uniformly from the pooled annulus phases of that turn (falling back to the pooled annulus if a turn class is absent in a bin, logging fallback counts).
  5. `S` (**Shallow-only turn profile, $25$–$40$**): uses `T` at depths $25 \le d \le 40$ and pooled `P` at depths $41 \le d \le 87$.
  6. `J` (**Deep-only turn profile, $41$–$87$**): uses pooled `P` at depths $25 \le d \le 40$ and `T` at depths $41 \le d \le 87$.
  7. `W` (**Matched isotropic random walk**): simple symmetric random walk on the frozen actual depth map from the same launch sites ($4$ independent draws per launch), serving as a pure-geometry benchmark.

### 4.4 Boundary and interior write counts (`b` and `i`) through depth 25
- On the same confirmation starts, sample the uniform area grid of **$156$ snapshots per start** at first hits of every multiple of $1024$ visited cells across $W_0 = [49152, 98304)$ ($48$ snapshots: $49152, 50176, \dots, 97280$) and $W_1 = [110592, 221184)$ ($108$ snapshots: $110592, 111616, \dots, 220160$), weighted identically to `2026-12-fixed-exit` (equal cells within snapshot, equal snapshots within window, equal starts).
- For every cell in the shallow strip $d \in [25, 32]$, track actual writes through first entry to depth $25$:
  - $b$ = number of ant departures from that cell while its depth was $d = 0$ (boundary writes);
  - $i$ = number of ant departures from that cell while its depth was $1 \le d \le 24$ (interior writes).
  - The first departure from a fresh cell counts as a write; a nonzero initial patch phase is **not** a write.
- Within each start-window, compute weighted masses for $P(b + i = 2)$, $P(i < 3)$, conditional $P(b = 2 \mid i = 0)$ and $P(b = 1 \mid i = 1)$ (dividing joint by marginal mass within start-window), the strip `R`-turn share $R_{W_0}, R_{W_1}$, the polarity-aligned shallow turn shift $s_2 \cdot (R_{W_0} - R_{W_1})$ (where $s_2 = +1$ if `rule[2] = L` and $s_2 = -1$ if `rule[2] = R`), and the 12-bin phase total variation distance $\frac{1}{2}\|\hat{q} - \mathrm{Unif}(12)\|_1$ among $i \ge 3$ cells.

### 4.5 Local transport baseline ($m = 48 \pm 16$)
- On the same confirmation starts (in $W_0$ and $W_1$), record at $m = 48$ ($\pm 16$) the per-start large/small ratio of mean diamond clock (first Manhattan displacement $16$) and raw deep-exit probability change (exact definition of `2026-12-fixed-exit`), to verify that the fresh rules sit in the same flat-local-speed / harder-escape regime.

## 5. Support, eligibility, and non-triviality gates

- **Zero replacements, full retention:** Record every start's status (complete, step-capped at $2^{29}$, escaped, replay-capped at $2^{20}$, pending). Never replace a failed or censored start; score primary contrasts only on complete eligible starts and report censored/failed counts prominently.
- **Dev-seed support check (before opening confirmation):** On dev seeds `202612257001..7002` ($2$ starts per rule), audit instrumentation and support only — depth-88 reach, launch counts under cap $2^{29}$, replay-cap rate, and $100\%$ factual `U` agreement — before opening confirmation seeds `202612257101..7116`. Do **not** use 2 dev starts to screen or swap Group B comparators on $g(U)$ (two starts carry $\text{SE} \approx 0.035$, and stratum B2 has only one class-fresh rule). Instead, confirmation behavior is fixed here: if B2 (or B1) proves unsupported or low-leverage ($g(U) < 0.05$) on confirmation seeds, S1 is scored on the remaining supported non-trivial Group B comparator (e.g. B1 alone if only B1 clears $g(U) \ge 0.05$); if neither Group B rule clears $g(U) \ge 0.05$, S1 is recorded as inconclusive on comparator specificity rather than amended post hoc.
- **Per-start escape eligibility (matching `2026-12-fixed-exit`):** Both $W_0$ and $W_1$ completed; **$\ge 100$ valid late-40 launch sites** ($88 \to 72 \to 56 \to 40$ inside armed $24 \to 40 \to 24$ passages) and **$\ge 20$ escaping passages from $\ge 10$ distinct boundary excursions** in each window; $0$ `U` factual mismatches; $< 1\%$ replay-cap truncations across arms.
- **Per-start write-count eligibility:** Complete $156$-snapshot ($48 + 108$) uniform area grid across $W_0$ and $W_1$ with at least one strip member ($d \in [25, 32]$) per snapshot. Conditional write-count summaries additionally require $\ge 0.01$ marginal window mass in the conditioning group ($i = 0$ or $i = 1$) on both sides; never impute missing conditional groups, and always score unconditional $P(b + i = 2)$ and $P(i < 3)$ on all grid-complete starts.
- **Per-rule support gate:** $\ge 12$ of $16$ confirmation starts eligible.
- **Panel support gate:** $\ge 3$ of $4$ supported rules in Group A and $\ge 1$ of $2$ supported rules in Group B (and $\ge 4$ of $6$ overall); otherwise the affected panel verdict is **inconclusive**.
- **Comparator non-triviality audit:** For each Group B rule, report $D(U)$ and $D(W)$. A Group B rule qualifies as a **non-trivial comparator** only if $g(U) \ge 0.05$. If $g(U) < 0.05$, its $|g(T) - g(P)|$ check is flagged explicitly as *low-leverage / near-automatic* and cannot be cited as specificity evidence.

## 6. Registered predictions and mandatory uncertainty reporting

Starts are the sole unit of statistical replication. Never compute SEs or p-values treating launches or snapshots as independent. For **every** reported rule-level contrast, report: equal-start mean, between-start sample SD, paired sign count ($k/n$), and (for localisation shares and the Group A vs Group B contrast) both paired differences and $10{,}000$-resample start-level percentile bootstrap $95\%$ CIs.

### Primary predictions

- **P1 (Depth-colour transfer on fresh phase-2-opposing rules):** In **$\ge 3$ of $4$** supported Group A rules, jointly:
  1. $g(D) - g(P) \ge 0.04$ with $D_k(D) > D_k(P)$ on $\ge 75\%$ of supported starts (e.g. $\ge 12/16$); and
  2. $g(T) - g(P) \ge 0.03$ with $D_k(T) > D_k(P)$ on $\ge 75\%$ of supported starts.
  *(Report A1 and A2 separately as well as pooled across Group A so polarity symmetry is transparent.)*
- **P2 (Shallow-band localisation $25$–$40$ vs $41$–$87$, tightened denominator & CI gate):** In **$\ge 3$ of $4$** supported Group A rules, jointly:
  1. Non-trivial denominator: $g(T) - g(P) \ge 0.05$;
  2. Point estimate of shallow localisation share $\frac{g(S) - g(P)}{g(T) - g(P)} \ge 0.70$ **and** its $10{,}000$-resample start-level percentile bootstrap $95\%$ CI lower bound $\ge 0.50$; and
  3. Shallow-vs-deep dominance: $D_k(S) > D_k(J)$ on $\ge 75\%$ of supported starts.
  *Mandatory reporting:* paired $T - S$ (mean $\pm$ SD, sign count) and full $10{,}000$-resample start-level bootstrap $95\%$ CI for the localisation share.
- **P3 (Two-write boundary mechanism at depth 25):** In **$\ge 3$ of $4$** supported Group A rules, jointly:
  1. $\Delta P(b + i = 2) = P_{W_1}(b + i = 2) - P_{W_0}(b + i = 2) > 0$ on $\ge 75\%$ of supported starts;
  2. Mean $\Delta P(b + i = 2) \ge 0.75 \cdot \Delta P(i < 3)$ (with $\Delta P(i < 3) > 0$); and
  3. Polarity-aligned shallow turn shift $s_2 \cdot (R_{W_0} - R_{W_1}) \ge 0.015$.

### Secondary predictions and descriptive audits

- **S1 (Phase-2 contrast specificity, tightened Group A vs Group B contrast):** Let $\bar{\Delta}_A = \operatorname{mean}_{r \in A}(g_r(T) - g_r(P))$ over supported Group A rules and $\bar{\Delta}_B = \operatorname{mean}_{r \in B}(g_r(T) - g_r(P))$ over supported non-trivial Group B comparators ($g(U) \ge 0.05$; at least one required for S1 to be scored). Jointly require:
  1. **Direct contrast with uncertainty:** $\bar{\Delta}_A - \bar{\Delta}_B \ge 0.03$, with the $10{,}000$-resample start-level percentile bootstrap $95\%$ CI lower bound on $\bar{\Delta}_A - \bar{\Delta}_B$ strictly above $0$ (resampling starts independently within each rule); and
  2. **Per-comparator equivalence bound (90% bootstrap CI):** On every supported non-trivial Group B comparator ($g(U) \ge 0.05$), the $10{,}000$-resample start-level percentile bootstrap $90\%$ CI for $g(T) - g(P)$ lies inside $[-0.03, +0.03]$ (avoiding the false-failure trap of a tight point-estimate cutoff under between-start noise while still ruling out a P1-sized effect). Any Group B rule with $g(U) < 0.05$ is reported descriptively as low-leverage and excluded from S1; if only one Group B rule qualifies, S1 rests on that comparator alone, and if neither qualifies, S1 is inconclusive.
- **S2 (Local transport baseline on fresh rules):** At $m = 48$ ($\pm 16$) across $W_0$ and $W_1$, the mean per-start diamond clock ratio lies in $[0.85, 1.15]$ while raw deep-exit probability increases by $\ge 0.05$, jointly in **$\ge 5$ of $6$** supported rules.
- **S3 (Descriptive diagnostics — no pass/fail gate):**
  - Report $g(U) - g(D)$ (mean $\pm$ SD, sign count) to check whether depth-shuffling amplifies $D$ on fresh rules as it did on `RLLLRRLRRRLR`.
  - Report the per-start binomial sampling SE floor of $D_k(U)$ alongside $g(U)$ and $g(W)$.
  - Report conditional $P(b = 2 \mid i = 0)$, $P(b = 1 \mid i = 1)$, and 12-bin phase TV distance for $i \ge 3$ cells across all 6 rules (no $90\%$ or $0.025$ pass/fail gate, respecting `NR-20261225-boundary-counts`).
  - Report `RRRLLLLLLRLL` (extra `F2` index $2/4$) explicitly alongside the other Group A rules to check whether its extra parity law produces any qualitative divergence.

## 7. Offline oracle, CI, and provenance gates (required before production)

No confirmation seed (`202612257101..7116`) may be run until **every** gate below passes and is logged:

1. **CI-wired example tests:** The Rust instrument example(s) must be executed automatically in CI (via `test = true` in `Cargo.toml` or an explicit `cargo test --release --locked --example ...` CI step), not skipped by default `cargo test`.
2. **Non-trivial diamond-clock oracle:** Compute the first Manhattan-distance hit directly offline from the full $(x_t, y_t)$ trace at **width $\ge 3$ and production width $16$** (not width $1$) on rotor, random walk, and ant fixtures, including non-collinear and recrossing paths; require **0 mismatches**.
3. **Offline depth, armed-excursion, and write-count oracle:** Direct sparse/BFS depth on rotor, RW, and ant fixtures must match streamed armed $24 \to 40 \to 24$ passages, $88 \to 72 \to 56 \to 40 \to \{24, 88\}$ attempts, hole-jump disarm, and $b, i$ write counts (verifying that nonzero initial patch phases are not counted as writes) with **0 mismatches**. Include a mutant check confirming that removing hole-jump disarm causes the oracle test to fail.
4. **Shuffle & turn-profile sampler oracle:** On synthetic toy boards and dev seeds `202612257001..7002`, verify full membership, without-replacement uniqueness, exact conditional first-draw frequencies for `D`, `P`, `T`, `S`, `J`, and $100\%$ deterministic `U` replay agreement (outcomes and elapsed steps).
5. **Thread-count invariance:** On dev seeds `202612257001..7002`, confirm byte-identical raw outputs under `RAYON_NUM_THREADS=1` vs `RAYON_NUM_THREADS=2` (or `4`).
6. **Analysis script oracle & tooling:** Write analysis scripts using `polars` (per `AGENTS.md`) with POSIX shell reproduction recipes; unit-test the scoring script on synthetic start tables with known `T - S`, bootstrap CI bounds (both localisation share and Group A minus Group B contrast), and empty conditional groups.
7. **Run provenance (per `notes/ACTIVE.md` process fix):**
   - Write the session-start entry in `NOTEBOOK.md` before the first command, distinguishing drafting, commit, and execution timestamps.
   - Record `sha256sum "$0"` and `git status --porcelain` (including untracked files under the experiment folder) in `provenance.txt`.
   - Record UTC start/end wall-clock timestamps, `git rev-parse HEAD`, binary SHA-256, and exit status in committed `results/run_times.csv` and check logs.

## 8. Fixed decision consequences

- **Pass (P1 + P2 + P3 pass on $\ge 3/4$ Group A rules, with S1 passing on non-trivial comparators):** Establishes that the shallow-band two-write depth-colour mechanism is a genuine multi-rule driver of harder escape in compact cube-root turmites across both turn polarities. Next step: register a targeted study of *how far $b + i = 2$ cells travel in depth before their third write* and connect that write-deficit rate quantitatively to the $R \sim T^{1/3}$ growth prefactor $\kappa$.
- **Partial (e.g. P1/P2 pass on A1 only and fail on A2, or P1 passes without P3, or S1 fails):** Narrows the mechanism (polarity asymmetry, multi-write rather than two-write colour memory, or non-specificity to phase-2 contrast). Index the specific failed sub-prediction in `notes/pruning-index/` and register a targeted diagnostic on fresh seeds; do not retune thresholds on `202612257101..7116`.
- **Null / Fail (P1 fails across Group A while S2 still confirms flat local speed + harder escape):** Retires the shallow two-write depth-colour profile as a general driver of cube-root slowing (concluding `RLLLRRLRRRLR` was a high-leverage outlier), indexes a negative-result signature in `notes/pruning-index/`, and pivots the cube-root investigation to Q36 occupation/turn-order or purely geometric/topological trapping mechanisms.
- **Inconclusive (panel support gate missed):** No hypothesis verdict; diagnose the support bottleneck (e.g. cap, launch count, or hole fragmentation) on the retained failure log before registering any revised design on fresh seeds.
