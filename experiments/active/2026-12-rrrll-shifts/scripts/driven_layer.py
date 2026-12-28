# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Layer time B on the driven RRLLR squares of DRIVE.md (registration W1, W2).

Replays the read schedule of examples/2026-12-rrrll-shifts-drive.rs symbolically.
Each scheduled read names the face (x, y) the ant stands on and the port it reads.
A read is exterior when (x, y) is outside the square Q = [0, n)^2. B counts the
reads based on faces outside Q that share an edge with Q. The crossing excess
5C - 2I is summed from the RRLLR site balances, as in driven_excess.py.

Usage: uv run experiments/active/2026-12-rrrll-shifts/scripts/driven_layer.py 64
"""
import sys

N, E, S, W = 0, 1, 2, 3
BAL = {0: 0, 1: -2, 2: -4, 3: -1, 4: 2}  # 5c - 2i by final colour, RRLLR
STEP = {N: (0, 1), E: (1, 0), S: (0, -1), W: (-1, 0)}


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


def inside(n, x, y):
    return 0 <= x < n and 0 <= y < n


def adjacent_to_square(n, x, y):
    return any(inside(n, x + a, y + b) for a, b in STEP.values())


def main():
    top = int(sys.argv[1]) if len(sys.argv) > 1 else 64
    print("n,reads,exterior_reads,layer_reads_B,exterior_not_on_layer,excess,"
          "excess_formula,excess_minus_B,difference_formula,excess_over_B")
    failures = 0
    for n in range(1, top + 1):
        reads = schedule(n)
        counts = {}
        for (x, y, p) in reads:
            s = site(x, y, p)
            counts[s] = counts.get(s, 0) + 1
        exterior = [(x, y) for (x, y, p) in reads if not inside(n, x, y)]
        layer = [(x, y) for (x, y) in exterior if adjacent_to_square(n, x, y)]
        excess = sum(BAL[c % 5] for c in counts.values())
        crossings = sum(sum(1 for k in range(c) if k % 5 in (2, 3)) for c in counts.values())
        assert excess == 5 * crossings - 2 * len(reads)
        b = len(layer)
        ef = 4 * n * n - 6 * n - 2
        df = 4 * n * n - 13 * n + 2
        ok = (len(exterior) == 7 * n - 4 and b == len(exterior)
              and excess == ef and excess - b == df)
        failures += not ok
        ratio = f"{excess}/{b}"
        print(",".join(map(str, [n, len(reads), len(exterior), b,
                                 len(exterior) - b, excess, ef, excess - b, df,
                                 ratio])))
    print(f"# failures {failures} of {top}", file=sys.stderr)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
