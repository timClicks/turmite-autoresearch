"""Recheck two failures from a sparse north-facing walk, without flow or tail code."""
from collections import Counter
from pathlib import Path
from hashlib import sha256

HERE = Path(__file__).resolve().parents[1]
RESULTS = HERE / "results"


def sites_in_range(site, hops):
    area = {site}
    for _ in range(hops):
        faces = {(x-i, y-j) for x, y in area for i in (0, 1) for j in (0, 1)
                 if (x-i+y-j) % 2 == 0}
        area = {(u+i, v+j) for u, v in faces for i in (0, 1) for j in (0, 1)}
    return area


def verify_witnesses():
    checks = {45630: ((-7, -2), 1, 99, 40, 22), 1113894: ((0, 2), 2, 5, 2, 1)}
    pos, heading = 0j, -1j
    reads, left = Counter(), Counter()
    for t in range(1, max(checks)+1):
        turn = "RRLLR"[reads[pos] % 5]
        reads[pos] += 1
        left[pos] += int(turn == "L")
        heading *= 1j if turn == "R" else -1j
        pos += heading
        if t in checks:
            p, radius, a, b, gap = checks[t]
            area = sites_in_range(p, radius)
            centre = complex(*p)
            need = a*left[centre] - b*reads[centre]
            supply = sum(max(0, b*reads[z]-a*left[z]) for z in map(lambda s: complex(*s), area))
            assert need-supply == gap
            print(t, p, radius, reads[centre], left[centre], need, supply)


if __name__ == "__main__":
    verify_witnesses()
    for p in sorted(RESULTS.glob("*.csv")):
        print(p.name, sha256(p.read_bytes().replace(b"\r\n", b"\n")).hexdigest())
