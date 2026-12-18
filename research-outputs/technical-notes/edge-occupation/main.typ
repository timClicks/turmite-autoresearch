#import "../series.typ": note, summary, source
#import "../../press.typ": *
#let q = json("../../data-papers/rule-census/rule_census.build.json").kappa_ratio_stationary_blob
#show: note.with(title: "Why a uniform walker looks drawn to the edge", number: "01")

= Why a uniform walker \ looks drawn to the edge

#summary[On a growing disc, the final map can make uniform sampling look like an 11% preference for the rim. Correct for growth and the median ant in our sample spends 19% less time there than expected.]

== The map changes while we count

Let $p(t)=P(t)/A(t)$ be the fraction of visited cells with an unvisited neighbour. Count $B$ steps starting on this boundary over $S=T/2$ steps ending at $T$. The probe reports

$ kappa_T = (B/S) / p(T). $

Only the denominator uses the final map. Uniform sampling before each move gives a boundary probability of $p(t)$ and hence the benchmark

$ U_T = 1/(S p(T)) sum_(t=T/2)^(T-1) p(t). $ <eq:discrete>

The draws shape the territory, so $U_T$ need not equal the conditional mean of $kappa_T$ given its completed history.

#octave-plot()
#text(size: 9pt)[*Boundary share relative to its final value.* For cube-root growth with a smooth rim, $p(t)/p(T)=(t/T)^(-1/3)$. The shaded area divided by the window length gives the excess above one.]

== A correction for a power law

Assume $A(t) prop t^a$ and $P(t) prop A(t)^beta$ across the window. Put $s=a(1-beta)$. Replacing the discrete mean by its continuum limit gives

$ U(s) = 2 integral_(1/2)^1 x^(-s) dif x = cases(
  2(1-2^(s-1))/(1-s) quad & s != 1,
  2 ln 2 quad & s = 1.
) $

For $a=2/3$ and $beta=1/2$, the benchmark is $U(1/3)=3(1-2^(-2/3)) approx 1.1101$.

#pagebreak()
= The median ant spends \ 19% less time at the edge

== Can we recover the bias in a controlled walk?

A control walker samples a visited cell uniformly before each move. Its fitted exponents give $U=1.1071$, close to the measured mean of 1.1183.

#v(2mm)
#table(
  columns: (1fr, auto, auto), align: (left, right, right), inset: 6pt,
  stroke: (x,y) => (bottom: if y == 0 { .9pt + ink } else { hair }),
  [*Uniform control*], [*Mean*], [*Between-seed SD*],
  [Area exponent $a$], [0.677], [0.005],
  [Perimeter exponent $beta$], [0.520], [0.007],
  [Window mean of $kappa$], [1.1183], [0.0088],
)
#text(size: 9pt)[Seeds 2026101601–2026101608. Each seed contributes eleven windows starting at $2^12$ through $2^22$ steps. We average within seed before computing the spread across seeds.]

== Only one ant rule in five reaches the uniform benchmark

For each rule, divide its final $kappa$ by $U$ evaluated at that rule’s own fitted $a$ and $beta$. The sample includes #q.n compact growers with $abs(gamma_kappa) < 0.05$, where $gamma_kappa$ is the log–log slope of $kappa$ against time. The archived fits use seven endpoints from $2^20$ through $2^26$. The last window runs from $2^25$ to $2^26$.

#v(3mm)
#block(height: 26mm, width: 100%)[
  #set text(size: 9pt, weight: 700)
  #let x(v) = (v - .35) * 137mm
  #place(top + left, dx: x(q.q05), dy: 12mm, line(length: x(q.q95) - x(q.q05), stroke: 1pt + ink))
  #place(top + left, dx: x(q.q25), dy: 10mm, rect(width: x(q.q75) - x(q.q25), height: 4mm, fill: ink))
  #place(top + left, dx: x(1), dy: 5mm, line(end: (0mm, 13mm), stroke: hair))
  #place(top + left, dx: x(1) - 5mm)[Uniform]
  #for v in (q.q05, q.q25, q.median, q.q75, q.q95) {
    let mid = v == q.median
    place(top + left, dx: x(v), dy: 8mm, line(end: (0mm,8mm), stroke: if mid { 2.6pt + red } else { .7pt + ink }))
    place(top + left, dx: x(v) - 5mm, dy: 19mm, text(fill: if mid {red} else {ink}, str(v)))
  }
]
#text(size: 9pt)[*Relative occupation, $kappa/U$.* The line spans the 5th to 95th percentiles. The bar covers the middle half of the rules. Red marks the median.]

Each rule contributes one blank-board run. The spread measures differences across rules. We cannot infer how a particular ant would respond to a different starting board.

== Shorter windows reduce the bias

For a window starting at $lambda T$ with $0 < lambda < 1$, the same calculation gives

$ U_lambda(s) = (1 - lambda^(1-s))/((1-lambda)(1-s)) quad (s != 1). $

As $lambda -> 1$ the correction tends to one. For abrupt changes in boundary share, use @eq:discrete with the actual window endpoints.

#source[*Evidence.* #link("../../../experiments/archive/2026-10-kappa-uniform-baseline/README.md")[Uniform control and registration]   /   #link("../../data-papers/rule-census/README.md")[Rule census]   /   #link("../../working-papers/boundary-transport/main.pdf")[What does one new cell cost?] This note reuses those measurements. T.S. McNamara directs the research. AI assisted the analysis, writing and typesetting. Draft for author review.]
