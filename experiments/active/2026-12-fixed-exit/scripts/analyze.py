"""Paired estimates. Each row of the raw file starts at a centre hit."""
import csv
import sys
from collections import defaultdict
from pathlib import Path
from statistics import mean, stdev

ROOT = Path(__file__).resolve().parents[4]
P = Path(__file__).resolve().parents[1]


def split(rows, key):
    groups = defaultdict(list)
    for row in rows:
        groups[key(row)].append(row)
    return groups


def avg(rows, k):
    return mean(r[k] for r in rows)


def estimate(rows):
    trips = []
    for r in rows:
        if not r["src"]:
            trips.append([])
        trips[-1].append(r)
        r["tail"] = int(r["strip"] > 2048)
    n = len(trips)
    deep = [r for r in rows if r["deep"]]
    out = dict(n=len(rows), trips=n, count=len(deep)/n,
               duration=avg(deep,"wait") if deep else 0,
               inside=sum(r["wait"] for r in deep)/n,
               outside=sum(r["wait"] for r in rows if not r["deep"])/n,
               crossing=sum(r["strip"] for r in rows)/n,
               total=sum(r["strip"]+r["wait"] for r in rows)/n)
    assert abs(out["total"]-out["inside"]-out["outside"]-out["crossing"]) < 1e-6
    for k in ("strip","diamond","deep","tail","rw","rdeep"):
        out[k] = avg(rows,k)
        out["trip_"+k] = mean(avg(t,k) for t in trips)
    for src, subset in split(rows,lambda r:r["src"]).items():
        out[f"n{src}_src"]=len(subset)
        for k in ("strip","diamond","deep"):
            out[f"s{src}_"+k]=avg(subset,k)
    return out


def compare(a,b):
    x,y = map(estimate,(a,b))
    def cells(rows):
        return split(rows, lambda r:(r["src"],r["right"],r["up"]))
    u,v = cells(a),cells(b)
    weights={k:min(len(u[k])/len(a),len(v[k])/len(b)) for k in u if k in v}
    mass=sum(weights.values())
    if mass:
        for k in ("strip","diamond","deep","rw","tail","rdeep"):
            for out,g in [(x,u),(y,v)]:
                out["std_"+k]=sum(w*avg(g[i],k) for i,w in weights.items())/mass
    z=dict(mass=mass,ok=int(min(x["n"],y["n"])>=40 and min(x["trips"],y["trips"])>=10 and mass>=.6))
    for k in x:
        if k in y and k.endswith(("deep","tail")):
            z[k]=y[k]-x[k]
        elif k in y and k.endswith(("strip","diamond","rw")):
            z[k]=y[k]/x[k]
    for k in ("count","duration"):
        other="count" if k=="duration" else "duration"
        z[k]=(y[k]-x[k])*(x[other]+y[other])/2
    assert abs(z["count"]+z["duration"]-y["inside"]+x["inside"])<1e-6
    for i,out in enumerate((x,y)):
        z.update({f"{k}_{i}":value for k,value in out.items()})
    return z


def check():
    def fixture(n,scale):
        return [dict(src=0,right=int(i<n),up=1,strip=scale*(32 if i<n else 64),
                     diamond=16*scale,deep=i%2,wait=100*scale,rw=512,rdeep=0) for i in range(100)]
    a=fixture(30,1)
    mix=compare(a,fixture(70,1))
    slow=compare(a,fixture(30,2))
    assert mix["ok"] and mix["strip"]<.8 and mix["std_strip"]==1
    assert slow["std_strip"]==slow["std_diamond"]==2 and slow["duration"]==50
    assert not compare(a[:9],a)["ok"]


if __name__=="__main__":
    check()
