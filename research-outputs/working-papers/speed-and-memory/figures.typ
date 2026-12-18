#import "../../press.typ": ink, red, grey, face, hair, label

// Both editions draw the ordinary interior row of PROOF.md §8 in cycle coordinates.
#let row-plate = block(width: 176mm)[
  #set text(font: face, fill: ink)
  #set par(spacing: 0pt, leading: 0pt)
  #let stages = (
    ("Before descent", (0,0,0,1,4), (3,4)),
    ("After descent", (1,4,4,2,4), (0,1,3,4)),
    ("After return", (1,4,4,3,5), (0,1)),
  )
  #let cols = (45mm, 20mm, 20mm, 20mm, 20mm, 20mm, 31mm)
  #grid(columns: cols, align: horizon, label[ROW STATE],
    ..("−2","−1","0","+1","+2").map(n => align(center, text(size: 11pt, weight: 700, n))),
    align(right, label[LIVE]))
  #v(3mm)
  #for (name, colours, live) in stages {
    line(length: 100%, stroke: hair)
    v(3mm)
    grid(columns: cols, align: horizon, text(size: 13pt, weight: 700, name),
      ..colours.enumerate().map(((k, c)) => align(center, square(size: 18mm,
          fill: if k in live {red} else {rgb("#eeeee9")},
          align(center+horizon, text(size: 21pt, weight: 800, fill: if k in live {white} else {grey}, str(c)))))),
      align(right, text(fill: red, size: 23pt, weight: 900, str(live.len()))))
    v(3mm)
  }
  #line(length: 100%, stroke: hair)
]

// Exact join clock from §5. The dashed comparison repeats the first duration.
#let clock-plate = block(width: 140mm, height: 66mm)[
  #set text(font: face, size: 9.5pt, weight: 700, fill: ink)
  #let t(j) = 108*j*j + 2926*j
  #assert(t(1) == 3034 and t(40) == 289840)
  #let x(j) = 14mm + j*2.33mm
  #let y(t) = 54mm - t*0.00015mm
  #place(top+left, label[UPDATES  /  THOUSANDS])
  #for i in range(4) {
    place(top+left, dx: 0mm, dy: y(i*100000)-1.3mm, block(width: 11mm, align(right, str(i*100))))
    place(top+left, line(start: (x(0), y(i*100000)), end: (x(40), y(i*100000)), stroke: if i == 0 {.65pt+ink} else {hair}))
  }
  #for j in range(0,41,step: 10) {
    place(top+left, dx: x(j)-5mm, dy: 56mm, block(width: 10mm, align(center, str(j))))
  }
  #place(top+left, dx: x(0), dy: 63mm, label[NUMBER OF NINE-COLUMN ADVANCES])
  #place(top+left, line(start: (x(0),y(0)), end: (x(40),y(40*t(1))), stroke: (paint: ink, thickness: .9pt, dash: "dashed")))
  #for j in range(41) {
    place(top+left, dx: x(j)-.83mm, dy: y(t(j))-.83mm, circle(radius: .83mm, fill: red))
  }
  #place(top+left, dx: 111mm, dy: y(t(40))-1.3mm, text(fill:red)[289,840])
  #place(top+left, dx: 111mm, dy: y(t(40))+3mm, [RLRLLL])
  #place(top+left, dx: 111mm, dy: y(40*t(1))-1.3mm, [121,360])
  #place(top+left, dx: 111mm, dy: y(40*t(1))+3mm, [Fixed wait])
]

#set page(width: auto, height: auto, margin: 3mm, fill: white)
#row-plate
#pagebreak()
#clock-plate
