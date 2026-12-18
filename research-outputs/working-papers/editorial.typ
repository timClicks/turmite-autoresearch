// One grid for the three papers. The left rail carries section numbers and folios.
#let ink = rgb("#151515")
#let red = rgb("#d62e12")
#let rail = 36mm
#let label(body) = text(size: 8pt, weight: "bold", tracking: .55pt, body)
#let editorial(title: "", headline: [], short: "", issue: "", deck: [], abstract: [], hero: "", legend: [], body) = {
  set document(title: title, author: "T.S. McNamara")
  set text(font: "Arial", size: 10.4pt, fill: ink, lang: "en", region: "GB")
  set par(justify: false, leading: .55em, spacing: .86em)
  set page(paper: "a4", margin: (left: 43mm, right: 21mm, top: 25mm, bottom: 23mm),
    header-ascent: 28%, header: context if counter(page).get().first() > 1 [
      #set par(spacing: 0pt, leading: 0pt)
      #grid(columns: (1fr, auto), [ #text(fill: red, label(issue))#h(3mm)#label[FIELDNOTES]], label(short))
      #v(2mm, weak: true)
      #line(length: 100%, stroke: .65pt + ink)
    ],
    footer: context if counter(page).get().first() > 1 [
      #place(left, dx: -22mm, text(size: 11pt, weight: "bold", counter(page).display("01")))
      #grid(columns: (1fr, auto), text(size: 8pt, title), text(size: 8pt)[T.S. McNamara])
    ])
  set heading(numbering: "1.1")
  show heading.where(level: 1): it => block(above: 19pt, below: 10pt, sticky: true)[
    #set text(size: 21pt, weight: "bold", tracking: -.6pt)
    #set par(leading: .3em)
    #if it.numbering != none {place(left, dx: -22mm, text(fill: red, context counter(heading).display("01")))}
    #it.body]
  show heading.where(level: 2): it => block(above: 14pt, below: 7pt, sticky: true)[
    #set text(size: 13pt, weight: "bold", tracking: -.2pt)
    #set par(leading: .36em)
    #place(left, dx: -22mm, text(fill: red, context counter(heading).display("1.1")))
    #it.body]
  show heading.where(level: 3): it => block(above: 11pt, below: 5pt, sticky: true)[
    #text(weight: "bold", fill: red, it.body)]
  set math.equation(numbering: "(1)")
  set figure(gap: 7pt)
  show figure: set block(above: 14pt, below: 14pt)
  show figure.caption: it => align(left, block(width: 100%, stroke: (top: .5pt + ink), inset: (top: 6pt))[
    #set text(size: 8.7pt)
    #set par(leading: .46em)
    #place(left, dx: -22mm, text(weight: "bold", fill: red)[#it.supplement #it.counter.display(it.numbering)])
    #it.body])
  set table(stroke: (x, y) => (bottom: if y == 0 { .8pt + ink } else { .35pt + luma(170) }), inset: 4pt)
  show table: set text(size: 8.5pt)
  show raw: set text(font: "DejaVu Sans Mono", size: .88em)
  set list(spacing: 5pt)
  set enum(spacing: 5pt)
  set page(margin: (x: 21mm, top: 18mm, bottom: 18mm))
  line(length: 100%, stroke: 2pt + ink)
  grid(columns: (1fr, auto), [
    #text(size: 16pt, weight: "bold", tracking: -.45pt)[Fieldnotes]
    #v(1mm)
    #label[DISCRETE DYNAMICS]
  ], text(fill: red, size: 60pt, weight: "bold", tracking: -3pt, issue))
  v(9mm)
  block(height: 42mm)[
    #set text(size: 52pt, weight: "bold", tracking: -2.1pt)
    #set par(leading: .26em)
    #headline]
  grid(columns: (rail, 1fr), [#text(fill: red, label[WORKING PAPER]) \ #text(size: 8pt)[December 2026]], [
    #set text(size: 15pt, tracking: -.25pt)
    #set par(leading: .35em)
    #deck])
  v(1fr)
  image(hero, width: 100%)
  v(2mm)
  grid(columns: (rail, 1fr), label[ON THE COVER], text(size: 8.7pt, legend))
  v(1fr)
  line(length: 100%, stroke: .8pt + ink)
  grid(columns: (rail, 1fr), [
    #label[SUMMARY]
    #v(4mm)
    #text(size: 8.5pt)[*T.S. McNamara* \ Accelerant Ltd \ Wellington]
  ], [
    #set text(size: 11pt)
    #set par(leading: .48em)
    #abstract])
  pagebreak()
  set page(margin: (left: 43mm, right: 21mm, top: 25mm, bottom: 23mm))
  body
}
