// Each ordinate uses the denominator from the same row as its step count.
#import "../press.typ": *
#let control(rows) = block(width: 100%, height: 54mm)[
  #set text(size: 8.6pt, weight: 700)
  #let data = rows.filter(r => int(r.k) >= 12)
  #let y(v) = 40mm - (v - 1) * 120mm
  #let x(k) = 14mm + (k - 12) * 9mm
  #for v in (1, 1.1, 1.2, 1.3) {
    place(top + left, dx: 1mm, dy: y(v)-1mm, text(if v == 1 { "1.0" } else { str(v) }))
    place(top + left, dx: 10mm, dy: y(v), line(length: 99mm, stroke: if v == 1 { .8pt + ink } else { .35pt + luma(200) }))
  }
  #place(top + left, dx: 111mm, dy: 39mm)[Final share]
  #place(top + left, dx: 10mm, dy: y(1.1071), line(length: 99mm, stroke: (paint: red, thickness: .9pt, dash: "dashed")))
  #place(top + left, dx: 111mm, dy: y(1.1071)-1mm, text(fill: red)[1.1071  Model])
  #for k in range(12,23) {
    let group = data.filter(r => int(r.k) == k)
    assert(group.len() == 8)
    let values = group.map(r => int(r.boundary_steps) / calc.pow(2,k) * int(r.area) / int(r.perimeter))
    for (i,v) in values.enumerate() {
      assert(1 <= v and v <= 1.3)
      place(top + left, dx: x(k)+(i - 3.5)*.9mm - .5mm, dy: y(v)-.5mm, circle(radius: .5mm, fill: grey))
    }
    place(top + left, dx: x(k)-2.4mm, dy: y(values.sum()/8)-.35mm, rect(width: 4.8mm, height: .7mm, fill: ink))
    place(top + left, dx: x(k)-1.7mm, dy: 42mm, text(str(k)))
  }
  #place(top + left, dx: 28mm, dy: 49mm)[Window start  /  exponent $k$ in $2^k$ steps]
]
