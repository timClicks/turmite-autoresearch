// Census numbers come from numbers.json; forecasts load their reproducible analysis output.
#let N = json("../../scholarly-articles/cube-root-growth/numbers.json")
#let KP = json("../../scholarly-articles/cube-root-growth/kappa_prediction.json")
#let TB = json("../../scholarly-articles/cube-root-growth/tail_budget.json")
#let CB = json("../../scholarly-articles/cube-root-growth/chirality_baselines.json")
#let RF = json("../../scholarly-articles/cube-root-growth/recent_findings.json")
#let TF = json("../../../experiments/archive/2026-10-transport-forecast/results/transport_forecast.json").cohorts
#let f(x, d: 3) = str(calc.round(x, digits: d))
#let pct(x) = str(calc.round(100 * x, digits: 0)) + "%"
#let iqr(v, d: 2) = "[" + f(v.at(0), d: d) + ", " + f(v.at(2), d: d) + "]"


#import "../editorial.typ": editorial, margin-note
#show: editorial.with(
  title: "Eight times the steps", short: "GROWTH & ITS LIMITS", issue: "01",
  headline: [Eight times \ the steps],
  deck: [For a typical Langton’s ant in our sample of compact growers, doubling the width of its territory takes roughly eight times as many steps. One ant grew in a patch for billions of steps before it began sweeping columns.],
  hero: "/research-outputs/working-papers/fig/rll_scale.pdf",
  legend: [Four ages of `RLL` at one scale. The numbers give the horizontal span in cells. Black and red show the two nonzero states. A white cell may be untouched or back at zero.],
  abstract: [We fitted #N.probe.analysed rules. Among #N.probe.blob compact growers the median width exponent was #f(N.alpha_w_blob.at(0)). Testing the same method on a rotor walker puts the precision at roughly $plus.minus 0.01$. That leaves room for small, persistent differences between rules.],
)

= The price of doubling <sec:introduction>

The first patch on the cover fits inside a square 42 cells across. The last spans 370 cells. The ant has taken 512 times as many steps to get a little under nine times as far across the board.

#margin-note[Reading the scale][If $W(t) prop t^(1/3)$, then $W(8t) = 2 W(t)$. The next doubling takes another seven times the elapsed step count.]
Look from one patch to the next. The span roughly doubles each time. The clock advances by a factor of eight. That is what cube-root growth would look like, but we have seen just one ant.

How much of that story survives a change of rule? Earlier studies of flipping rotators varied the medium in which the walker starts @meng1994 @mishra2016. Here every ant in the census starts on a blank board. We vary the instructions it follows when it returns to a cell.

Two tests put limits on the answer. We measure a rotor walker to see how far a short run can shift a known exponent. Then we follow selected ants for longer to see whether the same description still fits.

= Which ants belong in the count? <sec:methods>

== From a string of turns to a patch of colour <sec:rules>

#figure(
  image("../fig/mechanics.pdf", width: 100%),
  caption: [The first steps of two ants. The ant (black triangle) looks at the colour of the cell it stands on, turns left or right as the rule's letter for that colour says, changes the cell to the next colour (cyclically), and steps forward. `RL` has two colours, so a cell flips between blank and green; `RLL` has three (blank, green, orange).],
) <fig:mech>

A rule is a string $r in {L,R}^n$. The ant has a position, a heading and a grid of colours in $ZZ_n$, all initially 0. At each step it reads the colour $c$ under it, turns left or right by `r[c]`, increments the colour to $(c+1) mod n$, and moves one cell. Swapping every L and R gives the mirror-image ant, so we keep only rules starting with R, and drop the trivial rules in which every colour turns the same way.

A sweep of all such rules of length 2–12 (4083 rules) ran each on a blank $8192^2$ grid for up to $10^8$ steps with a highway detector (#link("../../scholarly-articles/cube-root-growth/supplementary/reproducibility-audit.pdf")[Audit 1]); 578 escaped or triggered the detector. Of those, seven escaped late without a detected highway. We kept those seven alongside the 3505 that ran the full budget. That leaves #N.census.rules rules of length #N.census.n_min–#N.census.n_max in the census and #(4083 - N.census.rules) outside it, including classic `RL`.

Each census rule was then run to $2^27$ steps (#link("../../scholarly-articles/cube-root-growth/supplementary/reproducibility-audit.pdf")[Audit 2], #link("../../scholarly-articles/cube-root-growth/supplementary/reproducibility-audit.pdf")[Audit 1]). A rule is called a _builder_ (#N.census.builders rules) if it did not complete $2^27$ steps inside the grid or its steps per bounding-box cell at $10^8$ steps were below 20; builders are excluded.

Most are not highway builders: the recognised highways were already removed above, only 5 of the 304 have a recorded candidate highway period (#link("../../scholarly-articles/cube-root-growth/supplementary/reproducibility-audit.pdf")[Audit 1]) (none confirmed), 289 stay in the grid and fill it slowly (about 2--6 steps per box cell, frame-like structures) and 10 left the grid (#link("../../scholarly-articles/cube-root-growth/supplementary/reproducibility-audit.pdf")[Audit 3]). We did not check that the 289 form one class.

The census therefore partitions every rule of length 2--12 into four empirical phases, defined operationally by the $10^8$-step detector, the builder criterion above and the width-exponent cut below.

#figure(
  table(
    columns: 3,
    align: (left, right, right),
    [*Phase*], [*Rules*], [*% of census (#N.census.rules)*],
    [Removed in the highway sweep], [#(4083 - N.census.rules)], [n/a],
    [Frame builders], [#N.census.builders], [#pct(N.census.builders / N.census.rules)],
    [Log-growing (localised)], [#N.census.log], [#pct(N.census.log / N.census.rules)],
    [Compact blobs], [#N.census.blob], [#pct(N.census.blob / N.census.rules)],
  ),
  caption: [The four rows account for all 4083 rules. Percentages use the #N.census.rules retained rules. The seven late escapes appear only in the census.],
) <tab:phases>

About three quarters of the rules left in the census spread in compact patches. We call these patches _blobs_. How much does the measured growth of a typical blob depend on where we draw the line between slow and fast growth?

A rule is _log-growing_ (#N.census.log rules) if the fitted width exponent from $t=2^21$ to $2^27$ is below 0.15, and otherwise _blob_ (#N.census.blob rules). The exponent distribution is bimodal (Hartigan dip #f(N.alpha_gap.dip, d: 3) on #N.alpha_gap.dip_n non-builder rules, $p < 0.001$; a two-component Gaussian mixture has means #f(N.alpha_gap.gmm_means.at(0), d: 2) and #f(N.alpha_gap.gmm_means.at(1), d: 2) with weights #pct(N.alpha_gap.gmm_weights.at(0)) and #pct(N.alpha_gap.gmm_weights.at(1)); @fig:alphagap). The dip test tells us that a single peak is a poor description. It cannot tell us where to draw the line.

We chose 0.15 by eye. Look closely at the logarithmic panel of @fig:alphagap. At the dividing line, the log-growers' density tails off across 0.10--0.17 (#N.alpha_gap.n_per_bin_015 rules within 0.005 of the cut) and the trough is at 0.17--0.26, where bins hold at most four rules.

We registered a sensitivity check after choosing the cut (experiment `2026-10-alpha-gap`). The blob median width exponent is #f(N.alpha_gap.cuts.at("0.1"), d: 4), #f(N.alpha_gap.cuts.at("0.15"), d: 4), #f(N.alpha_gap.cuts.at("0.2"), d: 4) and #f(N.alpha_gap.cuts.at("0.25"), d: 4) for cuts at 0.10, 0.15, 0.20 and 0.25 (spread #f(N.alpha_gap.at("spread_0.15_0.25"), d: 4) for cuts from 0.15 to 0.25; #f(N.alpha_gap.at("spread_0.10_0.25"), d: 4) when 0.10 is included, which exceeds the 0.001 we predicted in advance; a cut at 0.05 gives #f(N.alpha_gap.cuts.at("0.05"), d: 4)).

#figure(
  image("../fig/alpha_gap.pdf", width: 90%),
  caption: [Census width exponent for the non-builder rules; the line marks the log/blob cut at 0.15. There is a density trough, but at 0.17--0.26 rather than at the cut.],
) <fig:alphagap>

#figure(
  image("../fig/census.pdf", width: 80%),
  caption: [Outcome of every rule in the sweep (4083 rules of length 2–12; the single length-2 rule is `RL` and is not shown), by rule length. Highway builders are a third to two fifths of the length-3 and length-4 rules and about one in seven from length 6 on. "Frame" builders (mostly rules that fill a frame slowly, a few that leave the grid) are a small slice. The two top classes, blob and log-growing, are the subject of this paper.],
) <fig:census>

== Measuring width and area <sec:runs>

Imagine marking every square the ant has ever stood on, even if its colour has since returned to blank. The number of marks is the area $A$. A marked square belongs to the boundary if one of its four neighbours is unmarked. We count those boundary squares to obtain $P$.

The probe (`src/probe.rs`) also records the bounding box, the radius of gyration $R_g$ of the marked squares and the spread of the ant itself. The archived census labels a window by its endpoint. A window ending at $2^k$ counts step starts in $[2^(k-1), 2^k)$. Within each window we count steps that start on the boundary and steps that discover a new square. Over windows $k = 20 ... 26$ we fit three sets of log–log slopes.

- width exponent $alpha$ (bounding-box side against $t$) and $R_g$ exponent $alpha_g$;
- area exponent $a$ ($A tilde t^a$; $a$ is always the area exponent and $alpha$ always the width exponent, with $a approx 2 alpha$);
- boundary exponent $beta$ ($P tilde A^beta$).

#N.probe.analysed rules were analysed; #N.probe.unanalysed of the #(N.census.blob + N.census.log) growing rules had no usable window set (a window contained no new cells) and were not fitted. The headline median includes every fitted blob rule. #N.probe.bursty of them have a single-window area jump `max_jump` $>=$ #f(N.bursty_rule.flagged_min_jump, d: 2) (no unflagged rule exceeds #f(N.bursty_rule.unflagged_max_jump, d: 2)); they are flagged in the data but not removed, and are all blob-class rules with a median width exponent of 0.42. Dropping them instead would move the blob median from #f(N.alpha_w_blob.at(0), d: 4) by less than 0.0001.

The unfitted rules are #pct(N.probe.unanalysed / (N.census.blob + N.census.log)) of growing rules, and they are not fast growers: rerun on a $32768^2$ grid, none left the grid, all reached $2^26$ steps, and their median area there is 1936 against 316162 for the fitted blob rules, so they are stalled or tethered (#link("../../scholarly-articles/cube-root-growth/supplementary/reproducibility-audit.pdf")[Audit 3]). If fast growers are missing from the census it is for another reason; the only candidates are the 10 grid-escapers among the builders (0.3% of the census).

The census contains #N.repeats.n rules that are exact repeats of a shorter rule ($u^k$, which behave identically to $u$); we keep them, since removing them moves the blob median width exponent only from #f(N.repeats.blob_median_alpha_w_all, d: 4) to #f(N.repeats.blob_median_alpha_w_primitive, d: 4).

= Can we recover a known exponent? <sec:calibration>

At each site a rotor walker turns an arrow through a quarter turn and follows it. Its radius has a known growth exponent, so we can ask how close our seven measurements at $2^20, ..., 2^26$ come to the answer.

We used the same fits on #N.calib_A.rotor.alpha_w.n rotor-walker seeds (random initial arrows, $2^27$ steps), whose width exponent is $1/3$ and area exponent $2/3$ @bourabee2026, and on 16 random walks as a negative control.

#figure(
  table(
    columns: (auto, auto, auto, auto, auto),
    align: (left, right, right, right, right),
    stroke: (x: none), inset: 4pt,
    [], [width exp. $alpha$], [$R_g$ exp. $alpha_g$], [area exp. $a$], [edge exp. $beta$],
    [truth (rotor)], [1/3], [1/3], [2/3], [--],
    [rotor, median], [#f(N.calib_A.rotor.alpha_w.median)], [#f(N.calib_A.rotor.alpha_rg.median)], [#f(N.calib_A.rotor.a.median)], [#f(N.calib_A.rotor.beta.median)],
    [rotor, between-seed sd], [#f(N.calib_A.rotor.alpha_w.sd)], [#f(N.calib_A.rotor.alpha_rg.sd)], [#f(N.calib_A.rotor.a.sd)], [#f(N.calib_A.rotor.beta.sd)],
    [ants (core), median], [#f(N.calib_A.ants_core.alpha_w.median)], [#f(N.calib_A.ants_core.alpha_rg.median)], [#f(N.calib_A.ants_core.a.median)], [#f(N.calib_A.ants_core.beta.median)],
    [ants (core), between-rule sd], [#f(N.calib_A.ants_core.alpha_w.sd)], [#f(N.calib_A.ants_core.alpha_rg.sd)], [#f(N.calib_A.ants_core.a.sd)], [#f(N.calib_A.ants_core.beta.sd)],
    [random walk, median], [#f(N.calib_A.random_walk.alpha_w.median)], [#f(N.calib_A.random_walk.alpha_rg.median)], [#f(N.calib_A.random_walk.a.median)], [#f(N.calib_A.random_walk.beta.median)],
  ),
  caption: [Same pipeline on three systems. The rotor has known exponents; the random walk is a negative control (area exponent near 1, boundary exponent near 1). The "ants (core)" rows are selected on $0.30 < alpha < 0.37$, which truncates their sd: it understates the between-rule spread and flatters the comparison with the rotor's sd. @fig:exp uses the broader calibration sample. Both calibration samples omit the #N.probe.bursty rules flagged for abrupt jumps.],
) <tab:calib>

*What the controls tell us*

For the rotor, the radius-of-gyration exponent is #f(N.calib_A.rotor.alpha_rg.median) (sd #f(N.calib_A.rotor.alpha_rg.sd)) against the limiting value $1/3$, the width exponent is slightly low (#f(N.calib_A.rotor.alpha_w.median)) and noisier, and the area exponent overshoots by #f(N.calib_A.rotor.a.median - 2/3, d: 2). We therefore treat the finite-window bias of $a$ as $+0.02$ and prefer the $R_g$ estimator, which is the least noisy.

The random walk grows much faster (area exponent #f(N.calib_A.random_walk.a.median, d: 2)).
The ants' $R_g$ exponent #f(N.calib_A.ants_core.alpha_rg.median) and area exponent #f(N.calib_A.ants_core.a.median, d: 2) sit within the rotor's bias and sd.

The boundary exponent of both is about #f(N.calib_A.rotor.beta.median, d: 3) (rotor) and #f(N.calib_A.ants_core.beta.median, d: 3) (ants), not 1/2; it is a finite-window effect shared with the rotor and not evidence of a rough edge.

To check the pipeline further we reproduced the published rotor measurements of Kapri and Dhar @kapri2009 from #N.calib_B.seeds_long seeds (radius exponent local slopes #N.calib_B.nu_local.map(x => str(x)).join(", "), tending to $1/3$; boundary-width exponent local slopes falling from #N.calib_B.delta_local.first() to #N.calib_B.delta_local.last(), against their reported value $alpha slash 3 approx 0.13$).

A reservation: for the rotor, the true limit exponent is known, but only by proof for the radius; our statements about its $beta$ and $c$ are measurements, not theorems.

= Which ants follow the cube root? <sec:census-results>

#figure(
  image("../fig/growth_curves.pdf", width: 100%),
  caption: [How the territory grows with the number of steps $t$ (log scales, so a power law is a straight line). Three ant rules (blue and purple) and the rotor walker (red) climb parallel to the dashed guide lines, slope $1/3$ for the width and $2/3$ for the visited area; doubling the width takes about eight times as many steps. The log-growing rule `RRLRLR`#sym.dots.h`LLL` (teal) falls away, and the random walk (grey), the negative control, grows much faster, with width $tilde t^(1/2)$.],
) <fig:growth>

#figure(
  image("../fig/timelapse.pdf", width: 100%),
  caption: [One rule (`RLL`) at four times, each panel rescaled to the same size. Each eightfold increase in elapsed steps roughly doubles the width ($8^(1/3) = 2$), and the shape stays the same round blob: it looks self-similar, and the roundness statistics of the companion ant–rotor study (anisotropy 0.05--0.07) agree, but we did not test scaling beyond that.],
) <fig:timelapse>

#figure(
  image("../fig/exponents.pdf", width: 100%),
  caption: [Fitted exponents for #N.calib_A.ants_blob.alpha_w.n blob rules and #N.calib_A.rotor.alpha_w.n rotor seeds. The calibration excludes #N.probe.bursty abrupt growers retained in the census median. Dashed line: $1/3$. The ants' distribution is wider than the rotor's: sd ratio #f(N.calib_A.sd_ratio_alpha_w, d: 1) (width), #f(N.calib_A.sd_ratio_alpha_rg, d: 1) ($R_g$).],
) <fig:exp>

#pagebreak(weak: true)
== How many digits of 0.333 can we trust?

Over the #N.probe.blob blob rules the median width exponent is #f(N.alpha_w_blob.at(0)) (rule bootstrap 95% interval #f(N.alpha_w_blob.at(1)) to #f(N.alpha_w_blob.at(2))), the $R_g$ exponent #f(N.alpha_rg_core.at(0)), and the area exponent #f(N.a_core.at(0)) in the core.

#margin-note[Two uncertainties][Resampling rules measures how much the median moves with the sample. The rotor tests how far the entire measurement can drift.]
The interquartile range of the width exponent is #iqr(N.iqr_alpha_w_blob). The bootstrap resamples _rules_; it does not include the finite-window bias, which @tab:calib puts at about $+0.02$ for $a$ and negative for $alpha$.

Against the rotor in the same window the differences (ants minus rotor, medians over all blob rules) are #f(N.bias.alpha_w.ant_minus_rotor, d: 3) for the width exponent, #f(N.bias.alpha_rg.ant_minus_rotor, d: 3) for the $R_g$ exponent and #f(N.bias.a.ant_minus_rotor, d: 3) for the area exponent.

Subtracting the rotor's own bias from the ants' medians gives #f(N.bias.alpha_w.ant_corrected, d: 3) (width), #f(N.bias.alpha_rg.ant_corrected, d: 3) ($R_g$) and #f(N.bias.a.ant_corrected, d: 3) (area), against $1/3$, $1/3$ and $2/3$. The corrections point in different directions, so the data are consistent with $1/3$ at roughly the $plus.minus 0.01$ level, not "equal to $1/3$ to three digits"; the correction assumes the ants share the rotor's finite-window bias, which we cannot check.

== Do longer rules grow faster?

Does a longer rule change the typical rate of growth? Within the lengths we measured, the median barely moves. Spearman’s $rho$ between $alpha$ and $n$ is #f(N.spearman_alpha_n) over blob rules, and per-length medians for $n = 7 ... 12$ lie within about 0.01 of one another (table in #link("../../scholarly-articles/cube-root-growth/supplementary/reproducibility-audit.pdf")[Audit 6], `by_n`). The spread between rules does not shrink with $n$ in our sample, so we do not claim a rule-length trend or its absence at larger $n$.

*Long runs.* Six typical rules were run to $2^32$ steps; their width exponents fitted from $2^17$ are between #f(N.cube.long_alpha.at(0)) and #f(N.cube.long_alpha.at(1)), and both the chance of crossing the boundary and relative time spent there level off in these runs (#link("../../scholarly-articles/cube-root-growth/main.pdf")[the synthesis transport-factor figure]).

== How much does the starting patch matter? <par:noise>

The between-rule scatter is mostly run-to-run: re-running #N.calib_C.rules rules from #N.calib_C.runs random $5 times 5$ starting patches gives within-rule sd #f(N.calib_C.alpha_w.sd_within) for $alpha$ and a between-rule true sd of only #f(N.calib_C.alpha_w.sd_between_true) (intraclass correlation #f(N.calib_C.alpha_w.icc, d: 2)).

Genuine rule-to-rule differences in $alpha$ are small; for $R_g$ and $a$ they are detectable (ICC #f(N.calib_C.alpha_rg.icc, d: 2), #f(N.calib_C.a.icc, d: 2)). We cannot say whether they reflect different exponents or different rates of convergence.

A patch can gain area by spreading out or by filling gaps. We separated those contributions (#link("../../scholarly-articles/cube-root-growth/supplementary/reproducibility-audit.pdf")[Audit 7], #link("../../scholarly-articles/cube-root-growth/supplementary/reproducibility-audit.pdf")[Audit 8]; a separate analysis of 99 random rules, window $k = 20$–$26$). The area is the product of the two box sides and a filling fraction, so $a = alpha_x + alpha_y + gamma_eta$ exactly, with $gamma_eta$ the log-slope of $A slash (W_x W_y)$.

The rule-to-rule variance of $a$ is carried #pct(N.h1.share_ax) by $alpha_x$, #pct(N.h1.share_ay) by $alpha_y$ and #pct(N.h1.share_geta) by $gamma_eta$ (covariances of rule means, which include run noise); the two sides rise or fall together (correlation #f(N.h1.corr_axay, d: 1)), while $gamma_eta$ has ICC #f(N.h1.icc_geta, d: 2), like the sides taken singly (#f(N.h1.icc_ay, d: 2) and #f(N.h1.icc_ax, d: 2); $a$ itself #f(N.h1.icc_a, d: 2)). The territories consolidate slowly ($gamma_eta = +$#f(N.h1.mean_geta, d: 3), positive for #pct(N.h1.frac_geta_pos) of rules), but rules do not differ in $a$ mainly because they consolidate at different rates. We have not explained why the sides co-vary by rule.

= When a rule breaks the pattern

== Do the differences fade with time? <par:universality>

Eleven rules (stratified by length 3–12) were run from #(N.item4.runs_kept) random $5 times 5$ starting patches, 24 seeds each, to $2^30$ steps. The local area exponent, averaged over seeds and over the last six three-octave windows, has mean #f(N.item4.ant_last6_mean, d: 3) across rules (sd #f(N.item4.ant_last6_sd, d: 3), range #f(N.item4.ant_range.at(0), d: 3) to #f(N.item4.ant_range.at(1), d: 3)).

The same estimator applied to 24 rotor seeds, whose exponent is proved to be $2/3$, gives #f(N.item4.rotor_last6, d: 3): even the rotor sits $0.01$ above $2/3$ at $2^30$ by this estimator. #N.item4.within_0006_of_rotor of the #N.item4.rules rules are within 0.006 of the rotor; the others are up to 0.02 above it or 0.017 below it by amounts many standard errors wide.

One rule (`RRLLLLLLR`) does not self-average: its seed-to-seed spread rises with time. So the data are compatible with a common exponent $2/3$ with slow, rule-dependent convergence, but they cannot distinguish that from rule-dependent exponents within about 0.02.

== The fastest ants stay fast

Relative edge occupation $kappa$ compares the fraction of steps starting on the boundary with the fraction of marked squares on the boundary at the end of the window. We use its drift as a diagnostic. The companion paper _What does one new cell cost?_ explains the timing convention.

We re-ran the #N.item21.high_n fastest and #N.item21.low_n slowest blob rules from 12 random patches each. If their exponents had been run-to-run noise they would regress to the middle. They mostly do not: only #pct(N.item21.high_regress) of the fast rules fall below 0.37 and #pct(N.item21.low_regress) of the slow rules rise above 0.30; the Spearman correlation between census and re-measured exponent is #f(N.item21.spearman_census, d: 2), and the re-measured exponent correlates with the drift exponent $gamma_kappa$ at #f(N.item21.spearman_gk, d: 2). So the outliers are real properties of the rules over $2^20$–$2^27$ steps, with edge occupation drifting; whether they are different asymptotes or very slow transients is untestable at this length (the #link(<par:universality>)[exponent comparison] shows even typical rules differ by about 0.02 at $2^30$).

For typical rules, changing the starting patch produces more scatter than changing the rule (standard deviations 0.016 and 0.004 respectively). At the extremes, the identity of the rule still matters.

== A blob becomes a column sweeper after billions of steps <sec:late-switch>

*A long blob-like transient can end in a different growth regime.* In one blank-board trajectory, `RLRLLL` ran as a blob until step $#f(N.g1.onset_t / 1e10, d: 4) times 10^10$ and then switched within a few $10^6$-step windows to a steady builder at #f(N.g1.steady_steps_per_new, d: 2) steps per newly visited cell (all #N.g1.steady_windows later windows), and left a $32768^2$ board at $#f(N.g1.exit_step / 1e10, d: 4) times 10^10$ (#link("../../scholarly-articles/cube-root-growth/supplementary/reproducibility-audit.pdf")[Audit 38], #link("../../scholarly-articles/cube-root-growth/supplementary/reproducibility-audit.pdf")[Audit 39]; one blank-board trajectory, trigger unknown).

*The new regime sweeps columns back and forth.* Two $4 times 10^5$-step trajectory dumps at $1.28 times 10^10$ and $1.29 times 10^10$ (#link("../../scholarly-articles/cube-root-growth/supplementary/reproducibility-audit.pdf")[Audit 40], #link("../../scholarly-articles/cube-root-growth/supplementary/reproducibility-audit.pdf")[Audit 39]; #link("../../scholarly-articles/cube-root-growth/supplementary/reproducibility-audit.pdf")[Audit 41]) show that this builder is a boustrophedon column sweeper rather than a perimeter crawl: it makes a slow traverse of the full height $L$ (6,400 rows at the first dump and 8,610 at the second) at about 10 steps per row, a fast return at about 2 steps per row, and adds three columns per round trip, and the wake is strongly periodic in $x$ with period 3 (column agreement 0.99, dominated by colours 3, 4, 5).

Three columns of $L$ cells per $approx 12 L$ steps is 4 steps per new cell, and $d x slash d t = -1 slash (4 L)$ with the measured $L approx 0.67 |x| - 960$ predicts $d|x|^2 slash d t = 0.86$ and 0.84 at the two dumps against 0.86 and 0.83 measured, so $|x|$ grows as $t^(1 slash 2)$ in this phase.

The two values of $L$ come from the same single trajectory, so this is a consistency check on the sweep picture, not a test of the $L tilde |x|$ law; why the pattern has period 3 and what triggers the switch are unexplained. Three further board escapes without a recognised highway in the $10^11$ sample may be of this kind but were not traced.

#figure(
  image("../fig/late_switch.pdf", width: 100%),
  caption: [*A late switch to a period-3 column sweeper (`RLRLLL`).* (a) Steps per newly visited cell fall abruptly near $t=1.2677 times 10^10$ to about 4. Each dot is one window: $10^8$ steps through $1.2 times 10^10$, then $10^6$ steps (the final window is partial); upper ticks mark windows with no discoveries. (b) An actual $36 times 48$-cell crop of the wake at $t=1.28004 times 10^10$, with square cells and unvisited ground white. Lag-3 column agreement over the full extracted wake is 0.994. The adjacent trajectory covers $4 times 10^5$ steps starting at $1.28 times 10^10$, sampled every 100 steps, and shows slow traverses and fast returns. (c) The sweep model predicts $d |x|^2 slash d t = |x| slash (2 L)$: 0.86 and 0.84 against 0.86 and 0.83 measured. Measurement uses the local slope of $|x|$ in strict $plus.minus 2 times 10^7$-step windows (39 samples each), multiplied by $2|x|$ at the dump time. These are two checks on one deterministic blank-board trajectory; no between-seed uncertainty is available, and this post-hoc agreement does not explain the switch.],
) <fig:late-switch>

#pagebreak(weak: true)
= When to trust the eightfold estimate

For a typical spreading patch, eight times the steps is a good estimate of the cost of doubling its width. For an individual rule, the estimate can fail in two ways. Some ants consistently grow faster or slower across starting patches. Others, like `RLRLLL`, change the way they move after billions of steps.

Do the fast and slow rules gradually converge on the same exponent? A larger census alone cannot tell us. We need longer observations of the same rules, with a rotor calibration at each horizon and an explicit account of ants that stall or leave the grid.

= Sources and methods

The three papers draw on overlapping datasets. They report existing measurements and cannot serve as independent replications. For commands, seeds, fitting windows, exclusions and registration limits, see the #link("../../scholarly-articles/cube-root-growth/supplementary/reproducibility-audit.pdf")[shared reproducibility audit]. The repository records the source history in `provenance.json` and input hashes in `build.json`.

*Availability.* Repository archive URL and DOI remain to be supplied before submission. The simulator, committed result summaries, #link("../../data-papers/rule-census/README.md")[supplementary rule census] and #link("../../data-papers/walker-reference/README.md")[walker-reference table] live in the accompanying repository.

*Authorship and assistance.* T.S. McNamara directs the research. Existing code, analyses and prose were developed with AI assistance as described in the synthesis; Codex assisted this editorial split and typesetting. Author review, funding and competing-interest statements must be finalized before submission.

#bibliography("../../scholarly-articles/cube-root-growth/refs.bib", style: "ieee")
