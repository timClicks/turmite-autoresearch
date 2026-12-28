#import "../editorial.typ": editorial, margin-note
#import "../../press.typ": ink, red, label
#import "figures.typ": row-plate, clock-plate
#set document(date: datetime(year: 2026, month: 12, day: 29))
#let base = "https://github.com/timClicks/turmite-autoresearch/blob/a0a2fb728da55bb8eeaf0fd5943293493ce16589/experiments/"
#let records = base + "active/2026-12-record-speed/PROOF.md"
#let port = base + "archive/2026-12-05-llrlrl-highway/"
#let review = "https://github.com/timClicks/turmite-autoresearch/blob/30d5b4c089c6920c792343a62fd3c00f849d7e11/experiments/active/2026-12-record-speed/REFEREES.md#lean-replay"
#let steady = "https://github.com/oliverboersma/langtons-ant-4x4/blob/5596abe20bf15174450d7d2b05ef32931a3fd680/lean/Steady.lean"
#let source(url, body) = link(url, text(fill: red, underline(body)))

#show: editorial.with(
  title: "Escape without repetition", short: "SPEED AND MEMORY", issue: "06",
  author: "Turmite Autoresearch contributors", affiliation: none,
  headline: [Escape without \ repetition],
  deck: [Can an ant escape west without settling into a repeating route? Yes, if it slows down. From a finite start, displacement proportional to time at arbitrarily late instants forces a permanent highway.],
  hero: row-plate,
  legend: [One ordinary row of a prepared `RLRLLL` ant’s trail. Each number is a colour. Red marks a nonzero write that the ant will read again. After the return trip all five cells hold colour, yet only two still have work to do.],
  abstract: [The ant crosses nine new columns in 3,034 steps. The next nine take 216 more. Every crossing adds the same delay, as the ant goes back to read a growing part of its own trail.],
)

= What can a fast ant remember?

An ant reads the colour underfoot, turns left or right according to a fixed rule, changes that colour and steps to a neighbour. Give it finitely many coloured cells on an otherwise blank plane. Could it write a programme of delays for itself as it goes?

#margin-note[The switch][Place two extra cells ahead of the six-cell launch. The ant covers the same eight columns in 952 steps instead of 880. See the #source(port+"SCATTERING.md")[short switch].]
For `LLRLRL` we can arrange an irregular schedule by planting switches all the way to infinity. Each switch adds 72 steps. A finite supply runs out. It seemed possible that the ant could refill that supply by turning back occasionally, reading an old instruction and carrying it forward.

The obstacle applies to any single deterministic walker with finitely many internal states and colours. It may read and change only the cell underfoot. The other cells stay fixed. A step uses the same rule everywhere, with no clock or coordinates supplied from outside.

== A test at the frontier

Choose east as the direction of progress. Beyond the last planted cell, stop the clock at the first visit to each new column. Keep the heading and the whole board from $b$ columns behind the ant eastwards. Centre this view on the ant, including its north–south position.

If two such views agree and the intervening walk stayed in the first view, the ant can repeat that walk from the second position. Each new view lies inside the preceding one, so the argument repeats forever. That is a *highway*. The old trail farther west can look quite different.

#margin-note[Why finite?][The region began blank. The initial state and all colours read on the trip determine every write, even on detours.]
This view extends infinitely far. Yet if the last $b$ columns took at most $K b$ steps, only finitely many views are possible. Call that number $S$ or use any finite upper bound. Now a long run of fast advances must produce repeated views. To prevent a highway the ant must have slipped out of view between each matching pair.

The difficulty is that one trip back can break many matches. Imagine passing ten new columns, then turning back far enough to leave all ten views. Counting ten whole return trips would exaggerate the cost. We need to count individual steps.

== Can one long retreat cover every escape?

Group records into blocks of $4 S$. In each block, pair each fast record with a later match when one exists. At most $S$ last occurrences remain. If record $n$ pairs with a later record, some passage $i$ between them must retreat at least $b + i - n + 1$ columns from its own record.

That depth lies between $b+1$ and $b+4 S$. At passage $i$, different starting records demand different depths. Choose $b+4 S$ as the next view width and the new depths cannot overlap the old ones.

#margin-note[Example][With a three-column view behind the head, a fourth step west crosses the boundary.]
Suppose the walk first leaves the views of records 10 and 11 while retreating from record 12. With $b=3$, leaving the view from record 11 takes five steps west from the frontier. Leaving the one from record 10 takes six. We can count the fifth and sixth steps separately.

#pagebreak()
= Where the time goes

#margin-note[Slow records][Over $T$ steps, at most $T/K$ records fail the time test at each width. Each step enters at most $b$ of the windows of $b$ advances.]
Repeat the count for $k$ widths with $K = 2k$. Each depth paid for costs a step back and a step forward. Including the slow records and the ends of blocks, the #source(records)[full count] gives at least $(k+1)/2$ steps per new column on average for every sufficiently long advance without a highway. We can choose $k$ as large as we like.

Apply this in all four directions. Unless a highway forms, distance from the start divided by elapsed time tends to zero. The threshold for a sufficiently long advance grows extremely quickly with $k$. A speed estimate alone from a finite run cannot decide the outcome.

== A slower way out

The six-colour rule `RLRLLL` on a particular prepared board sweeps down a column and back. Every third sweep ends nine columns west and three rows north of the previous such stop. The heading is west again. Each sweep adds two rows to the next job.

#figure(clock-plate, caption: [The dots give exact arrival times for the prepared ant. The dashed line asks what would happen if each advance took the first 3,034 steps again. Both start at zero. The gap grows by 216 more steps with each successive advance.])

#margin-note[What counts?][A write is live just before a step if it left a nonzero colour and its next read is still ahead or due now. A finite replay can miss later reads.]
After $j$ advances the clock reads $108 j^2 + 2926 j$. The next advance takes only $3034 + 216 j$ steps. Even if the ant spent all those steps moving west, its distance would grow at most linearly in $j$ while the clock grows quadratically. It escapes at zero limiting speed.

At every sufficiently late step the number of live writes grows on the scale of the square root of elapsed time. The cover shows why. Apart from a bounded number of rows near the ends and the moving head, each row contributes two or four live cells. These are physical reads. A whole column of identical rows could take very few words to describe.

#block(width: 100%, stroke: (top: .7pt + ink), inset: (top: 7pt))[
  #set text(size: 9pt)
  #set par(leading: .42em)
  *Proofs · 29 December 2026*   Oliver Boersma #source(steady)[formalised T. S. McNamara’s speed theorem in Lean]. See the #source(review)[replay and review], #source(records)[record argument and row counts] and #source(port+"FORWARD-SPEED.md")[tilted-cut proof]. Lean also checks the underlying sweep. The live-write estimate remains a hand proof. Sublinear escape for `LLRLRL` remains open.
]
