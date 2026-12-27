# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Crossing excess on the driven RRLLR squares of DRIVE.md.

Replays the read schedule of examples/2026-12-rrrll-shifts-drive.rs symbolically
(no ant simulation): each scheduled read names a face (x, y) and a port. Every
read advances that site's colour by one from zero, so the final colour is the
read count mod 5. The final colours are compared with the assertions in that
checker, and the crossing excess 5C - 2I is summed from the RRLLR balances.

Usage: uv run --frozen experiments/active/2026-12-rrrll-shifts/scripts/driven_excess.py
"""
import sys

N, E, S, W = 0, 1, 2, 3
BAL = {0: 0, 1: -2, 2: -4, 3: -1, 4: 2}  # 5c - 2i by final colour, RRLLR


def site(x, y, port):
    return (
        x - y + int(port in (E, S)),
        -x - y + int(port in (S, W)),
    )


def schedule(n):
    reads = []

    def read(x, y, port):
        reads.append((x, y, port))

    def bounce(x, y):
        read(x, y, N)
        read(x, y + 1, W)
        read(x, y + 1, N)
        read(x, y + 1, E)
        read(x, y + 1, S)

    for x in range(n):
        read(x, -1, N)
        read(x, -1, N)
        bounce(x, -1)
    for y in range(n - 1):
        read(-1, y, E)
        read(n, y, W)
        for colour in (2, 3):
            read(-1, y, E)
            for x in range(n):
                if colour == 2:
                    read(x, y, N)
                else:
                    bounce(x, y)
                read(x, y, E)
    return reads


def ports_of_square(n):
    ports = {}
    for y in range(n):
        for x in range(n):
            for p in (N, E, S, W):
                ports.setdefault(site(x, y, p), []).append((x, y, p))
    return ports


def expected_colour(n, x, y, p):
    # Assertions at the end of check() in the drive example.
    if p == S:
        return 4
    if p == N:
        return 1 if y == n - 1 else 4
    rim = (x == 0 and p == W) or (x == n - 1 and p == E)
    if y == n - 1:
        return 1 if rim else 2
    return 4


def main():
    top = int(sys.argv[1]) if len(sys.argv) > 1 else 64
    print("n,reads,outside_reads,read_sites,sites_off_square,colour_mismatches,"
          "c0,c1,c2,c3,c4,crossings,excess,formula,excess_minus_outside")
    failures = 0
    for n in range(1, top + 1):
        reads = schedule(n)
        counts = {}
        for (x, y, p) in reads:
            s = site(x, y, p)
            counts[s] = counts.get(s, 0) + 1
        ports = ports_of_square(n)
        off = sum(1 for s in counts if s not in ports)
        mism = 0
        for s, owners in ports.items():
            got = counts.get(s, 0) % 5
            for (x, y, p) in owners:
                if expected_colour(n, x, y, p) != got:
                    mism += 1
        hist = [0] * 5
        for c in counts.values():
            hist[c % 5] += 1
        # crossings from the colour: RRLLR reads colours 2 and 3 as lefts
        crossings = 0
        for c in counts.values():
            crossings += sum(1 for k in range(c) if k % 5 in (2, 3))
        excess = sum(BAL[c % 5] for c in counts.values())
        assert excess == 5 * crossings - 2 * len(reads)
        # exterior reads: those based outside Q
        outside = 2 * n + n + sum(2 + 2 for _ in range(n - 1))
        formula = 4 * n * n - 6 * n - 2
        ok = off == 0 and mism == 0 and excess == formula
        failures += not ok
        print(",".join(map(str, [n, len(reads), outside, len(counts), off, mism,
                                 *hist, crossings, excess, formula,
                                 excess - outside])))
    print(f"# failures {failures} of {top}", file=sys.stderr)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
