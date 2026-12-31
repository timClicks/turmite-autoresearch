# Why do chaotic ants grow as t^(1/3)?

Written 2026-10-10 07:45 NZDT, before any measurement beyond the census
(median width exponent 0.332 across 2,637 chaotic rules, stable from 2^16 to
2^27 steps and across rule lengths 3 to 12).

## Mechanism (the "well-mixed walker in a reflecting cup")

1. Blank cells repel. Every canonical rule turns R on colour 0, so an ant that
   steps onto fresh ground curls back on itself within a few steps. The
   unvisited plane acts as a wall the ant can only chip at.
2. Inside the visited region the ant's motion is irregular enough that, over
   times short compared with t, it is spread roughly evenly over the A visited
   cells.
3. So the fraction of time it spends on a boundary cell (a visited cell with an
   unvisited neighbour) is about P/A, where P is the number of boundary cells.
4. Each step taken from a boundary cell enters fresh ground with some roughly
   constant probability c.
5. The region is compact with a reasonably smooth edge, so P ~ A^(1/2).

Then dA/dt = c * kappa * P/A ~ A^(-1/2), so A ~ t^(2/3) and width ~ t^(1/3).

Compare: if the edge were fractal (P ~ A), growth would be t^(1/2). If the ant
had to return to the origin between growth events, as in internal DLA, it
would be t^(1/4).

## Predictions

- P1. Area A ~ t^(2/3), and the region stays compact: A / width^2 settles to
  a constant.
- P2. c = (new cells) / (steps starting on a boundary cell) is roughly constant
  in time for each rule.
- P3. kappa = (fraction of steps on the boundary) / (P/A) is roughly constant in
  time, and of order 1.
- P4. P ~ A^beta with beta close to 1/2.
- P5. More generally, with time exponents gamma_c and gamma_kappa for c and
  kappa, A ~ t^a with a = (1 + gamma_c + gamma_kappa) / (2 - beta). This should
  predict the measured exponent rule by rule, including the outliers
  (alpha from 0.19 to 0.6) whose growth is not a cube root. If the outliers'
  exponents are NOT explained by beta and gamma, the mechanism is wrong or
  incomplete.

## What would kill it

- kappa drifting strongly with t (the walker is not well mixed; e.g. it stays
  near the edge, or deep inside).
- c drifting with t while beta = 1/2 (a cube root by coincidence).
- The formula in P5 failing to predict alpha for the outliers.

## Interpretation correction — 2026-10-16 00:18 NZDT

Base commit `997c9b2da6efa526fc6c5a57104d103e1345e916`, dirty workspace.
The original predictions above are retained as registered. P5 is conditional
scaling algebra applied to quantities sharing the same growth data. Agreement
is a fit-consistency check, not independent validation of a mechanism; failure
could reflect finite-window fits or failure of the assumed power laws. It
should not have been offered as a stand-alone mechanism falsification test.
P2–P4 describe the proposed stationary regime but do not explain why it occurs.
Interior colour uniformity does not imply uniform spatial occupation or stable
boundary access. The revised paper states that the physical closure remains
missing; calibration concerns estimator bias. See the
[response audit](accounting-identity-response-2026-10-16.md) for evidence limits
and what independent prediction and intervention would need to establish.

## Manuscript interpretation update — 2026-10-20

Evidence revision `0de4d38de7c468583bc8c8aba4dc6ed54edada10`; editorial work
follows blog commit `0e7d251`. No new simulations or fits are introduced.
The probe's window-normalized uniform reference is about 1.11 in the cube-root
regime, verified by the uniform-resampling control; the stationary census
median ratio to each rule's own reference is 0.814. This corrects the reference
used to interpret P3, without changing its registered statement above.

The opening-run law for edge entry, `1/c = 1.363 + 0.696 min(m,8)`, transfers
to fresh stationary rules (R² 0.877) but misses its broader-validation target
(0.711 versus 0.80). Flat-band initial-interior ablations support a local
fresh-ground contribution; failed profile and kernel predictions leave the
constants unexplained. The registered no-direct-effect construction reproduces
the area-conditioned opening-run association with occupation. This limits a
mechanistic reading of prediction beyond early area; it does not remove the
prefix prediction, prove no direct effect, or explain the shortening mutation.

Records, commands, seeds and caveats:
[c law](../experiments/archive/2026-10-kappa-chiral-edge/README.md),
[mechanism and conditioning](../experiments/archive/2026-10-c-law-mechanism/README.md),
[uniform control](../experiments/archive/2026-10-kappa-uniform-baseline/README.md),
[walker controls](../experiments/archive/2026-10-kappa-walker-reference/README.md).
The square-loop null, unrun surgery and growth-clock support failure retain
their distinct verdicts. The headline census and growth exponent are unchanged;
neither stationarity nor cube-root growth is derived from the microscopic rule.

## Update 2026-10-26: the "blank cells repel" ingredient tested directly

Evidence revision `3040a0b86f69489a999e3881b8d4ff89886a0ac8`
([wall-vs-memory](../experiments/active/2026-10-wall-vs-memory/README.md)). The two
ingredients of the mechanism above (step 1, repulsion by blank cells; step 2,
mixing inside) were separated by turn noise applied only on fresh or only on
revisited cells. Removing step 1 while keeping the ant's memory made all six
tested rules porous (a ~ 0.86-0.91): randomising the turn on first departure
disrupts compact growth there (it also breaks first-visit chirality, so this
does not isolate reflection; forced L is untested). Keeping step 1 with a
memoryless interior gave a = 0.73 at k = 24..30 (0.717 at k = 27..31; rotor
0.68), a finite-window separation whose asymptote is unresolved, so step 2 in
its memoryless form is not shown sufficient. The original predictions above
are unchanged; this is new evidence on which ingredient carries the exponent,
not a derivation.

## Update 2026-10-28: what about the fresh-ground turn matters

Evidence revision `df2e5bb1908e052a0e7ac3cd93d3fa2e2a9b233b`
([wall-vs-memory, Stages 3-3c](../experiments/active/2026-10-wall-vs-memory/README.md)). Step 1 of the
mechanism ("blank cells repel") was dissected with fresh-ground policies that differ in handedness,
in matching the rule's colour-0 turn, in randomness, and in whether they bound how far the walker
can run into fresh ground. Bounded policies (forced R, forced L, reversal, and random choices between
a quarter turn and a reversal) produced one porous run in 514; unbounded random policies produced
porous or intermediate growth in 146 of 148. Handedness and the colour-0 match are not needed:
reversal, which has neither, grew compactly in every run that did not form a highway. The registered
readings were unresolved (thresholds narrowly missed), so this is a well-supported pattern, not a
scored confirmation. Restated step 1, as an interpretation: *the fresh-ground turn must return the
walker to departed territory within O(1) steps*. Nothing here yet explains why the bounded regime
sits at a ~ 0.69-0.74 in these windows, or derives 2/3; see Q33, Q38 and Q39 in
`notes/open-questions-hypotheses.md`. The original predictions above stand unchanged.

## Update 2026-10-28 (late): how much leak the wall tolerates

Evidence revision `258d5efe009592f541e2055ef4971f359349d90d` ([leak titration](../experiments/active/2026-10-leak-titration-hy-grid/README.md)). Making the
fresh-ground turn leak (a fair R/L with probability EF) does not break the compact regime gradually. Up to EF ~ 0.15,
the territory heals back to the ant's perimeter scaling by 2^29. Up to roughly 0.5, it looks porous at intermediate
times and fills in later. Above ~0.6 it stays porous. The boundary between these sharpens with time, and its midpoint
moves *up* (0.37 -> 0.44 between 2^21 and 2^29). So step 1 ("blank cells repel") is robust: an unbounded fresh-run tail
of a few cells per leak is absorbed by the growing compact territory, unless leaks are frequent enough to sustain a
porous structure collectively. Whether that is a sharp transition (late curves cross near EF 0.6, post hoc) or a
crossover still drifting at 2^29 is open (Q40). The c·kappa identity cannot tell the phases apart: its drift
2a - 1 - a beta is about 0 in both. The original predictions above stand unchanged.

## 29 December 2026 · A ceiling on width

Oliver Boersma’s [Lean proof of McNamara’s speed theorem](https://github.com/oliverboersma/langtons-ant-4x4/blob/5596abe20bf15174450d7d2b05ef32931a3fd680/lean/Steady.lean)
and the [running-radius corollary](https://github.com/timClicks/turmite-autoresearch/blob/30d5b4c089c6920c792343a62fd3c00f849d7e11/experiments/active/2026-12-record-speed/scripts/SteadyRadius.lean)
put one constraint on the exponent question. For a finite seed without
a highway, write R(t) for the greatest sup-norm displacement through
time t. The side of the visited box is at most 2R(t)+1, hence o(t).
Even t/log t satisfies that bound. The theorem leaves the cube-root
mechanism open.

One possible proof target is a bound on local times, with no assumption
of uniform mixing. Let τ(A) be the first time A distinct cells have
been visited. In [τ(A), τ(2A)) count departures separately at each
cell. For a specified unbounded walk and all large dyadic A, it would
suffice to establish both of the following.

* At least δA cells receive at least c√A departures each.
* The j-th largest count is at most C√A (A/j)^p for 1 ≤ j ≤ 2A,
  with fixed 0 ≤ p < 1.

Here δ, c and C are fixed positive constants. Summing the lower bound
and the integrable upper envelope gives Θ(A^(3/2)) steps in each band.
Summing the geometric series and using monotonicity gives area
Θ(t^(2/3)). Width still needs a separate bound O(√A) on box side
at area A. The reverse inequality follows by packing. These are
sufficient conditions only. Neither local-time bound has been
established for a candidate ant. The upper bound deliberately allows
a few cells to be visited much more often than the median.

## 30 December 2026 · Ranked departures in finite doubling windows

[Registered test](../experiments/active/2026-12-ranked-local-times/README.md#completed-study--30-december-2026),
[evidence](https://github.com/timClicks/turmite-autoresearch/tree/682494bf8911069b9169d60b9d10876a117bcfd6/experiments/active/2026-12-ranked-local-times/results/target_verdicts.csv). After calibration on rotor and random-walk controls,
six rules with six fresh patched starts each were compared between area-doubling bands starting at
4096 and 131072 cells. Each of the four registered predictions passed on five of six rules.
Five rules continued to revisit their oldest cells. RLRLRLLL missed the bulk and total-duration
stability thresholds. RLLRRLLLLLLL missed the old-cell prediction; post hoc, three of its six starts
abandoned the oldest quarter in the final band. Its mean-based bulk test nevertheless passed,
while none of its individual starts met that test.
These observations are compatible with a uniform upper envelope over the measured windows,
but prove neither sufficient bound. See
[NR-20261230-ranked-local-times](pruning-index/entries/NR-20261230-ranked-local-times.md).

## 31 December 2026 · RLRLRLLL drift at larger areas

[Registered follow-up](../experiments/active/2026-12-rlrlrlll-large-area/README.md#completed-study--31-december-2026),
[evidence](https://github.com/timClicks/turmite-autoresearch/blob/8a81f6f07d4a90d156ecee8c9ee4f688fceda24c/experiments/active/2026-12-rlrlrlll-large-area/results/target_verdicts.csv). On eight fresh starts, RLRLRLLL's
normalized doubling time kept decreasing over A=2^17 to 2^21, with log-log slope
−0.0535, compared with −0.1119 over A=2^12 to 2^17. The bootstrap 95% interval
[−0.0731, −0.0327] crosses the registered boundary between slowing decline and
flattening. P1, P3 and P4 passed: the decline continued, affected bulk and maximum
counts while old cells stayed active, and was steeper than for RLRLRRL and the rotor.
P2 failed: the frozen inverse-log forecast had error 0.0671, worse than the flat
forecast's 0.0493; the frozen power-law forecast was worst at 0.1577.
See [NR-20261231-rlrlrlll-log-forecast](pruning-index/entries/NR-20261231-rlrlrlll-log-forecast.md). No asymptotic exponent is established.
## 1 January 2027 · RLLRRLLLLLLL compact fast front

[Registered test](../experiments/active/2027-01-rllrrlllllll-fast-front/README.md#completed-study--1-january-2027),
[evidence](https://github.com/timClicks/turmite-autoresearch/blob/787aacb5b6eb1f1c82d6ddae9f2febc5bb4f207d/experiments/active/2027-01-rllrrlllllll-fast-front/results/target_predictions.csv). On sixteen fresh starts, six RLLRRLLLLLLL starts switched to a
compact mode using at most four steps per new cell; none of eight RLRLRRL starts did.
Every observed band following a fast band remained fast (8/8 transitions, four starts),
and most of those bands wrote each new cell twice and left a repetitive colour field.
Both registered per-start predictors were weak, although the later predictor passed its
narrow comparison. The defect test on the fast mode was inconclusive (two eligible starts).
A compact territory therefore need not imply cube-root growth. No asymptotic conclusion follows.
