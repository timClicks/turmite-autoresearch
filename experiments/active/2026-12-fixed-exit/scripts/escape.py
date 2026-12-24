"""Each attempt starts at 72 on the way back from an observed 88."""
from math import log, isclose
from statistics import mean, stdev
import sys
import csv
from analyze import P, save, split

RULES = ("RLLLRRLRRRLR", "RLRLLLLLLRLR")


def load(stage):
    seeds = range(411,413) if stage=="verify" else range(501,517)
    for rule in RULES:
        for suffix in seeds:
            seed = 202612244000+suffix
            f = P/"scratch"/stage/f"{rule}_{seed}"
            if stage=="verify":
                for ext in (".csv",".done"):
                    assert f.with_suffix(ext).read_bytes()==(P/"scratch/core"/(f.name+ext)).read_bytes()
            meta=f.with_suffix(".done").read_text().split(",")
            with f.with_suffix(".csv").open() as src:
                passages=list(csv.DictReader(src))
            with f.with_suffix(".attempts").open() as src:
                attempts=split([list(map(int,r)) for r in csv.reader(src)],lambda r:r[0])
            bands=[[],[]]
            trip=0
            for i,row in enumerate(passages):
                if int(row["first"]):
                    trip+=1
                group=attempts.pop(i,[])
                if meta[2]=="done":
                    assert len(group)==int(row["n"])
                    assert all((a[1]==3)==(j==len(group)-1) for j,a in enumerate(group))
                for j,(_,s,a,b,c,d) in enumerate(group):
                    bands[int(row["band"])].append((s,a,b,c,d,trip,j==0,int(row["first"])))
            assert not attempts or meta[2]!="done"
            yield dict(rule=rule,seed=seed,status=meta[2],pending=int(meta[5])),bands


def estimate(z,bands):
    z["ok"]=0
    if z["status"]!="done" or z["pending"]:
        return z
    for i,rows in enumerate(bands):
        z[f"trips{i}"]=len({r[5] for r in rows if r[0]==3})
        z[f"hits{i}"]=sum(r[0]==3 for r in rows)
        if not rows:
            return z
        for j in range(3):
            sample=[r for r in rows if r[0]>=j]
            z[f"n{j}_{i}"]=len(sample)
            if not sample:
                return z
            z[f"p{j}_{i}"]=mean(r[0]>j for r in sample)
            z[f"rw{j}_{i}"]=mean(r[1+j]/2 for r in sample)
        z[f"escape{i}"]=mean(r[0]==3 for r in rows)
        z[f"control{i}"]=mean(r[4] for r in rows)
        for label,k in [("one",6),("first",7)]:
            subset=[r for r in rows if r[k]]
            if subset:
                z[label+str(i)]=mean(r[0]==3 for r in subset)
    if any(z[f"trips{i}"]<10 or z[f"hits{i}"]<20 or z[f"n2_{i}"]<100
           or not z[f"control{i}"] or any(not z[f"rw{j}_{i}"] for j in range(3)) for i in range(2)):
        return z
    z["ok"]=1
    for j in range(3):
        for prefix in ("p","rw"):
            k=prefix+str(j)
            z[k]=log(z[k+"_0"]/z[k+"_1"])
    for k in ("escape","control","one","first"):
        if k+"0" in z and k+"1" in z:
            z[k]=z[k+"0"]-z[k+"1"]
    z["excess"]=z["escape"]-z["control"]
    z["change"]=log(z["escape0"]/z["escape1"])
    assert isclose(z["change"],z["p0"]+z["p1"]+z["p2"],abs_tol=1e-10)
    return z


def score(rows):
    for rule in RULES:
        use=[r for r in rows if r["rule"]==rule and r["ok"]]
        out=dict(rule=rule,n=len(use))
        if len(use)>1:
            for k in sorted(set().union(*(r.keys() for r in use))-{"rule","seed","ok","pending","status"}):
                vals=[r[k] for r in use if k in r]
                out[k]=mean(vals)
                out[k+"_sd"]=stdev(vals) if len(vals)>1 else None
                out[k+"_positive"]=sum(v>0 for v in vals)
                out[k+"_n"]=len(vals)
            if len(use)>=12:
                out["last"]=out["change"]>0 and out["p2"]>out["change"]/2
                out["gap"]=out["excess"]>=.04 if rule==RULES[0] else abs(out["excess"])<=.03
        yield out


stage=sys.argv[1]
rows=[estimate(*x) for x in load(stage)]
if stage=="escape":
    save("escape.csv",rows)
    save("stages.csv",score(rows))
else:
    assert len(rows)==4
    print("Four earlier traces matched")
