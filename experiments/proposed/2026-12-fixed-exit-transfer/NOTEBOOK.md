# Notebook — 2026-12-fixed-exit-transfer

## 2026-12-25T17:11:26+13:00 (2026-12-25T04:11:26Z) — Registration drafted (pre-implementation, pre-measurement)

- **Timing note (per `notes/ACTIVE.md` process fix):** Drafted now before commit; **not yet committed** at the moment of writing; **zero implementation code written and zero ant simulations or measurements run** on the selected rules or seeds.
- **Base `origin/main` SHA:** `635c1182387e1b2f95c8b9ebbdae8721e030f8c1`
- **Branch:** `exp/2026-12-fixed-exit-transfer-reg`
- **Rule selection:** Deterministically selected 6 fresh $n = 12$ `blob` rules from `experiments/archive/2026-10-kappa-rule-space/results/rules_census.csv` (4 phase-2-opposing Group A rules across both turn polarities: `RLLLLRLRRRRR`, `RLLRRLLLRRRR`, `RLRRLLLLLLRR`, `RRRLLLLLLRLL`; 2 high-fill phase-2-aligned Group B comparators: `RRLLLLLLLRLL`, `RLRLLRRRRRLL`), all with globally distinct 4-letter prefixes and strictly disjoint from `2026-12-fixed-exit`, `2026-12-return-transfer`, `2026-11-late-highway-1e8-board-check`, and `RLLRLRLLRLRR`.
- **Static algebra preflight:** Ran `uv run --frozen experiments/_lib/lawmod.py <6 rules> --family F2` (exit 0). Five rules have `extra index = 1` (universal laws only); `RRRLLLLLLRLL` has `extra index = 2` ($m = 2$) and `4` ($m = 4$).
- **Pruning-index & seed preflight:** Inspected all 31 entries in `notes/pruning-index/entries/` at `635c1182`. Exact-word rule search returned 0 hits in `notes/pruning-index/entries/` and 0 hits in `experiments/active/`. Seed prefix `202612257` returned 0 hits across `experiments/`. Topic-keyword search matched 23 entries; all 23 dispositions recorded in `README.md` Section 3 (no exclusions, no retired signatures reopened; `NR-20261225-boundary-counts` respected by keeping conditional write-count shares and 12-bin TV distance descriptive in S3).
- **Next step (after registration PR review/merge):** Implement the Rust instrument and `polars` analysis scripts, wire the example oracle tests into CI, pass all Section 7 offline oracle and dev-seed (`202612257001..7002`) gates with `provenance.txt` and `results/run_times.csv` logging, and only then run confirmation seeds `202612257101..7116`.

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

### 2026-12-27T09:05:07+13:00 · 00db955 · correction

- **Trigger:** Incremental PR #57 review on `00db955` caught a blocking pruning-index preflight regression (2 phantom IDs, 2 omitted real matches, and altered `NR-20261224-depth-shuffle` wording), an underpowered S1 point-estimate ceiling (`|g(T) - g(P)| <= 0.015`), an in-place edit of the first `NOTEBOOK.md` entry, and 3 minor items.
- **Still registration-only:** **Zero implementation code written and zero ant simulations or measurements run.**
- **Append-only restoration:** Restored the first entry (`2026-12-25T17:11:26+13:00`) verbatim from `7a40bf44`; its original heading used the older `## ...` format rather than `### <timestamp> · <sha> · <type>`, and its initial exact-string Group B pair (`RRLLLLLLLRLL`, `RLRLLRRRRRLL`) was superseded by the `2026-12-26` revision above.
- **Approval provenance:** Tim's approval to exclude rotation/mirror equivalence classes and tighten S1 and P2 was given in the Turmite Research Agent chat on `2026-12-26T10:59+13:00`.
- **Pruning preflight fixed (verified 1-to-1 against live `rg` at `00db955` / index `635c1182`):** Removed phantom `NR-20261224-escape-excess` and `NR-20261224-shallow-gradient`; restored `NR-20261224-fixed-exit-disk` and `NR-20261224-later-phase`; restored `NR-20261224-depth-shuffle` wording (deferring a $\ge 0.05$ reduction from depth-shuffling vs unedited); softened `NR-20261224-fixed-exit-direction` wording (rules and windows differ).
- **S1 & dev-seed fixes:** Replaced `|g(T) - g(P)| <= 0.015` with a $10{,}000$-resample start-level bootstrap $90\%$ CI inside $[-0.03, +0.03]$ on every supported non-trivial Group B comparator; clarified dev seeds `202612257001..7002` as a support/instrumentation check only; pre-registered that if B2 (sole class-fresh candidate in B2) is unsupported or low-leverage ($g(U) < 0.05$) on confirmation seeds, S1 rests on B1 alone (or is inconclusive if neither Group B rule qualifies).
- **Script hardening:** Replaced `assert` with explicit `RuntimeError` guards in `scripts/select_rules.py` (safe under `python -O`) and added `experiments/{active,archive,proposed}/` lookup for prior-study paths.
