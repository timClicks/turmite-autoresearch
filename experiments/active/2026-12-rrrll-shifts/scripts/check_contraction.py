"""Recount the residence counterexamples and check the algebra in CONTRACTION.md."""
import csv
from collections import Counter
from fractions import Fraction
from pathlib import Path

TABLE = Path(__file__).resolve().parents[1] / "results" / "contraction.csv"
WORDS = ("RRRLL", "RRLLR", "RLLRR", "LLRRR", "LRRRL")
WEIGHT = (0, 2, 4, 6, 3)


def clock_checks():
    critical, ratios = [], []
    for p, word in enumerate(WORDS):
        c = 0
        for i in range(1, 158):
            c += word[(i-1) % 5] == "L"
            assert 5*c - 2*i == WEIGHT[p] - WEIGHT[(p+i) % 5]
            if 49*c >= 20*i:
                critical.append(i)
                assert 76*c - 31*i <= 90
            else:
                ratios.append(Fraction(c, i))
            if p < 3:
                assert 3*c <= 2*i
        # Each further period decreases 49c-20i by 2 and 76c-31i by 3.
    assert max(critical) == 147 and max(ratios) == Fraction(31, 76)


def replay(word, stops):
    """Independent sparse replay. Track the right square by its centre."""
    pos, h = 0j, -1j
    reads = Counter()
    path, crossed = [], []
    origin = (1+1j)/2

    def face():
        centre = pos - h/2 + h*1j/2
        delta = centre - origin
        return centre, int(max(abs(delta.real), abs(delta.imag)))

    path.append(face())
    for t in range(1, max(stops)+1):
        left = word[reads[pos] % 5] == "L"
        reads[pos] += 1
        h *= -1j if left else 1j
        pos += h
        path.append(face())
        crossed.append(left)
        if t in stops:
            for d in range(1+max(r for _, r in path[:-1])):
                b = sum(r == d for _, r in path[:-1])
                v = sum(r > d for _, r in path[:-1])
                c = sum(turn and max(x[1], y[1]) > d
                        for turn, x, y in zip(crossed, path[:-1], path[1:], strict=True))
                f = len({centre for centre, r in path if r > d})
                yield (t, d), (b, v, c, f)


def check():
    clock_checks()
    with TABLE.open() as src:
        table = list(csv.DictReader(src))
    for word in WORDS:
        rows = [r for r in table if r["rule"] == word]
        stops = {int(r["t"]) for r in rows if 0 < int(r["t"]) <= 2048}
        known = dict(replay(word, stops))
        summary = {}
        for r in rows:
            d, t, n, den, b, v, c, f = (int(r[k]) for k in
                ("d", "t", "numerator", "denominator", "B", "V", "C", "F"))
            kind = r["ratio"]
            if not t:
                assert kind == "V/C" and not any([n, den, b, v, c, f])
                continue
            if t in stops:
                assert (b, v, c, f) == known[t, d]
            u, x = b+v, 5*c-2*(b+v)
            assert 0 < b <= u <= t and f <= v+1 and c <= u
            assert (n, den) == {"V/B": (v,b), "F/B": (f,b),
                               "X/B": (x,b), "V/C": (v,c)}[kind]
            assert kind != "V/C" or 2*c >= u
            assert 20*v <= 49*c+140 and 17*c <= 14*u+12*b
            assert x <= 2*WEIGHT[WORDS.index(word)]*f
            assert v <= 49*b + 294*f + 350
            summary.setdefault(kind, []).append((Fraction(n, den), -t, d))
        print(word, {k: str(max(val)[0]) for k, val in summary.items()})
        print("P15 failures", [(d, -t) for value, t, d in summary.get("V/C", [])
                               if value > Fraction(3, 2)])


if __name__ == "__main__":
    check()
