// Shared print palette and typesetting primitives.
#let ink = rgb("#171716")
#let red = rgb("#cf3015")
#let grey = rgb("#61615c")
#let hair = .45pt + rgb("#adada7")
#let face = "Lato"
#let label(body) = text(font: face, size: 8pt, weight: 800, tracking: .65pt, body)
#let display(size, body) = text(font: face, size: size, weight: 900, tracking: -.032em, body)

// Relative boundary share on a doubling window. Coordinates are in mm.
#let octave-plot() = block(width: 100%, height: 54mm)[
  #set text(font: face, size: 9pt, weight: 700)
  #let y(x) = 42mm - 128mm * (calc.pow(x, -1/3) - 1)
  #let curve = range(101).map(i => (i * 1.1mm, y(.5 + i/200)))
  #let mean = 3 * (1 - calc.pow(2, -2/3))
  #let level = 42mm - 128mm * (mean - 1)
  #place(top + left, polygon(fill: rgb("#f9ded3"), (0mm,42mm), ..curve))
  #for i in range(100) {
    place(top + left, line(start: curve.at(i), end: curve.at(i+1), stroke: (paint: red, thickness: 1.6pt, cap: "round")))
  }
  #place(top + left, dy: level, line(length: 110mm, stroke: (paint: ink, thickness: .8pt, dash: "dashed")))
  #place(top + left, dy: 42mm, line(length: 110mm, stroke: .7pt + ink))
  #place(top + left, dy: 1mm, text(fill: red)[1.260])
  #place(top + left, dx: 64mm, dy: 15mm, text(fill: red)[Boundary share])
  #place(top + left, dx: 114mm, dy: level - 1.4mm)[1.110  Mean]
  #place(top + left, dx: 114mm, dy: 40.6mm)[1.000  End]
  #place(top + left, dy: 45mm)[$T/2$]
  #place(top + left, dx: 106mm, dy: 45mm)[$T$]
  #place(top + left, dx: 43mm, dy: 45mm)[Elapsed steps]
]
