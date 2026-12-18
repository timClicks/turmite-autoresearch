# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Verify two exact forward-only LLRLRL ports on a shared prefix."""
from pathlib import Path

if not __debug__:
    raise SystemExit("Run this verifier with Python assertions enabled.")

RULE = "LLRLRL"
P = 220
RESULTS = Path(__file__).resolve().parent.parent / "results"
BLANK_WORD = (RESULTS / "blank-start.txt").read_text().splitlines()[-1]
PREPARED_WORD = (RESULTS / "compare.txt").read_text().splitlines()[0].split("word=")[1]

BLANK_PORT = """3222....
5452....
.54332..
..5..3..
..533232
..133513
....21.."""
PREPARED_PORT = """.1122....
43352....
..54332..
...5..3..
...533232
...133513
.....21.."""
DIR = ((0,-1),(1,0),(0,1),(-1,0))


def make_port(diagram, left):
    return {(i+left,j-6):int(c) for j,row in enumerate(diagram.splitlines())
            for i,c in enumerate(row) if c!="."}


def observe(g,state):
    x,y,h = state
    return x,y,h,g.get((x,y),0)


def step(g,state):
    x,y,h,c = observe(g,state)
    g[x,y] = (c+1)%6
    h = (h + (1 if RULE[c]=="R" else -1))%4
    a,b = DIR[h]
    return x+a,y+b,h


def verify_port(label, port, expected_size, word, phase):
    assert len(port)==expected_size and all(y<=0 for x,y in port)
    g = port.copy()
    state = 0,0,0
    footprint = set()
    read = []
    for _ in range(P):
        x,y,h,c = observe(g,state)
        footprint.add((x,y))
        read.append(str(c))
        state = step(g,state)
    d = 2,-2
    assert state == (*d,0) and all(y<=0 for x,y in footprint)
    assert len(word)==P
    period = word[phase:]+word[:phase]
    assert "".join(read)==period
    # Only the nonzero support of either aligned state can disagree on U.
    shifted = {(a-d[0],b-d[1]):c for (a,b),c in g.items() if c}
    checked = 0
    for x,y in set(port)|set(shifted):
        if any(x>=a and (x-a)%2==0 and x-a==b-y for a,b in footprint):
            checked += 1
            assert port.get((x,y),0)==shifted.get((x,y),0)
    print(f"{label} port: {len(port)} coloured cells, {len(footprint)} footprint cells, "
          f"{checked} nonzero comparisons, phase {phase}, drift {d}.")
    return period


def rotate(x,y,turns):
    for _ in range(turns):
        x,y = -y,x
    return x,y


def verify_example(ports):
    initial = {(-2,0):3,(1,0):5,(0,2):1}
    g = initial.copy()
    arrival = 0,0,0
    prefix = []
    while max(abs(arrival[0]),abs(arrival[1]))<=16:
        prefix.append(observe(g,arrival))
        arrival = step(g,arrival)
    ex,ey,h = arrival
    assert len(prefix)==11561 and arrival==(17,-2,1)
    periods = []
    for port,period in ports:
        patched = initial.copy()
        for (x,y),c in port.items():
            a,b = rotate(x,y,h)
            point = ex+a,ey+b
            assert point[0]>=17 and point not in patched
            patched[point]=c
        s = 0,0,0
        for expected in prefix:
            assert observe(patched,s)==expected
            s=step(patched,s)
        assert s==arrival
        for i in range(100*P):
            assert observe(patched,s)[3]==int(period[i%P])
            s=step(patched,s)
        assert s==(217,198,1)
        periods.append(period)

    a,b = periods
    turns = lambda word: "".join(RULE[int(c)] for c in word)
    first_colour = next(i for i in range(P) if a[i]!=b[i])
    first_turn = next(i for i in range(P) if turns(a)[i]!=turns(b)[i])
    assert first_colour==first_turn==76

    def cyclic_distance(left,right):
        return min(sum(a!=b for a,b in zip(left,right[k:]+right[:k])) for k in range(P))

    distances = cyclic_distance(a,b),cyclic_distance(turns(a),turns(b))
    assert distances==(95,46)
    print(f"Both preserve {len(prefix)} reads and arrival {arrival}; next 100 periods match their respective words.")
    print(f"First differing read and turn: offset {first_colour} from arrival.")
    print(f"Minimum mismatches over cyclic phase: {distances[0]} colours, {distances[1]} turns.")


if __name__ == "__main__":
    ports = (make_port(BLANK_PORT,-5), make_port(PREPARED_PORT,-6))
    periods = (verify_port("Blank-derived",ports[0],29,BLANK_WORD,133),
               verify_port("Prepared n=0",ports[1],30,PREPARED_WORD,115))
    verify_example(zip(ports,periods))
