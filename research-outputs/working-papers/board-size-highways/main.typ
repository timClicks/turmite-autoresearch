#import "../editorial.typ": editorial, margin-note
#import "../../press.typ": ink, red, display, label
#let archive = "https://github.com/timClicks/turmite-autoresearch/blob/77575064faeeeee589db5daf20b17273212a7704/"
#let audit = archive + "experiments/archive/2026-10-late-highway-board-check/"
#let proof = "https://github.com/timClicks/turmite-autoresearch/blob/93f5016159bdcc6014abd2e6ed88ccb552df3e37/experiments/archive/2026-12-05-llrlrl-highway/"
#let ledger = read("../../../experiments/archive/2026-10-late-highway-board-check/results/classify.txt")
// Only rows in the per-rule verdict table end in a status.
#let tally(status) = ledger.split("== Ledger").last().split("\n").filter(row => row.split("┆").last().replace("│", "").trim() == status).len()
#let fillers = tally("filler")
#let rays = tally("ray")
#let matches = tally("confirmed")
#assert((fillers, rays, matches) == (25, 1, 28))

#let group(n, columns, colour, name, mark) = [
  #block(height: 59mm, width: 100%)[
    #align(left + bottom, grid(columns: columns, gutter: 2mm, ..range(n).map(i => mark)))
  ]
  #v(2mm)
  #line(length: 100%, stroke: .7pt + ink)
  #v(1mm)
  #text(fill: colour, display(28pt, str(n)))
  #v(1mm)
  #label(name)
]
#let outcomes = grid(columns: (58mm, 25mm, 82mm), column-gutter: 5.5mm,
  group(fillers, 5, red, "BOARD FILLERS", square(size: 10mm, fill: red)),
  group(rays, 1, red, "CUT SHORT", box(width: 10mm, height: 10mm)[
    #place(top + left, line(start: (0mm,10mm), end: (10mm,0mm), stroke: 3pt + red))
    #place(top + left, line(length: 7mm, start: (3mm,0mm), stroke: 3pt + red))
    #place(top + left, line(start: (10mm,0mm), end: (10mm,7mm), stroke: 3pt + red))
  ]),
  group(matches, 7, ink, "TWO-BOARD MATCHES", circle(radius: 5mm, fill: ink)),
)

#show: editorial.with(
  title: "When the board invents a highway", short: "BOARD SIZE", issue: "04",
  author: "Turmite Autoresearch contributors", affiliation: none,
  headline: [When the board \ invents a highway],
  deck: [The audit found 26 false alarms among 54 apparent highways. In one replay, a repeating path broke just four steps beyond the edge of the original board.],
  hero: outcomes,
  legend: [Each mark represents one candidate. The audit flagged the red squares by their footprint. A longer replay exposed the interrupted path marked by the arrow.],
  abstract: [On squares 32,768 and 65,536 cells wide, 28 paths began repeating at the same step with the same period and displacement. A later proof shows why one of those paths continues forever.],
)

= Four steps past the edge

#margin-note[The rule][`RLRRRRL` uses seven colours. The first letter gives the turn for colour zero.]
Near the end of a run on a square 1,024 cells wide, the ant moved four cells south every sixteen steps. It kept doing so until it left the square at step 4,145,548. The path looked like a _highway_, a repeating sequence of moves that carries the ant across the grid.

On a wider board we can follow the very same ant past the old boundary. At step 4,145,552 we look back sixteen steps. The ant is only two cells farther south. The edge determined which evidence we got to see.

#figure(
  block(width: 100%, height: 30mm)[
    #set text(size: 9pt)
    #for i in range(5) {
      let x = i * 28mm
      let distance = if i < 4 { 4 } else { 2 }
      let colour = if i < 4 { ink } else { red }
      place(top + left, dx: x, text(fill: colour, weight: 800, ("Old exit", "+1 step", "+2 steps", "+3 steps", "+4 steps").at(i)))
      for j in range(4) {
        place(top + left, dx: x, dy: 6mm + j * 4.4mm, square(size: 3.9mm, fill: if j < distance { colour } else { luma(231) }))
      }
      place(top + left, dx: x, dy: 26mm, text(fill: colour, str(distance) + " south"))
    }
  ],
  caption: [Each column measures the net displacement over the preceding sixteen moves. One filled square represents one cell. The horizontal displacement stays at zero.],
)

== What the detector sees

Start at the centre of a blank board facing north. The ant reads the colour underfoot, follows that colour’s turn, advances the colour cyclically and steps forward one cell. We count completed updates. At time $t$ the ant occupies $X(t)$ and is about to read $c(t)$.

Given a period $p$ and a nonzero displacement $d$, the #link(archive + "src/lean.rs#L251-L284")[census detector] finds the earliest onset from which every available comparison through escape satisfies

$ X(t+p) - X(t) = d. $

The last possible comparison ends at the boundary. A wider board extends the test without changing any of the earlier moves. #link("https://doi.org/10.1007/s11047-025-10018-9")[Gajardo, Lutfalla and Rao] use a different signal, repetition of the colours the ant reads. The two signals can start at different times.

== The period stays put while the onset moves

#figure(
  table(columns: (1fr, auto, auto, auto), align: (left, right, right, right), inset: 5pt,
    [*Side in cells*], [*Visited span*], [*Onset*], [*Exit step*],
    [1,024], [1,020 × 1,021], [4,141,534], [4,145,548],
    [2,048], [2,044 × 2,045], [16,670,174], [16,678,284],
    [4,096], [4,092 × 4,093], [66,893,278], [66,909,580]),
  caption: [The detector reports period 16 for `RLRRRRL` at every size. An independent #link("verify-filler.mjs")[JavaScript replay] checks the exits, bounding boxes and first failed comparison. It takes the onset and period from the archive.],
)

Double the width and the apparent onset comes about four times later. The bounding box nearly fills each board. That is a useful warning, though a bounding box says nothing about how many cells inside it the ant actually visited.

#pagebreak()
= The path a footprint misses

A second ant, `RLLLRLRRR`, left a much smaller footprint. On the 32,768 board its last stretch looked periodic from step 5,723,529,364, with period eight. The larger board reproduced the walk through the old exit. Then the ant turned along its own boundary. By six billion steps it still had not escaped.

#margin-note[The screen][A filler spanned at least 99% of the board in both dimensions. The audit chose that threshold after inspecting the data.]
The #link(audit + "results/classify.txt")[ledger] identifies 25 board fillers and this one truncated ray. A separate, preregistered scaling test on three fillers missed its 1% tolerance once in nine comparisons. The footprint test alone would have missed the ray altogether.

Of the other 28 candidates, 26 matched in the dedicated recheck and two in separate controls. These counts describe the detector and the two cohorts the #link(audit + "README.md")[audit] examined. They give no general error rate for highway detection.

= One highway, two starting times

For `RRLRLR`, doubling the board delayed escape but left three quantities fixed. On both boards the period was 220, the shift was two cells east and two north, and positional repetition began at step 1,076,356,698.

Reflect the board across its north–south axis. Swapping left and right turns `RRLRLR` into `LLRLRL`. The blank start and north heading survive reflection, as does the sequence of colours. With east and south positive, the displacement changes from $(2,-2)$ to $(-2,-2)$.

// These two runs are the same blank start, stopped by different boundaries.
#figure(
  table(columns: (1fr, 1fr, 1fr), align: (left, right, right),
    [*Side in cells*], [*Positional onset*], [*Exit step*],
    [32,768], [1,076,356,698], [1,078,080,519],
    [65,536], [1,076,356,698], [1,079,882,759]),
  caption: [The #link(archive + "experiments/archive/2026-10-highways-unresolved-rules-1e10-1e11/results/h1e10/chunk_46.csv#L11")[census row] and the #link(audit + "results/control_65536.csv#L2")[larger-board control] agree on when the path begins repeating.],
)

The #link(proof + "results/blank-start.txt")[last unequal reads] come at steps 1,076,356,749 and 1,076,356,969. One cell reads 1, the other 0. Both prescribe the same turn. The colours begin repeating permanently at step *1,076,356,750*, exactly 52 updates after the positions.

== What can we claim beyond the last step?

The #link(proof + "scripts/verify_blank.c")[verifier] follows the 63 cells read in one block and their forward translates. After 220 steps the heading returns and every colour needed by the next block is in place, shifted by the displacement. The check covers 54,198 cells inside the grid. Beyond it both cells in each comparison are blank. The #link("../llrlrl-blank-start/main.pdf")[companion paper] gives the induction and shows why no shorter period works.

Report the footprint, compare onset, period and drift across board sizes, and give the colour onset separately. The ledger calls a two-board match `confirmed`. The proof covers this blank start and its mirror. It leaves the other 27 matches open.

#text(size: 9pt)[*Sources and review*  #link("README.md")[Replay instructions and archived rows]  /  #link("https://doi.org/10.1016/0167-2789(86)90237-X")[Langton’s original model]. AI assisted the draft, certificate and checks. Independent human review is pending.]
