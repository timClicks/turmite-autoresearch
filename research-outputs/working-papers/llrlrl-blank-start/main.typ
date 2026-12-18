#import "../editorial.typ": editorial, margin-note
#import "../../press.typ": ink, red, label, hair
#let archive = "https://github.com/timClicks/turmite-autoresearch/blob/d2b8b3431bd63ca5d63c90cefe8853ddc43b2f9b/experiments/archive/2026-12-05-llrlrl-highway/"
#let atlas = "https://github.com/lcww1/turmite-highway-atlas/blob/147e1e777d38cc9388c87bdc48cb22e107da1326/data/period-220/"
#let blank = read("../../../experiments/archive/2026-12-05-llrlrl-highway/results/blank-start.txt").trim().split("\n").last()
#let prepared = read("../../../experiments/archive/2026-12-05-llrlrl-highway/results/compare.txt").split("word=").at(1).split("\n").first().trim()

// Compare forward rotations only. Break ties by choosing the earliest shift.
#let best(a, b) = {
  let bits = range(220)
  let diff(k) = bits.map(i => a.at(i) != b.at(calc.rem(i+k, 220)))
  let scores = bits.map(k => diff(k).filter(v => v).len())
  diff(scores.position(n => n == calc.min(..scores)))
}
#let turns(word) = word.clusters().map(c => "LLRLRL".at(int(c)))
#let reads = best(prepared.clusters(), blank.clusters())
#let moves = best(turns(prepared), turns(blank))
#assert(reads.filter(v => v).len() == 95 and moves.filter(v => v).len() == 46)
#let band(values) = grid(columns: (1fr,) * 220, ..values.map(v => rect(width: 100%, height: 7mm, fill: if v { red } else { luma(228) })))

// The words record reads before turning. The incoming heading is north for both.
#let path(word) = {
  assert(word.len() == 220)
  let h = 0
  let x = 0
  let y = 0
  let points = ((x,y),)
  for c in word.clusters() {
    h = calc.rem(h + if "LLRLRL".at(int(c)) == "L" {3} else {1}, 4)
    x += (0,1,0,-1).at(h)
    y += (-1,0,1,0).at(h)
    points.push((x,y))
  }
  assert((x,y,h) == (-2,-2,0))
  points
}
#let route(word, name) = [
  #let points = path(word)
  #let at(p) = (46mm + p.first()*6.9mm, 58mm + p.last()*6.9mm)
  #block(width: 82mm, height: 85mm)[
    #for i in range(-6,4) {
      for j in range(-8,4) {
        let (x,y) = at((i,j))
        place(top + left, dx: x - .34mm, dy: y - .34mm, circle(radius: .34mm, fill: luma(192)))
      }
    }
    #for (p,q) in points.windows(2) {
      place(top + left, line(start: at(p), end: at(q), stroke: (paint: ink, thickness: 1.2mm, cap: "round")))
    }
    #for (i,p) in (points.first(), points.last()).enumerate() {
      let (x,y) = at(p)
      place(top + left, dx: x - 2.2mm, dy: y - 2.2mm, circle(radius: 2.2mm, stroke: .8mm + red, fill: if i == 0 {white} else {red}))
    }
  ]
  #line(length: 100%, stroke: hair)
  #v(1mm)
  #label(name)
]
#let footprint = ()
#for p in path(blank).slice(0, 220) {
  if p not in footprint { footprint.push(p) }
}
#assert(footprint.len() == 63)
#let copies(n) = block(width: 43mm, height: 43mm)[
  #for k in range(n) {
    for (x,y) in footprint {
      place(top + left, dx: (11 + x - 2*k)*2.7mm, dy: (12 + y - 2*k)*2.7mm,
        square(size: 2.25mm, fill: if k == n - 1 { red } else { ink }))
    }
  }
]
#show: editorial.with(
  title: "A highway after a billion steps", short: "PERIOD 220", issue: "05",
  author: "Turmite Autoresearch contributors", affiliation: none,
  headline: [A highway after \ a billion steps],
  deck: [A six-colour ant on a blank grid eventually repeats the same 220 moves forever. A carefully prepared grid produces the same drift and the same colour counts, yet the ant takes a different route.],
  hero: grid(columns: (82mm, 82mm), gutter: 12mm, route(blank, "BLANK START"), route(prepared, "PREPARED START")),
  legend: [One cycle of `LLRLRL` from each recorded sequence, drawn at the same scale. Start at the open circle and finish at the solid dot, two cells west and two north. Retraced edges overlap.],
  abstract: [The path starts repeating 52 updates before the colours do. A check of the 63 cells read in one cycle and their forward translates shows why the motion continues. A separate implementation reproduced the start of the cycle.],
)

= Which step starts the highway?

At first there is nothing to distinguish one cell from another. Every cell has colour zero. The ant starts at the origin facing north. It reads the colour underfoot, turns according to the corresponding letter of `LLRLRL`, advances the colour modulo six and moves one cell.

#margin-note[Coordinates][East and south are positive. A state is numbered by the updates already completed. The next colour is read before turning.]
After *1,076,356,750 updates* the ant stands at $(−709,−599)$ facing north. Another 220 updates bring it to $(−711,−601)$ facing north again. Its next block of 220 reads repeats the first one exactly. Look back a little further, though, and the path has already settled into its rhythm.

#figure(
  table(columns: (1fr, auto, auto), align: (left, right, right), inset: 5pt,
    [*What must agree after 220 updates?*], [*First state*], [*Delay*],
    [Position shifted by $(-2,-2)$], [1,076,356,698], [0],
    [Also the incoming heading], [1,076,356,699], [1],
    [Also the colour about to be read], [1,076,356,750], [52]),
  caption: [First permanent agreement for each test, in completed updates. Liam Welsh’s #link(atlas + "README.md#direct-comparison-at-the-papers-horizon")[Turmite Highway Atlas] reports all three onsets. The #link("../board-size-highways/main.pdf")[board-size audit] found the first one for the mirror rule `RRLRLR`.],
)

At state 1,076,356,749 the ant reads 1. Exactly 220 steps later it reads 0. The first two letters of the rule are both L, so either read sends the ant left. That last mismatch fixes the earliest possible onset of uninterrupted colour repetition. To show the next state really is the start, we must account for every future step.

== How can a finite check cover an infinite path?

Let $F$ be the 63 distinct cells read in the block starting at the colour onset. The displacement is $d=(-2,-2)$. Collect every cell that any future copy of the block would read, including the first copy itself.

$ U = union.big_(k >= 0) (F + k d). $

#figure(
  grid(columns: (1fr, 1fr, 1fr), copies(1), copies(2), copies(3)),
  caption: [The first three copies of the footprint. Red shows every cell read in the current block, including revisits. Black shows cells left behind. Each copy shifts two cells north and two west.],
)

Write $C$ for the colouring before the block and $C'$ for the colouring afterwards. The #link(archive + "scripts/verify_blank.c")[C verifier] checks the return of the heading, the displacement and the following equality.

$ C(q) = C'(q + d) quad "for every" q in U. $

The verifier checks 54,198 cells inside its grid. No step of the replay reaches the boundary. Once a forward ray leaves the grid, both cells in each comparison are untouched and blank.

#pagebreak()
= Why the next block is inevitable

Begin the next block one displacement farther northwest. The first read agrees, so the first turn and write agree. At each subsequent move the cell is either new to the block, in which case the comparison supplies its colour, or it has already received the same writes in the same order. The entire block therefore repeats.

#margin-note[The induction][A check confined to the first 63 cells would leave open what happens when the ant reaches fresh ground.]
Because $U+d subset.eq U$, the comparison also covers every later copy. Applying the same updates to the translated colours restores the condition one displacement farther on. Induction now gives permanent repetition. The verifier rules out every proper divisor of 220 as a period of the repeated colour sequence. Its least period is *220*.

Liam Welsh’s #link(atlas + "direct-10b.txt")[independent C++ replay] followed ten billion updates without skipping ahead. It reproduced the onset and all 220 reads. The induction is what lets us continue beyond that horizon.

= Same counts, different turns

The prepared #link("https://lutfalla.fr/ant/highway.html?antword=LLRLRL")[online example] from Gajardo, Lutfalla and Rao starts with 29 coloured cells at $n=0$. Both routes on the cover read colours 0 through 5 exactly 50, 43, 38, 32, 32 and 25 times respectively. Perhaps we simply chose different starting points on one cycle.

The #link(archive + "scripts/compare.py")[comparison] tests all 220 cyclic alignments in forward time. Even the closest alignment differs at 95 reads. Comparing only turns still leaves at least 46 differences. This separates the two examples on the cover. Another known example could still match.

#figure(
  grid(columns: (1fr, auto), align: (left, right), row-gutter: 2mm,
    label[COLOURS READ], label[95 OF 220],
    grid.cell(colspan: 2, band(reads)),
    label[TURNS MADE], label[46 OF 220],
    grid.cell(colspan: 2, band(moves))),
  caption: [Each strip runs from the first move to the last. Red marks a disagreement with the prepared example. Each row uses its own best alignment, so compare the amount of red across rows.],
)

== Why was the blank start missed?

The #link("https://arxiv.org/html/2409.10124#S3")[2024 preprint] and the #link("https://www.ci2ma.udec.cl/pdf/pre-publicaciones2/2024/pp24-22.pdf#page=10")[Universidad de Concepción copy] report no observed highway after ten billion steps from a zero grid. The Atlas quotes the same observation in the #link("https://doi.org/10.1007/s11047-025-10018-9")[journal version] (§3, p. 503), which we have not checked directly. We do not know why the observations differ. Theorem 3 constructs highways on prepared grids and is unaffected.

#text(size: 9.2pt)[*Reproduction*  The #link(archive + "README.md")[archive] supplies the C verifier, Python comparator and exact outputs. Both work independently of the census detector. The #link(archive + "QUICK-REPLAY.md")[25-cell witness] offers a shorter check of persistence. Starting there cannot establish that the blank grid reaches the cycle.

*Review*  AI assisted the draft and checks. The independent computational replay leaves human peer review outstanding.]
