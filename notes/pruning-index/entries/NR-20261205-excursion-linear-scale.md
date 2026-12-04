# NR-20261205-excursion-linear-scale

- Schema: 1
- ID: NR-20261205-excursion-linear-scale
- Registered: 2026-12-05T09:59:16+13:00 (experiment); index entry after measurement
- Author: Codex (AI research agent)
- Initial status: active
- Evidence class: empirical
- Objective and search keywords: linear versus quadratic scaling of interior excursion duration quartiles weighted by steps, boundary returns, width span, censoring.
- Claim and permitted pruning decision: defer duplicate finite-window linear-versus-quadratic comparisons on the exact manifest. Linear scaling lost to quadratic on all six rules.

## Topological dead-end signature

- Model and update semantics: square-lattice L/R turn at current colour, increment cyclically and step. Boundary occupancy at step start on the evolving visited set.
- Rule-space vertices and adjacency: L/R strings, one substitution at fixed length. No extrapolation to neighbours.
- Membership predicate: exact row in the pinned results/rev4_specs.txt, eight seeds 2026120501–08 for each of RLLLLRLR, RLLLRLRL, RLLLRRLL, RLLLLRRR, RLLRLLL and RLLRLLLL.
- Canonicalization/equivalences: none.
- Invariants: none used for membership.
- Scope: PatchedAnt radius 2, grid 8192, no noise, all reached 2^26 without escape.
- Observable and instrument: exact time-weighted duration quartiles, conservative window-edge bounds and Revision 4 score, boundary_excursions --check --exact, scripts/run_rev4.py.
- Horizon and windows: k=12..26, L>=4, >=200 contained returns, missing exposure <=10%, >=4 windows spanning >=3 within each start.
- Exclusions: other starts, later windows, neighbouring rules, other patch radii, unweighted trips, spatial diffusion and asymptotic growth.

## Evidence and limits

- Preregistered criterion: experiment README at 4300c45ca52717fb7b065caa4481a41baf672f8e. Eight supported starts, >=6 individually preferring a scale, mean upper score <=0.75 times positive competing lower score.
- Evidence revision: 1fb03ad340be87a27a5c36ebcf2d9137f1b53cf7
- Inputs/results: [Manifest](https://github.com/timClicks/turmite-autoresearch/blob/1fb03ad340be87a27a5c36ebcf2d9137f1b53cf7/experiments/active/2026-10-boundary-excursion-durations/results/rev4_specs.txt), SHA-256 92e7dc4da7711cfcd2118a0b5a3b79f003874d7b02a31e5e62716d46891e45db. [Windows](https://github.com/timClicks/turmite-autoresearch/blob/1fb03ad340be87a27a5c36ebcf2d9137f1b53cf7/experiments/active/2026-10-boundary-excursion-durations/results/rev4_ants.csv), 481ea6536a9b3f4301c218280d8ee9c652e161a40849db3f2c0e25f2c5619d9f. [Scores](https://github.com/timClicks/turmite-autoresearch/blob/1fb03ad340be87a27a5c36ebcf2d9137f1b53cf7/experiments/active/2026-10-boundary-excursion-durations/results/rev4_ants.json), 5addbf879ea48e9d7379ee026dce5ead6449e47bf28f4aec2b2bb21fb9c6af7c.
- Recipe: release build and exact controls and ants commands in the experiment README and [run recipe](https://github.com/timClicks/turmite-autoresearch/blob/1fb03ad340be87a27a5c36ebcf2d9137f1b53cf7/experiments/active/2026-10-boundary-excursion-durations/results/rev4_ants_recipe.json). Binary SHA-256 ea6c4c032e26224b0db334c2d82f78369b6eee8651d33acb772ac5bb935c7fd8.
- Measured result: 48/48 individual preferences and 6/6 conservative rule calls favoured L². Closest ratio 0.742 on RLLLLRRR, quadratic score 1.776 ± 0.550 between-start SD and linear 2.921 ± 0.936.
- Controls and oracle checks: synthetic p=1,2,1.5 gave linear, quadratic and unresolved. Four fresh seeds per walker; Eden and boundary-launched IDLA quadratic, mean-field linear. Hand trace and mutant passed. Every measured start used the oracle.
- Confounds: selected rules, shared seed labels across rules, finite band, endpoint A/P width and comparison limited to two powers.
- Why evidence covers membership: every enumerated start was measured and scored. Rule verdicts apply to the eight starts as a group.

## Reopening and cross-references

- Reopen if: an accounting or scoring correction changes a verdict. Re-register if conditions change.
- Discriminating next test: determine whether excursions with matching duration penetrate to the depths predicted by spatial diffusion.
- Experiment / lab notebook / scientific note: experiments/active/2026-10-boundary-excursion-durations/README.md and NOTEBOOK.md, Q36 in notes/open-questions-hypotheses.md.
- Related signature IDs: NR-20261027-reflecting-cup-d-calibrator and NR-20261028-excursion-score-compact-d-calibrators concern the older count-weighted score on controls.

## Amendments (append only)
