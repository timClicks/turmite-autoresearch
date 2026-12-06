# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Get the 220-step witness without running the billion-step prefix."""
from pathlib import Path

if not __debug__:
    raise SystemExit("Run this verifier with Python assertions enabled.")

RULE = "LLRLRL"
P = 220
STEP = ((0,-1),(1,0),(0,1),(-1,0))
WORD = (Path(__file__).resolve().parent.parent / "results" / "blank-start.txt").read_text().splitlines()[-1]
DISPLAY = """....22.
....3.4
..2232.
..223..
22231..
254....
135....
13.....
.4....."""

def turn(heading, c):
    return (heading + (1 if RULE[c] == "R" else -1)) % 4

def advance(x, y, h):
    a,b = STEP[h]
    return x+a, y+b

def headings(word):
    h = [0]
    for c in word:
        h.append(turn(h[-1],int(c)))
    assert h[-1] == 0
    return h

def first_reads(word, initial_heading):
    # At target x=z the first read is the minimum i+k*P over
    # footprint occurrences x_i=z+2k on this ray, k>=0.
    rays = {}
    x = y = 0
    h = initial_heading
    for i,c in enumerate(word):
        rays.setdefault((y-x,x%2),[]).append((x,i,int(c)))
        h = turn(h,int(c))
        x,y = advance(x,y,h)
    assert (x,y,h) == (-2,-2,initial_heading)
    forced = {}
    for (diff,_),points in rays.items():
        lo,hi = min(t[0] for t in points),max(t[0] for t in points)
        for z in range(hi,lo-1,-2):
            _,c = min((P*((x-z)//2)+i,c) for x,i,c in points if x>=z)
            if z==lo:
                assert c==0  # All later cells on this ray have the same winner.
            if c:
                forced[z,z+diff] = c
    return forced

def replay(initial, initial_heading, word, periods):
    grid = initial.copy()
    x = y = 0
    h = initial_heading
    footprint = set()
    for t in range(periods*P):
        p = x,y
        if t<P:
            footprint.add(p)
        c = grid.get(p,0)
        assert c == int(word[t%P])
        grid[p] = (c+1)%6
        h = turn(h,c)
        x,y = advance(x,y,h)
        if t==P-1:
            # Compare colours on the entire forward sweep. Only a
            # nonzero value in either map can produce a mismatch.
            shifted = {(a+2,b+2):v for (a,b),v in grid.items() if v}
            for a,b in set(shifted)|set(initial):
                if any(a<=u and (u-a)%2==0 and u-a==v-b for u,v in footprint):
                    assert initial.get((a,b),0) == shifted.get((a,b),0)
    assert (x,y,h) == (-2*periods,-2*periods,initial_heading)
    return len(footprint)

assert len(WORD)==P
h = headings(WORD)
words = [WORD[i:]+WORD[:i] for i in range(P)]
seeds = [first_reads(w,h[i]) for i,w in enumerate(words)]
minimum = min(map(len,seeds))
phases = [i for i,s in enumerate(seeds) if len(s)==minimum]
fixture = {(i-5,j):int(c) for j,row in enumerate(DISPLAY.splitlines())
           for i,c in enumerate(row) if c!="."}
assert seeds[30]==fixture and h[30]==0
assert len(seeds[0])==28 and minimum==25
assert phases==[30,31,169,170,171,177,178]
print("25 coloured cells, phase 30, starts north; footprint:",
      replay(fixture,0,words[30],100))
print("28 coloured cells, phase 0, starts north; footprint:",
      replay(seeds[0],0,WORD,100))
print("Minimum among all exact, zero-transient phases:", minimum, phases)
print("Both seeds: 100 periods checked and persistence certified.")
