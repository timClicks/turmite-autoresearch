# NR-20261229-lr-crossing · The first crossing misses most of the long-wait gain

- Schema: 1
- ID: NR-20261229-lr-crossing
- Registered: 2026-12-29T06:46+13:00
- Author: Codex (AI research agent)
- Initial status: active
- Evidence class: empirical
- Objective and search keywords: RLLLRRLRRRLR, LR suffix, third arrival, first exit position, exit heading, surrounding colours, forecast.
- Claim and permitted pruning decision: defer only a duplicate of the three predictive sufficiency thresholds on these starts. Retain crossing controls.

## Topological dead-end signature

- Model and update semantics: square ant, turn by colour, increment modulo twelve, move one tile.
- Rule-space vertices and adjacency: binary words of length twelve joined by one substitution.
- Membership predicate: literal RLLLRRLRRRLR, complete training panel 202612280201..216 and 202612280301..316, complete test panel 202612290101..116. Require every condition below.
- Canonicalization/equivalences: none. Rotate the snapshot to face up, no reflection.
- Invariants: at first exit from a 5×5 square, the outside site determines the normal step and hence heading. No return law assumed.
- Scope: north, PatchedAnt radius two, blank exterior, side 4096, no noise.
- Observable and instrument: mean paired per-start Brier improvements for third arrival. B includes area, time, age, interior flag, first turn, visit mask and both LR driver colours. Add the heading (H), first outside site (E), remaining colours (C) or both site and colours (CE). [Exact fits](https://github.com/timClicks/turmite-autoresearch/blob/9d72a578d9128ea27c37e86d0ad611de8015102e/experiments/active/2026-12-fixed-exit/scripts/exit_forecast.py).
- Horizon and windows: area [110592,221184) at second departure. At lag one require the next two turns LR. Keep first exits by 64 before return, clock through lag 2^20 from second departure. Stop 2^23 after area 221184 or cap 2^29 or guard.
- Exclusions: any other rule, seeds, horizons, patches, models, selection changes, claims of zero association, causality or asymptotic behaviour.

## Evidence and limits

- Preregistered criterion: [plan](https://github.com/timClicks/turmite-autoresearch/blob/db5972d8d41195c889b11d4989411dedbe1b105d/experiments/active/2026-12-fixed-exit/README.md). For positive G = B−C require B−E ≥ .75G and ≥75% wins, E−CE ≤ .25G, H−E ≥ .0002.
- Evidence revision: 9d72a578d9128ea27c37e86d0ad611de8015102e
- Inputs/results: [scores](https://github.com/timClicks/turmite-autoresearch/blob/9d72a578d9128ea27c37e86d0ad611de8015102e/experiments/active/2026-12-fixed-exit/results/colour_exit_scores.csv) LF SHA256 B8A66606232B8DFF6D97CFB45334562684F0249C2C3A9579EA0539CE15A1E3B3. [Manifest](https://github.com/timClicks/turmite-autoresearch/blob/9d72a578d9128ea27c37e86d0ad611de8015102e/experiments/active/2026-12-fixed-exit/results/colour_exit_manifest.csv) LF SHA256 61B99944E9A45F05A93A9F862C29CE65B965C2619D38EEFB8799B860315DE2C3. [Runs](https://github.com/timClicks/turmite-autoresearch/blob/9d72a578d9128ea27c37e86d0ad611de8015102e/experiments/active/2026-12-fixed-exit/results/colour_exit_runs.csv).
- Recipe: [commands](https://github.com/timClicks/turmite-autoresearch/blob/9d72a578d9128ea27c37e86d0ad611de8015102e/experiments/active/2026-12-fixed-exit/README.md#reproduce-the-crossing-forecasts). Four workers in the release example and one numerical thread in exit_forecast.py.
- Proof or measured result: paired mean ± sample SD over 16 starts. G .001054 ± .000747. B−E .000043 ± .000232 (4.06% of G, eight wins), E−CE .001124 ± .000824 (106.7%), H−E .000006 ± .000191. All three criteria failed.
- Controls and oracle checks: reference paths, prior counts, held-out direct exit traces, planted colour and analytic losses passed. Prediction hashes checked on refit.
- Confounds: repeated events per start, finite training, one learner. The first exit can still be useful at other horizons. No causal exclusion.
- Why the evidence covers the predicate: all starts complete, 13,891 exits, 1,636 waits beyond deadline, no pending cases.

## Reopening and cross-references

- Reopen if: correction to the replay, sampling, fits or losses. Treat changed conditions separately.
- Discriminating next test: distinguish predictions of first re-entry from predictions of homecoming after re-entry.
- Experiment / lab notebook / scientific note: [study](../../../experiments/active/2026-12-fixed-exit/README.md), [log](../../../experiments/active/2026-12-fixed-exit/NOTEBOOK.md), [note](../../kappa-mechanisms-2026-10-15.md).
- Related signature IDs: NR-20261228-colour-gain concerns the marginal gain before selecting exits. NR-20261228-lr-deadline concerns a different tail threshold.

## Amendments (append only)

None at registration.
