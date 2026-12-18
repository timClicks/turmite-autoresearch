#import "../press.typ": *
#let note(title: "", number: "", body) = {
  set document(title: title, author: "T.S. McNamara")
  set text(font: face, size: 10.8pt, fill: ink, lang: "en", region: "GB")
  set par(leading: .54em, spacing: .78em, justify: false)
  set page(paper: "a4", margin: (left: 32mm, right: 30mm, top: 30mm, bottom: 27mm),
    header-ascent: 30%, header: [
      #grid(columns: (1fr, auto), label[FIELDNOTES    /    TECHNICAL NOTES], text(fill: red, label[NO. #number]))
      #v(1.5mm, weak: true)
      #line(length: 100%, stroke: 1.2pt + ink)
    ],
    footer: context [
      #grid(columns: (1fr, auto), text(size: 8.5pt)[T.S. McNamara   /   Accelerant Ltd, Wellington   /   December 2026], label[#counter(page).display("01")   /   #counter(page).final().first()])
    ])
  show heading.where(level: 1): it => block(above: 0pt, below: 24pt, sticky: true)[
    #set par(leading: .24em)
    #display(34pt, it.body)]
  show heading.where(level: 2): it => block(above: 18pt, below: 8pt, sticky: true)[#display(16pt, it.body)]
  set math.equation(numbering: "(1)")
  body
}
#let summary(body) = block(above: 15pt, below: 24pt, sticky: true)[
  #set par(leading: .43em)
  #text(size: 13.5pt, weight: 500, body)]
#let source(body) = {
  v(1fr)
  line(length: 100%, stroke: hair)
  set text(size: 8.7pt, fill: grey)
  set par(leading: .45em)
  body
}
