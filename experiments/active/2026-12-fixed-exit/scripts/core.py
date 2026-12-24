"""Audit nested counts and test the registered access and growth predictions."""
import csv
import sys
from math import sqrt, pi, log, isclose
from statistics import mean, median, stdev
from analyze import P, save, split

BANDS = (49152, 110592)
SEEDS = {"holes": (301,316), "dev": (401,402), "audit": (301,316), "core": (411,426)}


def load(stage):
    lo,hi = SEEDS[stage]
    for rule in (P/"rules.txt").read_text().splitlines():
        for suffix in range(lo,hi+1):
            seed = 202612244000 + suffix
            path = P/"scratch"/stage/f"{rule}_{seed}"
            r,s,status,t,area,pending,a,b,jumps = path.with_suffix(".done").read_text().split(",")
            assert r==rule and int(s)==seed
            meta = dict(rule=r,seed=seed,status=status,t=int(t),area=int(area),
                        pending=int(pending),jumps=int(jumps))
            with path.with_suffix(".csv").open() as f:
                groups = split([{k:int(v) for k,v in row.items()} for row in csv.DictReader(f)],
                               lambda row:row["band"])
            yield meta, [(groups[i],int(steps)) for i,steps in enumerate([a,b])]


def audit(stage):
    with (P/"results/hold.csv").open() as f:
        ref = {(r["rule"],int(r["seed"]),int(r["m"])):r for r in csv.DictReader(f)}
    for z,bands in load(stage):
        for i,(rows,steps) in enumerate(bands):
            out = dict(**z,band=i,steps=steps,n24=len(rows),n72=sum(r["n"] for r in rows),
                       trips=sum(r["first"] for r in rows))
            if stage=="audit":
                for m,field in [(24,"t"),(72,"inside")]:
                    old = ref[z["rule"],z["seed"],m]
                    n = int(old[f"exits{i}"]) if old[f"exits{i}"] else 0
                    out[f"dn{m}"]=out[f"n{m}"]-n
                    out[f"dt{m}"]=sum(r[field] for r in rows)-round(n*float(old[f"duration_{i}"] or 0))
            yield out


def components(rows,key):
    hits=sum(r[key]>0 for r in rows)
    count=sum(r[key] for r in rows)
    return hits/len(rows),count/hits if hits else 0,count/len(rows)


def decompose(a,b):
    p,m,k=a
    q,n,l=b
    access=(q-p)*(m+n)/2
    repeat=(n-m)*(p+q)/2
    assert isclose(access+repeat,l-k,abs_tol=1e-9)
    return access,repeat


def disk(i):
    r=sqrt(BANDS[i]*sqrt(2)/pi)
    def probability(x):
        return log((r-24)/(r-x))/log((r-24)/(r-88))
    return r,probability(40),1/(1-probability(72))


def estimate(meta,bands):
    z=dict(**meta,ok=0)
    for i,(rows,steps) in enumerate(bands):
        z[f"n{i}"]=len(rows)
        z[f"trips{i}"]=sum(r["first"] for r in rows)
        z[f"hits{i}"]=sum(r["n"]>0 for r in rows)
        z[f"rhits{i}"]=sum(r["rn"]>0 for r in rows)
        z[f"total{i}"]=steps/BANDS[i]
    if meta["status"]!="done" or meta["pending"] or any(
        z[f"{key}{i}"]<limit for key,limit in [("n",100),("trips",10),("hits",20),("rhits",20)]
        for i in range(2)):
        return z
    z["ok"]=1
    for prefix,key in [("","n"),("rw","rn"),("first","n")]:
        values=[]
        for i,(rows,_) in enumerate(bands):
            sample=[r for r in rows if r["first"]] if prefix=="first" else rows
            values.append(components(sample,key))
            for name,value in zip(("p","M","K"),values[-1]):
                z[f"{prefix}{name}{i}"]=value
        if all(k for _,_,k in values):
            z[prefix+"access"],z[prefix+"repeat"]=decompose(*values)
            for j,name in enumerate(("p","M","K")):
                z[prefix+name]=values[1][j]/values[0][j]
    for m,key in [(24,"t"),(72,"inside")]:
        for i,(rows,_) in enumerate(bands):
            count=len(rows) if m==24 else sum(r["n"] for r in rows)
            z[f"rate{m}_{i}"]=count/BANDS[i]
            z[f"time{m}_{i}"]=sum(r[key] for r in rows)/BANDS[i]
        b=[disk(i)[0]-m-8 for i in range(2)]
        mult=b[1]/b[0]
        for kind,forecast in [("rate",mult/1.5),("time",mult**2/1.5)]:
            k=f"{kind}{m}"
            z[k]=z[k+"_1"]/z[k+"_0"]
            z["err"+k]=abs(forecast/z[k]-1)
            z["baseline"+k]=abs((1 if kind=="rate" else 1.5)/z[k]-1)
        z[f"fixed{m}"]=abs(mult/z[f"time{m}"]-1)
        if m==24:
            z["forecast"]=z["total0"]+(mult**2/1.5-1)*z["time24_0"]
    z["growth"]=z["total1"]/z["total0"]
    z["errgrowth"]=abs(z["forecast"]/z["total1"]-1)
    z["plain"]=abs(1.5/z["growth"]-1)
    z["unchanged"]=abs(1/z["growth"]-1)
    z["residual"]=(z["total1"]-z["time24_1"])/(z["total0"]-z["time24_0"])
    return z


def score(rows):
    for rule,group in split(rows,lambda z:z["rule"]).items():
        use=[z for z in group if z["ok"]]
        out=dict(rule=rule,n=len(use))
        if len(use)>=2:
            for k in use[0]:
                if k in ("rule","status","seed","ok","pending","area","t","jumps"):
                    continue
                vals=[z[k] for z in use if k in z]
                out[k]=mean(vals)
                out[k+"_sd"]=stdev(vals) if len(vals)>1 else None
                out[k+"_med"]=median(vals)
            out["Mup"]=sum(z["M"]>1 for z in use)
            out["first_n"]=sum("firstM" in z for z in use)
        if len(use)>=12:
            out["A"]=out["repeat"]>out["access"] and out["K1"]>out["K0"] and out["Mup"]>=12
            out["excess"]=out["K"]>1.6 and out["K"]-out["rwK"]>=.25
            out["B"]=all(out[f"errrate{m}_med"]<=.15 and out[f"errtime{m}_med"]<=.20
                         for m in (24,72)) and out["errtime72_med"]<out["baselinetime72_med"]
            out["G"]=out["errgrowth_med"]<=.10
        yield out


assert decompose((.25,4,1),(.5,4,2))==(1,0)
assert decompose((.25,4,1),(.25,8,2))==(0,1)
assert components([{"n":i} for i in (0,0,1,3)],"n")==(.5,2,1)
if __name__=="__main__":
    stage=sys.argv[1]
    if stage=="core":
        rows=[estimate(*pair) for pair in load(stage)]
        save("core.csv",rows)
        save("traffic.csv",score(rows))
    else:
        save("core_"+stage+".csv",audit(stage))
