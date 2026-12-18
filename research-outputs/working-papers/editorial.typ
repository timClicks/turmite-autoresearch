#import "../press.typ": *
#let margin-note(title, body) = place(left, dx: -36mm, block(width: 30mm, inset: (top: 4pt), stroke: (top: hair))[
  #set text(size: 8.6pt, fill: grey)
  #set par(leading: .47em, spacing: 4pt)
  #text(fill: red, weight: 800, title)

  #body
])
#let editorial(title: "", headline: [], short: "", issue: "", deck: [], abstract: [], hero: "", legend: [], author: "T.S. McNamara", affiliation: [Accelerant Ltd \ Wellington], body) = {
  set document(title: title, author: author)
  set text(font: face, size: 10.8pt, fill: ink, lang: "en", region: "GB")
  set par(justify: false, leading: .53em, spacing: .79em)
  set page(paper: "a4", margin: (left: 53mm, right: 17mm, top: 25mm, bottom: 23mm),
    header-ascent: 28%, header: context if counter(page).get().first() > 1 [
      #set par(spacing: 0pt, leading: 0pt)
      #grid(columns: (1fr, auto), [ #text(fill: red, label(issue))#h(3mm)#label[FIELDNOTES]], label(short))
      #v(2mm, weak: true)
      #line(length: 100%, stroke: .65pt + ink)
    ],
    footer: context if counter(page).get().first() > 1 [
      #place(left, dx: -36mm, text(size: 11pt, weight: "bold", counter(page).display("01")))
      #grid(columns: (1fr, auto), text(size: 8pt, title), text(size: 8pt, author))
    ])
  set heading(numbering: "1.1")
  show heading.where(level: 1): it => block(above: 19pt, below: 16pt, sticky: true)[
    #set text(size: 23pt, weight: 900, tracking: -.65pt)
    #set par(leading: .3em)
    #if it.numbering != none {place(left, dx: -36mm, text(fill: red, context counter(heading).display("01")))}
    #it.body]
  show heading.where(level: 2): it => block(above: 14pt, below: 7pt, sticky: true)[
    #set text(size: 14pt, weight: 800, tracking: -.2pt)
    #set par(leading: .36em)
    #place(left, dx: -36mm, text(fill: red, context counter(heading).display("1.1")))
    #it.body]
  show heading.where(level: 3): it => block(above: 11pt, below: 5pt, sticky: true)[
    #text(weight: "bold", fill: red, it.body)]
  set math.equation(numbering: "(1)")
  set figure(gap: 7pt)
  show figure: set block(above: 14pt, below: 14pt)
  show figure.caption: it => align(left, block(width: 100%, stroke: (top: .5pt + ink), inset: (top: 6pt))[
    #set text(size: 9.2pt)
    #set par(leading: .46em)
    #place(left, dx: -36mm, text(weight: "bold", fill: red)[#it.supplement #it.counter.display(it.numbering)])
    #it.body])
  set table(stroke: (x, y) => (bottom: if y == 0 { .8pt + ink } else { .35pt + luma(170) }), inset: 4pt)
  show table: set text(size: 9pt)
  show raw: set text(font: "DejaVu Sans Mono", size: .88em)
  set list(spacing: 5pt)
  set enum(spacing: 5pt)
  set page(margin: (x: 17mm, top: 15mm, bottom: 16mm))
  grid(columns: (36mm, 1fr, auto), align: bottom,
    display(17pt, [Fieldnotes]), label[DISCRETE DYNAMICS], label[DECEMBER 2026])
  v(1mm)
  line(length: 100%, stroke: 1.15pt + ink)
  v(4mm)
  grid(columns: (1fr, auto), [
    #set par(leading: .245em)
    #display(if issue == "01" { 57pt } else { 48pt }, headline)
  ], text(fill: red, display(49pt, issue)))
  v(9mm)
  grid(columns: (36mm, 1fr), text(fill: red, label[WORKING PAPER]), [
    #set par(leading: .38em)
    #text(size: 14pt, weight: 500, tracking: -.13pt, deck)])
  v(1fr)
  if type(hero) == str { image(hero, width: 100%) } else { hero }
  v(3mm)
  grid(columns: (36mm, 1fr), label[ON THE COVER], [
    #set par(leading: .42em)
    #text(size: 9pt, legend)])
  v(1fr)
  line(length: 100%, stroke: .8pt + ink)
  grid(columns: (36mm, 1fr), [
    #text(size: 9pt)[*#author*#if affiliation != none [ \ #affiliation]]
  ], [
    #set text(size: 11.6pt)
    #set par(leading: .45em)
    #abstract])
  pagebreak()
  set page(margin: (left: 53mm, right: 17mm, top: 25mm, bottom: 23mm))
  body
}
