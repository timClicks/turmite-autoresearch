"""Verify complete accounting, then recompute the nested split on H support."""
import csv
from statistics import mean,stdev
from analyze import save,split,P
from core import load


def check_holes():
    with (P/"results/core_audit.csv").open() as f:
        reference={(r["rule"],int(r["seed"]),int(r["band"])):r for r in csv.DictReader(f)}
    with (P/"results/hold.csv").open() as f:
        support=split(csv.DictReader(f),lambda r:(r["rule"],int(r["seed"])))
    for meta,bands in load("holes"):
        rule,seed=meta["rule"],meta["seed"]
        old=support[rule,seed]
        ok=all(r["ok"]=="1" and min(int(r["exits0"]),int(r["exits1"]))>=40 for r in old)
        z=dict(rule=rule,seed=seed,ok=int(ok))
        file=P/"scratch/holes"/f"{rule}_{seed}.holes"
        for i,(rows,steps) in enumerate(bands):
            r=reference[rule,seed,i]
            b,n,t=map(int,file.read_text().splitlines()[i].split(","))
            assert b==i and int(r["dn24"])==int(r["dt24"])==0
            assert n==-int(r["dn72"]) and t==-int(r["dt72"])
            z[f"unmatched{i}"]=n
            z[f"elapsed{i}"]=t
            count=sum(a["n"] for a in rows)
            assert len(rows)==int(r["n24"]) and count==int(r["n72"])
            if ok:
                z[f"k{i}"]=count/len(rows)
                z[f"w{i}"]=sum(a["inside"] for a in rows)/count
                z[f"time{i}"]=sum(a["t"] for a in rows)/len(rows)
        if ok:
            z["count"]=(z["k1"]-z["k0"])*(z["w1"]+z["w0"])/2
            z["clock"]=(z["w1"]-z["w0"])*(z["k1"]+z["k0"])/2
            z["change"]=z["time1"]-z["time0"]
            z["rest"]=z["change"]-z["count"]-z["clock"]
        yield z


def summarize(rows):
    for rule,group in split(rows,lambda z:z["rule"]).items():
        sample=[z for z in group if z["ok"]]
        out=dict(rule=rule,n=len(sample))
        for name in ("unmatched","elapsed"):
            out[name]=sum(z[name+str(i)] for z in group for i in range(2))
        for key in ("k0","k1","count","clock","change","rest"):
            vals=[z[key] for z in sample]
            out[key]=mean(vals)
            out[key+"_sd"]=stdev(vals)
        out["share"]=out["count"]/out["change"]
        yield out


rows=list(check_holes())
save("holes.csv",rows)
save("nested_corrected.csv",summarize(rows))
