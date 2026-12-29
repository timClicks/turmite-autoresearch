# Do ants need a heavy tail in their departure counts?

## Question and registered prediction

Registered 2026-12-30T08:53:22+13:00, starting git revision `6c0d87c942c51828ff31647ab75e5a8447cfa66f`. Drafted and to be committed before implementation and measurement; not run on data before registration. Commit and first-execution times are recorded separately in git and provenance logs.

[The 29 December note](../../../notes/cube-root-hypothesis.md#29-december-2026--a-ceiling-on-width) proposes a sufficient pair of bounds for area growing as t^(2/3). Let τ(A) be the first arrival at the A-th distinct cell, counting the origin at time zero. During [τ(A), τ(2A)), count departures D at each of the 2A cells discovered by the end. The final newly discovered cell has zero departures. The proposed bounds are: at least δA cells have at least c√A departures, and the j-th largest count D_(j) ≤ C√A (A/j)^p for some p<1. The upper envelope allows a few extremely busy cells. Does that extra freedom appear necessary for ants, and do the oldest cells continue to receive visits?

Mechanism: a well-mixed, compact territory spreads departures over old and new cells. Both typical and extreme departure counts then scale as √A, which would make the simpler p=0 envelope the natural proof target. Competing explanations: a few hotspots accumulate a growing share (requiring p>0), or activity moves outward and abandons the oldest interior (the bulk still grows, but old cells go quiet).

Define ranked counts over all 2A cells, including zero counts:
- B = D_(A/2) / √A: at least A/2 cells, have at least B√A departures.
- U_p = max over 1≤j≤2A of [D_(j)/√A] / (A/j)^p, for p = 0, 1/4, 1/2, 3/4.
- G = [τ(2A)−τ(A)] / A^(3/2).
- O = (mean departures of the first A/4 discovered cells) / (mean departures of all 2A cells). Uniform occupation gives O=1.
- Z = fraction of cells with zero departures; N = fraction of time spent on cells discovered during this band; top = fraction of time on the A/64 busiest cells; box = max bounding-box width and height divided by √(2A). These and intermediate bands are descriptive.

Record every band A = 2^10, 2^11, …, 2^17. Compare early A=2^12 with late A=2^17, a 32-fold increase. For each target rule use equal-start means over starts that complete the whole run. For each rule:
- **P1, bulk:** B_late/B_early ∈ [2/3, 3/2].
- **P2, strong upper bound:** U_0,late/U_0,early ≤ 3/2.
- **P3, oldest cells remain active:** O_late ≥ 1/2 and O_late/O_early ≥ 2/3.
- **P4, consistent total time:** G_late/G_early ∈ [2/3, 3/2].

Each prediction is supported for the panel only if it holds for at least five of the six target rules. If fewer than five starts per rule finish, that rule is inconclusive; if fewer than five rules are supported, the panel verdict is inconclusive unless even counting all inconclusive rules as passes could not reach five. Otherwise a prediction that misses its threshold fails. Report every rule, sample SD between starts at each band, SD of paired per-start ratios, and the number of individual starts satisfying each criterion. Bands within a start are dependent. Undefined ratios (zero denominators) fail.

If P2 fails, report descriptively whether the p=1/2 envelope ratio stays ≤3/2; this does not rescue P2. Finite windows cannot establish or refute asymptotic bounds. No classification as chaotic or highway is claimed.

Targets: the six rules in `experiments/active/2026-12-fixed-exit/rules.txt`: `RLLLLRLLRLRL`, `RLLLRRLRRRLR`, `RLLRRLLLLLLL`, `RLRLLLLLLRLR`, `RLRLRLLL`, `RLRLRRL`. Each uses `PatchedAnt`, radius 2, seeds 20261230201..20261230206, starting at the origin facing north. Patched cells count as discovered only on first arrival. Controls: rotor and simple random walk, seeds 20261230101..20261230106; descriptive blank north starts of RL and RRLLR. The slow RRLLR control is expected to hit the cap; retain its partial bands. No noise.

The additive F2 conservation laws were checked before registration with `uv run --frozen experiments/_lib/lawmod.py RLLLLRLLRLRL RLLLRRLRRRLR RLLRRLLLLLLL RLRLLLLLLRLR RLRLRLLL RLRLRRL RRLLR RL --family F2`. All eight have zero free dimension; the laws are modular parity, colour-clock and heading constraints. No departure-count bound follows from assuming one of them.

Calibration gates, before any target or descriptive ant control:
1. The fast tiled walker matches the reference ant, rotor and random-walk implementations at every step on small oracle cases, and an independent reconstruction of departure maps gives identical band statistics. Include patched ants using a separate sparse map. Run with PROPTEST_RNG_SEED=20261230 where property tests are used.
2. Synthetic fixtures distinguish uniform counts, a single concentrated cell, p=1/2 and p=1 rank profiles, and abandonment of old cells, matching hand-calculated values.
3. All six rotor and six random-walk runs complete all bands. Rotor G_late/G_early ∈ [1/2, 2]; random-walk G_late/G_early ≤ 1/2.
For calibration bias, compute for each run the effective area exponent between the starts of the early and late bands, log(2^17/2^12)/log(τ(2^17)/τ(2^12)), and its bias from 2/3, with between-seed SD. If any gate fails, stop before target data.

## Pruning-index preflight

- Index revision and search commands: `6c0d87c942c51828ff31647ab75e5a8447cfa66f`; listed all 38 entries and inspected titles and membership predicates. Query: `rg -l -i -e 'RLLLLRLLRLRL|RLLLRRLRRRLR|RLLRRLLLLLLL|RLRLLLLLLRLR|RLRLRLLL|RLRLRRL|RRLLR|ranked|local.time|departure counts|rotor|20261230' notes/pruning-index/entries`. A broader query adding `RL$` was discarded because it matched short substrings broadly. No hits for `20261230` in experiments, notes or blog.
- Candidate signature IDs: NR-20261025-kappa-exposure-classes-exposed-edge,NR-20261026-wall-vs-memory-no-wall-porous,NR-20261028-excursion-score-compact-d-calibrators,NR-20261218-interior-area-spread,NR-20261224-contour-traffic,NR-20261224-depth-shuffle,NR-20261224-fixed-exit-direction,NR-20261224-fixed-exit-disk,NR-20261224-later-phase,NR-20261224-profile-forecast,NR-20261224-shallow-score,NR-20261225-boundary-counts,NR-20261225-driven-rows,NR-20261225-first-contact,NR-20261225-high-frequency-stays,NR-20261225-phase-one,NR-20261225-rrllr-local-matching,NR-20261225-shift-crossings,NR-20261228-colour-gain,NR-20261228-driven-crossing-excess,NR-20261228-early-miss,NR-20261228-lr-deadline,NR-20261228-repeated-misses,NR-20261229-driven-layer-excess,NR-20261229-lr-crossing.
- Scope comparison: these records concern boundary exposure, perturbed fresh-ground turns, excursion scores, interior-area spread, fixed-exit forecasts and writes, or RRLLR crossing bounds. Their membership is limited to specified panels or driven constructions. None measures ranked departures across area-doubling intervals. The seeds here are new. RL is a blank-start highway control; no blanket exclusion of RL was found.
- Decision: run all specs; skip none; reopen none.
- Run spec and exclusions: [specs.csv](specs.csv). Included: six previously studied fixed-exit rules, with fresh radius-two patches, and controls. Excluded before any run: the six fresh rules and seeds reserved by open PR #57, and other reserved confirmation cohorts. These exclusions protect reserved inputs; they are not pruning-index exclusions.
- Compute/stopping budget: 50 runs, at most 2^29 steps each, four worker threads; stop at 262,144 discovered cells or the cap. Target runs only after every calibration gate passes. No replacements, no extension or tuning after seeing target data. Stop after scoring this single panel.

## Reproduction

Planned: release Rust example `2026-12-ranked-local-times`, reading `specs.csv`; per-run data and `.done` markers; analysis with polars under `uv`. Exact commands will be appended with the results. Output directory: `results/`.

## Results, uncertainty and limitations

Not run.

## Pruning-index outcome and next question

Pending.
