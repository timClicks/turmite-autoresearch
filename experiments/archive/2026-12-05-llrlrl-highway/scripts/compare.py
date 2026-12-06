# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Compare the blank-start word with the authors' published n=0 demo seed."""
from collections import Counter
from pathlib import Path

# Numeric fixture transcribed from llrlrl_widget_n0 and
# llrlrl_highway_configuration(0), https://lutfalla.fr/ant/js/highway.js
# The outer subscript is x, the inner y. The ant starts at (3,6), north.
SEED = (
    "00002223", "00002545", "00221350", "00205340",
    "22202150", "25155000", "04000000",
)
P = 220
RULE = "LLRLRL"
DIRECTIONS = ((0,-1), (1,0), (0,1), (-1,0))

def requires(condition, message):
    if not condition:
        raise SystemExit(message)

def step_block(seed, start, heading):
    grid = dict(seed)
    x, y = start
    word = []
    footprint = set()
    for _ in range(P):
        p = x, y
        footprint.add(p)
        c = grid.get(p, 0)
        word.append(str(c))
        heading = (heading + (1 if RULE[c] == "R" else -1)) % 4
        grid[p] = (c + 1) % 6
        dx, dy = DIRECTIONS[heading]
        x, y = x + dx, y + dy
    return "".join(word), (x, y), heading, grid, footprint

def certify(seed, d, post, footprint):
    # Only nonzero values in S(p) or S'(p+d) can violate equality. This
    # is independent of the board-scan logic in the C verifier.
    shifted = {(x-d[0],y-d[1]): c for (x,y),c in post.items() if c}
    for p in set(seed) | set(shifted):
        if seed.get(p,0) == shifted.get(p,0):
            continue
        for f in footprint:
            ax, ay = p[0]-f[0], p[1]-f[1]
            if ax % d[0] == 0 and ay == ax//d[0]*d[1] and ax//d[0] >= 0:
                raise SystemExit(f"Prepared seed does not repeat: {p}")

seed = {(x,y):int(c) for x, column in enumerate(SEED)
        for y,c in enumerate(column) if c != "0"}
start = 3, 6
prepared, end, head, post, footprint = step_block(seed,start,0)
drift = tuple(b-a for a,b in zip(start,end))
requires(drift == (-2,-2) and head == 0, "Unexpected prepared drift/heading")
certify(seed,drift,post,footprint)
blank = (Path(__file__).resolve().parent.parent / "results" / "blank-start.txt").read_text().splitlines()[-1]
requires(len(blank) == P and set(blank) <= set("012345"), "Invalid blank word")
matches = [i for i in range(P) if blank[i:]+blank[:i] == prepared]
print(f"Prepared seed: {len(seed)} coloured cells, drift {drift}, word={prepared}")
print(f"Matching rotations of blank word: {matches}")
def min_mismatches(first, second):
    return min(sum(a != b for a,b in zip(first,second[k:]+second[:k]))
               for k in range(P))
def turns(word):
    return "".join(RULE[int(c)] for c in word)
print(f"Fewest colour mismatches: {min_mismatches(prepared, blank)}/{P}")
print(f"Fewest turn mismatches: {min_mismatches(turns(prepared), turns(blank))}/{P}")
print(f"Colour counts: prepared={sorted(Counter(prepared).items())}; blank={sorted(Counter(blank).items())}")
if matches:
    print("The prepared and blank starts reach the same cyclic read word.")
else:
    print("The prepared and blank starts reach distinct cyclic read words.")
