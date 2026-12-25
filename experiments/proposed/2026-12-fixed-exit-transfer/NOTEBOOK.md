# Notebook — 2026-12-fixed-exit-transfer

### 2026-12-25T17:11:26+13:00 · 635c118 · intent

- **Timing note (per `notes/ACTIVE.md` process fix):** Initial registration drafted before commit; **zero implementation code written and zero ant simulations or measurements run** on the selected rules or seeds.
- **Base `origin/main` SHA:** `635c1182387e1b2f95c8b9ebbdae8721e030f8c1`
- **Branch:** `exp/2026-12-fixed-exit-transfer-reg`
- **Initial rule selection (superseded by 2026-12-26 revision below):** Deterministically selected 6 exact-string-fresh $n = 12$ `blob` rules from `rules_census.csv` (`RLLLLRLRRRRR`, `RLLRRLLLRRRR`, `RLRRLLLLLLRR`, `RRRLLLLLLRLL`, `RRLLLLLLLRLL`, `RLRLLRRRRRLL`).
- **Static algebra preflight:** Ran `uv run --frozen experiments/_lib/lawmod.py <6 rules> --family F2` (exit 0). Five rules had `extra index = 1`; `RRRLLLLLLRLL` had `extra index = 2` ($m = 2$) and `4` ($m = 4$).
- **Pruning-index & seed preflight:** Inspected all 31 entries in `notes/pruning-index/entries/` at `635c1182`. Exact-word rule search returned 0 hits; seed prefix `202612257` returned 0 hits; 23 keyword matches logged with dispositions.

### 2026-12-26T11:04:10+13:00 · 7a40bf4 · decision

- **Trigger:** Overnight PR #57 review flagged a blocking window/cap regression (`[16384, 32768)` / `[65536, 131072)`, cap $2^{28}$, 80 snapshots vs stated 156), relaxed launch definition/eligibility, `experiments/active/` bucket, missing `scripts/select_rules.py`, rotation/mirror collisions on both original Group B comparators, and loose S1/P2 thresholds. Tim approved excluding rotation and mirror equivalence classes to draw two fresh Group B comparators and tightening S1 and P2.
- **Still registration-only:** **Zero implementation code written and zero ant simulations or measurements run.**
- **Folder move:** Moved `experiments/active/2026-12-fixed-exit-transfer/` $\to$ `experiments/proposed/2026-12-fixed-exit-transfer/` (matching `experiments/README.md`), updating `blog/experiment-guides.tsv`.
- **Reproducible rule selection (`scripts/select_rules.py`):** Committed `polars` script with `--check` mode using census column `alpha` (not `alpha_w`/`alpha_rg`) and full cyclic-rotation + `L`/`R`-mirror equivalence class exclusion across all 60 prior rules (55 classes). Base filter yields 210 rules, exact-fresh 204, class-fresh 171 (A1: 34, A2: 12, B1: 29, B2: 1).
  - Group A unchanged (verified 0 rotation/mirror collisions with prior rules or each other): `RLLLLRLRRRRR`, `RLLRRLLLRRRR`, `RLRRLLLLLLRR`, `RRRLLLLLLRLL`.
  - Group B replaced with two class-fresh compact comparators: `RRLLLLLRLLLL` (B1, `fill=0.8635`, `alpha=0.3384`, `kappa=0.7472`, `F2` extra index `1, 1`) and `RLRRLLLLRRRR` (B2, `fill=0.9344`, `alpha=0.3294`, `kappa=0.6612`, `F2` extra index `1, 1`; sole class-fresh rule in B2).
- **Re-verified preflights:**
  - `scripts/select_rules.py --check`: pass (0 rotation/mirror collisions).
  - `experiments/_lib/lawmod.py <6 rules> --family F2`: pass (five rules `extra index = 1, 1`; `RRRLLLLLLRLL` `extra index = 2, 4`).
  - `rg -w` on updated 6 rules in `notes/pruning-index/entries/` and `experiments/active/`: 0 hits.
  - `rg '202612257' experiments/` outside this folder: 0 hits.
- **Protocol & threshold fixes:**
  - Restored `2026-12-fixed-exit` escape windows $W_0 = [49152, 98304)$, $W_1 = [110592, 221184)$, step cap $2^{29}$, and $48 + 108 = 156$ uniform-area snapshots at multiples of $1024$.
  - Restored verbatim armed $24 \to 40 \to 24$ passage with $88 \to 72 \to 56 \to 40$ late-40 launch definition and $\ge 100$ launches / $\ge 20$ escaping passages / $\ge 10$ boundary excursions per window eligibility.
  - Tightened **P2**: require denominator $g(T) - g(P) \ge 0.05$, point estimate $\ge 0.70$, and $10{,}000$-resample bootstrap $95\%$ CI lower bound $\ge 0.50$.
  - Tightened **S1**: require direct contrast $\bar{\Delta}_A - \bar{\Delta}_B \ge 0.03$ with $95\%$ bootstrap CI lower bound $> 0$, and $|g(T) - g(P)| \le 0.015$ on every supported non-trivial Group B comparator ($g(U) \ge 0.05$), removing the permissive ratio OR-clause.
  - Added explicit dev-seed depth-reach & comparator-leverage precheck and clarified S2 vs `NR-20261224-fixed-exit-direction`.
- **Next step (after registration PR merge):** Implement the Rust instrument and `polars` analysis scripts, move folder to `experiments/active/` once measurement begins, wire example oracle tests into CI, pass all Section 7 offline oracle and dev-seed (`202612257001..7002`) gates with `provenance.txt` and `results/run_times.csv` logging, and only then run confirmation seeds `202612257101..7116`.
