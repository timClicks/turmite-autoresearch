"""Paired estimates. Each row of the raw file starts at a centre hit."""
import csv
import sys
from collections import defaultdict
from pathlib import Path
from statistics import mean, stdev, median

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
        elif k in y and x[k] and k.endswith(("strip","diamond","rw")):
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


def collect(stage):
    seeds=range(202612244001,202612244003) if stage=="pilot" else range(202612244101,202612244117)
    if stage=="follow":
        seeds=range(202612244201,202612244217)
    if stage=="hold":
        seeds=range(202612244301,202612244317)
    for rule in (P/"rules.txt").read_text().splitlines():
        for seed in seeds:
            f=P/"scratch"/stage/f"{rule}_{seed}"
            r,s,status,t,area,pending=f.with_suffix(".done").read_text().strip().split(",")
            assert (r,int(s))==(rule,seed)
            with f.with_suffix(".csv").open() as file:
                groups=split(({k:int(v) for k,v in row.items()} for row in csv.DictReader(file)),
                             lambda row:(row["m"],row["band"]))
            for m in ([24,72] if stage=="hold" else [72] if stage=="follow" else [24,48,72]):
                a,b=groups[m,0],groups[m,1]
                z=dict(rule=r,seed=seed,m=m,status=status,t=t,area=area,pending=pending,ok=0,
                       n_0=len(a),n_1=len(b),trips_0=sum(x["src"]==0 for x in a),
                       trips_1=sum(x["src"]==0 for x in b))
                if status=="done" and a and b:
                    assert pending=="0"
                    z.update(compare(a,b))
                    if stage=="hold":
                        for i,rows in enumerate((a,b)):
                            z[f"exits{i}"]=sum(r["deep"] for r in rows)
                        z={k:v for k,v in z.items() if "rw" not in k and "rdeep" not in k}
                    if stage=="follow":
                        transfer(z,a,b)
                if stage=="pilot":
                    z={k:v for k,v in z.items() if k in "rule seed m status t area pending ok n_0 n_1 trips_0 trips_1 mass".split()}
                yield z


def summarize(rows):
    for (m,r),allrows in split(rows,lambda z:(z["m"],z["rule"])).items():
        a=[z for z in allrows if z["ok"]]
        b=[z for z in a if min(z["count_0"],z["count_1"])>0]
        q=dict(m=m,rule=r,n=len(a),nd=len(b))
        if a:
            for k in "strip diamond deep rw rdeep tail std_strip std_diamond std_deep std_rw std_tail trip_strip trip_diamond trip_deep mass total_0 total_1 inside_0 inside_1 outside_0 outside_1 crossing_0 crossing_1 count_0 count_1 duration_0 duration_1".split()+[f"s{i}_{j}" for i in range(3) for j in ("strip","diamond","deep")]:
                vals=[z[k] for z in a if k in z]
                if vals:
                    q[k]=mean(vals)
                    q[k+"_sd"]=stdev(vals) if len(vals)>1 else None
                    if k.startswith(("s0","s1","s2")):
                        q[k+"_n"]=len(vals)
            for k in ("strip","diamond"):
                def pool(i):
                    return sum(z[k+i]*z["n"+i] for z in a)/sum(z["n"+i] for z in a)
                q["pool_"+k]=pool("_1")/pool("_0")
            q["ratio"]=q["total_1"]/q["total_0"]
            delta=q["total_1"]-q["total_0"]
            if delta:
                q["share"]=(q["inside_1"]-q["inside_0"])/delta
            if len(a)>=12:
                q["P1"]=all(.8<=q[k]<=1.25 for k in ("strip","diamond","std_strip","std_diamond")) and abs(q["deep"])<=.1
                q["slow"]=min(q["std_strip"],q["std_diamond"])>1.25
                q["P2"]=q["ratio"]>=1.5 and q["share"]>.5
        if len(b)>=12:
            for k in ("count","duration"):
                q[k]=avg(b,k)
                q[k+"_sd"]=stdev(z[k] for z in b)
            q["wait_wins"]=q["duration"]>q["count"]
        yield q


def save(name,rows):
    rows=list(rows)
    with (P/"results"/name).open("w",newline="") as file:
        writer=csv.DictWriter(file,fieldnames=list(dict.fromkeys(k for r in rows for k in r)),lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)



def transfer(z,a,b):
    z["dp"]=z["deep"]-z["rdeep"]
    z["dt"]=z["strip"]-z["rw"]
    z["err"]=abs(z["dp"])
    z["null"]=abs(z["deep"])
    for i,rows in enumerate([a,b]):
        waits=[r["rw_wait"] for r in rows if r["deep"]]
        assert all(w>=16 for w in waits)
        z[f"exits{i}"]=len(waits)
        if waits:
            z[f"back{i}"]=mean(waits)
    if min(z["exits0"],z["exits1"])>=40:
        z["mult"]=z["back1"]/z["back0"]
        z["observed"]=z["duration_1"]/z["duration_0"]
        for k,value in [("scaled",z["mult"]),("double",2),("persist",1)]:
            z[k]=abs(value/z["observed"]-1)


def score(rows):
    for q in summarize(rows):
        a=[r for r in rows if r["rule"]==q["rule"] and r["ok"]]
        b=[r for r in a if "scaled" in r]
        q["ng"]=len(b)
        for subset,keys in [(a,"dp dt err null"),(b,"scaled double persist observed mult")]:
            for k in keys.split():
                vals=[r[k] for r in subset]
                if vals:
                    q[k]=mean(vals)
                    q[k+"_med"]=median(vals)
                    q[k+"_sd"]=stdev(vals) if len(vals)>1 else None
        if len(a)>=12:
            q["G1"]=abs(q["dp"])<=.05 and abs(q["dt"])<=.10 and .9<=q["diamond"]<=1.1
            q["beats"]=q["err"]<q["null"]
        if len(b)>=12:
            q["G2"]=q["scaled_med"]<=.25 and q["scaled_med"]<q["double_med"]
        yield q


if __name__=="__main__" and len(sys.argv)>1:
    stage=sys.argv[1]
    assert stage in ("pilot","confirm","follow")
    rows=list(collect(stage))
    save(stage+".csv",rows)
    if stage=="confirm":
        save("rules.csv",summarize(rows))

    if stage=="follow":
        save("geometry.csv",score(rows))

