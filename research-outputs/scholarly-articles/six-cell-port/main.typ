#let ink = rgb("#162d40")
#let teal = rgb("#006960")
#let pale = rgb("#e9f4f1")
#let rev = "bf01c746c1fd3fe000bcd4bb0fb805ed3eef3a81"
#let base = "https://github.com/timClicks/turmite-autoresearch/"
#let archive = base + "tree/" + rev + "/experiments/archive/2026-12-05-llrlrl-highway"
#set document(title: "Six cells to launch a highway", author: "Turmite project • review draft")
#set page(paper: "a4", margin: (x: 24mm, top: 24mm, bottom: 23mm),
  header: text(8.5pt, fill: teal, tracking: .7pt)[TURMITE   /   GENERALISED ANTS #h(1fr) REVIEW DRAFT   ·   18 DEC 2026],
  footer: text(9pt, fill: ink)[Six cells to launch a highway #h(1fr) #context counter(page).display("1 / 1", both: true)])
#set text(font: "Libertinus Serif", size: 12.5pt, fill: ink)
#set par(leading: .65em)
#show heading: it => text(fill: teal, it)
#show link: it => text(fill: teal, it)
#let claim(body) = block(fill: pale, inset: 11pt, width: 100%, body)
#let small(body) = text(size: 10.5pt, body)
#let tab(..args) = table(stroke: none, inset: (x: 8pt, y: 5pt),
  fill: (_, y) => if y == 0 {teal} else if calc.odd(y) {pale},
  ..args)
#let head(t) = text(fill: white, weight: "bold", t)

#text(29pt, weight: "bold")[Six cells to launch a highway] \
#text(15pt, fill: teal)[Minimal seeds and programmable delays for the LLRLRL ant]
#v(8pt)
*Abstract.* How many coloured cells does it take to send an ant permanently into an otherwise blank half-plane? For the six-colour rule LLRLRL the sharp answer is six. An exhaustive computation bounds the first exit time with five cells by 7,922 updates, and a seed attains the bound. With six, a finite certificate proves perpetual translation after 735 updates. Two more cells can delay a passage by 72 updates while restoring the same endpoint, heading, highway phase and colours needed for the next passage. The choices compose in any finite order and cost two cells per delay even for position alone. Bounded passages from finite seeds force eventual periodicity. Allowing infinite initial support gives an interval of limiting velocities.

= 1. The boundary problem

Use integer coordinates with east and south positive. At time $t$, after $t$ updates, the ant reads colour $c$ underfoot. It turns right for $c in {2,4}$ and left otherwise, writes $(c+1) mod 6$ and advances one unit. The six letters are indexed from zero. A seed specifies initially nonzero cells. All unlisted cells start at zero.

Start at $(0,0)$ facing north on the boundary of $H = { (x,y) : y <= 0 }$. An exit occurs on arrival at $y=1$. A highway repeats its sequence of read colours and heading with a fixed nonzero translation each period. We allow a transient entirely inside $H$. The initial cell counts if coloured.

#claim[*Theorem 1.* Every seed of at most five cells in $H$ exits by time 7,922. Six cells suffice to stay in $H$ forever and enter a highway of least read-colour period 220 with displacement $d=(2,-2)$.]

The restriction on the transient matters. With permission to cross the boundary the blank start itself eventually reaches a highway [3]. The theorem gives no minimum for immediate entry.

== Relation to earlier work

Ke [1] established a four-cell threshold for the classical ant and developed composable scattering. We use that approach for a different rule. Gajardo, Lutfalla and Rao [2] report highways of periods 220 and 244 for LLRLRL. Our questions concern the cost of launching one and the time required to travel between repeatable configurations. We identify the target by its full cyclic colour word [3]. Period and drift alone would leave that choice ambiguous.

#pagebreak()
= 2. Covering an unbounded set of seeds

*First-read lemma.* Record only nonzero initial cells that the ant encounters, ordered by their first reads. For any finite prefix, setting all unencountered initial cells to zero preserves every read and the final pose.

*Proof.* At a new site the recorded colour, or zero if absent, is precisely the initial colour. At a revisit the most recent write fixes the colour, even if it is zero. Equal reads force equal writes, turns and steps. Induction from the initial pose proves the assertion. $square$

== A finite verification of universal exit

Start with the empty list. Replay each list from the origin with all other cells zero until exit. Fail the verification if still inside after 7,922 updates. For a list of length less than five, take every fresh site encountered strictly after the last listed first read (all fresh sites for the empty list). Append that site in turn with each colour from 1 through 5 and replay each child from scratch.

Why does this cover even a putative infinite path? Suppose an actual board has followed the list up to its last discovery. Until its next nonzero discovery the zero completion agrees step for step. If there is a next discovery before exit, its site is therefore among the children. If there is none, the verified exit applies directly. At most five discoveries are possible. Conversely each child preserves its parent's trace up to the new first read. Deleting the last discovery gives a unique parent. Thus no spatial cutoff or assumption of eventual exit enters the argument.

#align(center)[#tab(columns: (auto, auto, auto), align: right,
  head[Discoveries],head[Effective exits],head[Latest exit],
  [0],[1],[2], [1],[10],[30], [2],[115],[86], [3],[3,015],[330],
  [4],[118,485],[2,594], [5],[6,071,375],[7,922])]
#small[*Table 1.* Counts group boards by discoveries before exit. Arbitrarily many placements of unseen cells may represent the same effective seed.]

The archived C traversal branches at first reads and restores the board on return. Its time and coordinate guards abort on contact. A second implementation using the Rust reference ant replayed all 6,193,001 lists and reproduced every row [4]. The following triples $(x,y,c)$ attain the final bound, exiting at $(3,1)$.
$ (-1,0,4), quad (-1,-2,2), quad (-3,-2,2), quad (0,-5,4), quad (-1,-7,1). $

#pagebreak()
= 3. Proving permanent motion

#grid(columns: (auto, 1fr), gutter: 18pt,
  [#table(columns: 6, inset: 6pt, stroke: .35pt + white, align: center,
    ..("-7","3",".",".",".",".","-6",".",".",".",".",".","-5",".",".",".",".",".","-4",".",".","4",".",".","-3",".",".",".",".",".","-2",".",".",".",".","3","-1",".","1",".",".","2","0",".",".",".","2",".","y/x","-3","-2","-1","0","1").enumerate().map(pair => {
      let (i, s) = pair
      let axis = i >= 48 or calc.rem(i,6) == 0
      table.cell(fill: if axis {white} else if s == "." {pale} else {teal},
        text(size: 9pt, fill: if axis {ink} else {white}, if s == "." {[] } else {s}))
    }))],
  [*Figure 1. The six-cell seed.* Each filled square gives its initial colour. The ant starts on the bottom-row 2, facing up. Blank squares and the rest of the plane are zero.

  At time 735 the ant is at $(0,-7)$ facing east. At 955 it is at $(2,-9)$ facing east again. All reads through this block and the preceding transient lie in $H$. The block reads 63 distinct sites. Its word equals the blank-start word [3] at phase zero, with the path rotated.])

== A finite test for the infinite tail

Let $F$ be the sites read in one block, $U = union.big_(k >= 0) (F + k d)$, and $C_t$ the board at time $t$. With equal endpoint headings and displacement $d$, the required test is
$ C_735 (p) = C_955 (p+d) quad "for every" p in U. $

It suffices to intersect $U$ with the union of the two aligned nonzero supports. Elsewhere both colours are zero. Ray membership amounts to testing whether the difference from some footprint site is a nonnegative integer multiple of $d$. All 28 candidate pairs agree [4]. The next block therefore executes the same reads and writes translated by $d$. Since $U+d subset.eq U$, that execution restores the same equality one translate farther on. Induction proves persistence, and northward drift keeps all translates in $H$.

The word fails every proper divisor of 220 as a period. Reads 734 and 954 differ (1 and 0), giving exact onset for colour periodicity. This completes Theorem 1.

== Preserving an observation

Enclose any finite initial support, finite observed path and finite exclusion set in a square. Nontrivial generalised ants are unbounded [2, §2]. At first exit the ant faces normally outwards. Place Figure 1 in the initial board, rotated to that heading with origin at the first exterior cell. The entire outward half-plane was untouched. All moves through arrival are unchanged, and the six-cell proof applies from that instant. The read at arrival may change.

#pagebreak()
= 4. Two ways to cover the same distance

Add colour 1 at $A=(197,-211)$ to Figure 1. The first contact at 22,826 changes the future. From 23,115 the ant repeats a least-period-244 word with displacement $d$. With no further additions this persists forever. Keeping the first addition and placing colour 2 at $(402,-416)$ interrupts that word at 47,736. Seventeen updates later the original 220-word resumes at phase 106. The forward tests of §3 compare 47 and 36 pairs for the two respective tails [4].

For a shorter round trip, move the second cell back by $100d$ to $B=(202,-216)$. Contact now occurs at 23,336. This leaves just 221 reads of the slower word, less than a full period. The return at 23,353 is followed by one complete 220-cycle. Measure both alternatives from time 22,621, at $r=(197,-208)$ facing east, phase 106.

#align(center)[#tab(columns: (auto,auto,auto,auto), align: right,
  head[Slot],head[Extra cells],head[Duration],head[Endpoint],
  [0],[none],[880],[$r+(8,-8)$],
  [1],[$A,B$],[952],[$r+(8,-8)$])]
#claim[*Theorem 2.* Write $D=(8,-8)$. For any binary word of length $N$ and weight $w$, put the pair $A,B$ with colours 1, 2 at offsets $j D$ for each one, numbering from zero. These $6+2w$ initial cells give the specified passages in order. At time
$ 22621 + 880 N + 72 w $
the ant is at $r+N D$ facing east, phase 106. The original highway continues forever. The entire trajectory stays in $H$.]

For example, 01 and 10 both end at time 24,453 with the same pose. At the intermediate join their arrival times differ by 72. The order controls the schedule even when total time and support size are fixed.

== What has to agree at a join?

Let $F_0,F_1$ be the read sites in the two half-open time intervals of the table. Let $U$ be the forward sweep of the ordinary 220-cycle from the common entry. Test the region
$ R = U union union.big_(k >= 0) ((F_0 union F_1) + k D). $
It contains both footprints and $R+D subset.eq R$ because $D=4d$. For each isolated slot the verifier compares the clean entry board at $p$ with its output at $p+D$ for every $p in R$. All 38 potentially nonzero pairs agree in each case. Both final poses are the required translates. The comparison covers sites a straight continuation might never use.

#pagebreak()
= 5. Composing the choices

The remaining issue is that later switches are present from time zero. The sites share a diagonal, but their east coordinates differ by 5, so the two progressions with stride 8 are disjoint. The prefix before 22,621 misses both rays $A+j D,B+j D$ for $j>=0$, and neither slot footprint meets either ray for $j>=1$. These are finite checks of differences between sites, as in §3. The seed is disjoint from the rays. Thus later additions remain unread and unchanged through the current passage.

Remove those future additions for the comparison at the join. The equality on $R$ restores the clean entry wherever the following slot could read. Restoring the additions gives exactly the prescribed next choice with all later additions intact. Induction proves Theorem 2, since $U$ also certifies the final unmodified tail. Each translated passage stays in $H$.

*Why wait one cycle?* Ending at the first return of phase 106 would give a stride of $(6,-6)$. At the aligned site $(195,-210)$ the input colour is 2 and the output is 0. Two successive shortened scattering slots first disagree with the predicted trace at 23,821 [4]. This rules out that shortcut. It gives no general minimum guard time.

== Corollary for infinite initial colourings

For an infinite binary sequence place the same pairs for all its ones. The ray exclusions still apply to every finite prefix. Let $w_N$ count ones among the first $N$ bits. If $w_N/N -> rho$, dividing the position at each join by the time in Theorem 2 gives the limiting velocity in cells per update
$ v(rho) = D / (880+72rho), quad 0 <= rho <= 1. $
The displacement and elapsed time within any unfinished slot are bounded by 952, so the same limit holds between joins. Every density occurs by taking $w_N=floor(N rho)$. Conversely, if the density fails to converge then the join velocities have distinct subsequential limits. Alternating constant blocks of lengths $2^(2^j)$ suffice. These sequences encode choices in the initial colouring. Every finite program above eventually returns to the ordinary speed.

== What does one delay cost?

Even when only the positions are prescribed, the minimum support for the entire prefix and the $N$ slots of Theorem 2 is *exactly* $6+2w$. At least six initially coloured cells must already have been read before slot entry. Otherwise erasing unread cells would contradict Theorem 1. Each slow slot then requires two further sites untouched by the prefix and all earlier slots, by the ray exclusions above.

The positions determine turns. Relative to the slot start the first two departures from the translated $A$ occur at offsets 205 and 209, turning left then right [5]. A blank cell would turn left twice. The first departure from the translated $B$ at 715 turns right, impossible from zero. Theorem 2 attains the bound. Thus even a periodic sequence with infinitely many slow slots cannot follow these precise paths from a finite seed.

#pagebreak()
= 6. Can the ant write its own switches?

Allow the ant to change the path between joins, even to write ahead. A more general obstruction remains.

#claim[*Theorem 3.* For a nontrivial generalised ant with finite initial support, suppose successive joins lie at $p_j=p_0+j D$, $D != 0$. If every passage stays within a fixed distance $b$ of its starting join, the ant eventually follows a translating highway.]

*Proof.* At a join erase every nonzero cell the ant will never read again. The entire future is preserved. A first differing read would have to occur at an erased site, which the original path never visits. This argument uses the actual infinite future.

At sufficiently late joins the finite support present at the first join lies outside all future passage balls. Each retained site at join $n$ was therefore written in a passage $i<n$ and will be read in a passage $j>=n$. It is within $b$ of both $p_i$ and $p_j$. By convexity it is within $b$ of $p_n$.

Centre the retained board on the ant. Only finitely many colourings of this ball and four headings are possible. Two joins have identical retained states. Their futures agree up to the nonzero translation between them, proving the claim. $square$

Any uniform duration bound, including 952, supplies such a radius. A fixed finite-state observer of the resulting periodic moves and reads also eventually repeats. Thus an autonomous schedule of bounded passages cannot be aperiodic. Selecting convenient revisits after the fact can introduce choices external to the ant.

== What an exception would require

The erasure argument applies at arbitrary times. If the retained radius were bounded infinitely often, two centred states would repeat. A zero shift would trap the ant, impossible by [2, §2]. Thus on any non-highway the radius tends to infinity. Across every sufficiently late time there must be a distant nonzero site awaiting a reread. Unbounded detours are necessary for aperiodic timing. Whether a finite LLRLRL seed can sustain such detours while still advancing through these targets remains open here.

#v(3pt)
#small[
*References and computational evidence* \
[1] H. Ke. #link("https://doi.org/10.5281/zenodo.23675974")[Four-Cell Ports and Composable Highway Scattering for Langton’s Ant]. Preprint, 2026. \
[2] A. Gajardo, V. Lutfalla and M. Rao. #link("https://arxiv.org/abs/2409.10124")[Ants on the highway]. Preprint, 2024, §§2–3. \
[3] Turmite project. #link(base+"blob/"+rev+"/research-outputs/working-papers/llrlrl-blank-start/paper.md")[Companion blank-start note]. See also the archived word in [4]. \
[4] Turmite project. #link(archive)[LLRLRL archive] at #raw(rev.slice(0,12)) and companion Rust replay #raw("ae38478ca420"). The archive includes inputs, code and output for each finite certificate. AI-assisted draft and verification. Human review pending. \
[5] #link("https://github.com/timClicks/turmite-autoresearch/tree/4030fe6fb70da53cdcaaf002d6647bc09794555f/experiments/archive/2026-12-05-llrlrl-highway/FINITE-SEED.md")[Position check and finite-seed argument], companion archive revision #raw("4030fe6fb70d").
]
