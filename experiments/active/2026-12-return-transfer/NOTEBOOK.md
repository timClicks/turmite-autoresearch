# Return transfer lab

### 2026-12-24 17:54 +1300 · 7ee1073 · intent
Read original corrections and mechanism ledger. Separate duration from frequency without fitting a cutoff. Started PROPTEST_RNG_SEED=20261224 cargo test --release --locked.

Index at 7ee107391a15b6ab7bdd7b28ebbfd3288c4457c0. Listed all 16 titles and checked predicates. git grep -ilF -f rules.txt (path relative to experiment) against notes/pruning-index/entries returned none. git grep -ilE 'first.passage|kappa|boundary return|depth.64|excursion' returned NR-20261025-{crawler-window-single-letter,kappa-exposure-classes-exposed-edge}, NR-20261026-wall-vs-memory-no-wall-porous, NR-20261027-reflecting-cup-d-calibrator, NR-20261028-{excursion-score-compact-d-calibrators,wall-vs-memory-bounded-random-fresh-compact}, NR-20261205-excursion-linear-scale and NR-20261218-{bounded-passage-delays,interior-area-spread,nine-letter-swap,seven-slow-comparisons}. None cover this objective and manifest. Closest are six-rule time-weighted quartiles and area adjustment with December seeds. The others address mutants, edge exposure, different walkers, proofs or speed. Run all original eligible rows, no pruning or reopening.

### 2026-12-24 17:54 +1300 · 7ee1073 · deviation
F2 check with lawmod.py on rules.txt hit the free-rank check at 11. uv run --frozen scripts/laws.py (experiment-relative script, repository cwd) raised the local 11 cap to three and finished. No law used to distinguish rules. No ant outcomes newly measured.

### 2026-12-24 17:57 +1300 · 670ed29 · observation
uv run --frozen experiments/active/2026-12-return-transfer/scripts/analyze.py passed synthetic shifts and archive checks. summary.json gives 45 fixed wins, 30 moving wins, 7.68% median error for doubling. rules.csv shows one fixed exception RLLLRRRLL and large B errors even with target means. Release log finished, inspect totals before signoff.

### 2026-12-24 17:58 +1300 · 670ed29 · decision
Post hoc diagnostic 2026-12-24 17:58 +1300. After seeing the pooled target oracle miss by 0.248 on RLLRRLLLLLLL, predict pooled in-band time weighting accounts for at least 90% of that absolute gap and of aggregate oracle MAE. Compare pooled D/(D+T) to sum(B)/sum(S) and to mean(B/S) on identical outcome starts. Record covariance and per-start data. Same manifest and index at 670ed29, additional grep 'pooling|time.weight|seed.weight|20261020900' hits NR-20261025-kappa-exposure-classes-exposed-edge, NR-20261028-excursion-score-compact-d-calibrators, NR-20261205-excursion-linear-scale and NR-20261218-interior-area-spread. These concern exposure classes or duration/area summaries, no matching test. Include all original eligible completed target rows.

### 2026-12-24 17:59 +1300 · c6bb36e · observation
uv run --frozen experiments/active/2026-12-return-transfer/scripts/weights.py checked 366 starts. Oracle to pooled MAE 3.16e-8 vs equal-start 0.03208, exact pooled agreement on RLLRRLLLLLLL. Post hoc diagnostic met both criteria. Reran both scripts after hashing existing outputs with Get-FileHash, five hashes identical. Release log 237 passed, zero failed or ignored. H2 fails 30/46 despite close medians. Only defer this exact panel test.

### 2026-12-24 18:01 +1300 · 8832f97 · observation
uv run --frozen experiments/active/2026-12-return-transfer/scripts/notebook.py succeeded in a clean kernel. Warnings about Windows selector fallback and local kernel transport. No new simulations. Updated mechanism ledger, blog, index and atlas. Keep the instrument active for a fresh-start check.

### 2026-12-24 18:02 +1300 · 8832f97 · decision
Atlas validation initially flagged the missing reader guide. Added the row, uv run --frozen blog/scripts/atlas.py --check succeeded and uv run --frozen blog/scripts/test_atlas.py passed all eight tests. End this secondary analysis here. The registered duration result constrains the mechanism. The moving-threshold miss and time-weight discrepancy argue for recording depth per start in a separate prospective test.
