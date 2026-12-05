# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Verify a finite half-plane port for the blank-start LLRLRL highway."""
RULE = "LLRLRL"
P = 220
WORD = "2052005311043105441135202512252000311142000311143055402200031114202200031114200131121333200031114442522405454032313342445225212022024123303452303341320003111452024543515430054014014200031114315540220003111420023545451350"
SEED = """3222....
5452....
.54332..
..5..3..
..533232
..133513
....21.."""
PORT = {(i-5,j-6):int(c) for j,row in enumerate(SEED.splitlines())
        for i,c in enumerate(row) if c!="."}
DIR = ((0,-1),(1,0),(0,1),(-1,0))

def observe(g, state):
    x,y,h = state
    return x,y,h,g.get((x,y),0)

def step(g,state):
    x,y,h,c = observe(g,state)
    g[x,y] = (c+1)%6
    h = (h + (1 if RULE[c]=="R" else -1))%4
    a,b = DIR[h]
    return x+a,y+b,h

def verify_port():
    assert len(PORT)==29 and all(y<=0 for x,y in PORT)
    g = PORT.copy()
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
    period = WORD[133:]+WORD[:133]
    assert "".join(read)==period
    # U consists of the footprint plus all its forward translates.
    # Only points with a nonzero value in either aligned state need checking.
    shifted = {(a-d[0],b-d[1]):c for (a,b),c in g.items() if c}
    checked = 0
    for x,y in set(PORT)|set(shifted):
        if any(x>=a and (x-a)%2==0 and x-a==b-y for a,b in footprint):
            checked += 1
            assert PORT.get((x,y),0)==shifted.get((x,y),0)
    print(f"Port: {len(PORT)} coloured cells; {len(footprint)} footprint cells; "
          f"{checked} relevant nonzero comparisons; drift {d}.")
    return period

def rotate(x,y,turns):
    for _ in range(turns):
        x,y = -y,x
    return x,y

def verify_example(period):
    initial = {(-2,0):3,(1,0):5,(0,2):1}
    g = initial.copy()
    state = 0,0,0
    prefix = []
    while max(abs(state[0]),abs(state[1]))<=16:
        prefix.append(observe(g,state))
        state = step(g,state)
    ex,ey,h = state
    assert len(prefix)==11561 and state==(17,-2,1)
    patched = initial.copy()
    for (x,y),c in PORT.items():
        a,b = rotate(x,y,h)
        point = ex+a,ey+b
        assert point[0]>=17 and point not in patched
        patched[point]=c
    s = 0,0,0
    for expected in prefix:
        assert observe(patched,s)==expected
        s=step(patched,s)
    assert s==state  # Same arrival pose. Reads at arrival can now differ.
    for i in range(100*P):
        assert observe(patched,s)[3]==int(period[i%P])
        s=step(patched,s)
    assert s==(217,198,1)
    print(f"Example: {len(prefix)} unchanged reads and updates; "
          f"same arrival pose {state}; next 100 periods match.")

if __name__ == "__main__":
    verify_example(verify_port())
