"""Compare paired replays, checking all natural exit outcomes."""
from analyze import save,split,P
from statistics import mean,stdev
import csv
import sys

ARMS=("original","reverse","shuffle","turn")
RULES=("RLLLRRLRRRLR","RLRLLLLLLRLR")


def read(stage):
    seeds={"sham":range(501,503),"tape":range(601,617),"extend":range(601,603),"pool":range(701,717)}
    extended=stage in ("extend","pool")
    arms=ARMS+("pooled","uniform") if extended else ARMS
    for rule in RULES:
        for j in seeds[stage]:
            seed=202612244000+j
            f=P/"scratch"/stage/f"{rule}_{seed}"
            if stage in ("sham","extend"):
                for ext in (".attempts",".csv",".done"):
                    assert f.with_suffix(ext).read_bytes()==(P/"scratch"/("escape" if stage=="sham" else "tape")/(f.name+ext)).read_bytes()
            status=f.with_suffix(".done").read_text().split(",")[2]
            with f.with_suffix(".csv").open() as file:
                rows=list(csv.DictReader(file))
            trips=[]
            t=0
            for row in rows:
                t+=int(row["first"])
                trips.append(t)
            with f.with_suffix(".attempts").open() as file:
                events=[r for r in csv.reader(file) if int(r[1])>=2]
                actual=[(int(r[0]),24 if int(r[1])==3 else 88) for r in events]
            with f.with_suffix(".forks").open() as file:
                forks=[list(map(int,r)) for r in csv.reader(file)]
            if stage=="extend":
                with (P/"scratch/tape"/(f.name+".forks")).open() as src:
                    assert [r[:11] for r in forks]==[list(map(int,r)) for r in csv.reader(src)]
            assert [(r[0],r[1]) for r in forks]==actual
            assert all(not r[3] or r[1:3]==r[3:5] for r in forks)
            z=dict(rule=rule,seed=seed,status=status,ok=0)
            if extended:
                for fork,event in zip(forks,events,strict=True):
                    assert len(fork)==15
                    fork.append(int(event[4])/2)
            groups=split(forks,lambda r:rows[r[0]]["band"])
            eligible=status=="done"
            for b in "01":
                a=groups[b]
                z["n"+b]=len(a)
                z["trips"+b]=len({trips[r[0]] for r in a})
                eligible &= len(a)>=100 and z["trips"+b]>=10
                if extended and a:
                    z["walk"+b]=mean(r[-1] for r in a)
                for col,k in enumerate(arms):
                    outcomes=[r[3+2*col] for r in a]
                    z[k+"_cap"+b]=outcomes.count(0)
                    eligible &= 0 not in outcomes
                    if a:
                        z[k+b]=outcomes.count(24)/len(a)
                        z[k+"_hi"+b]=1-outcomes.count(88)/len(a)
                        z[k+"_flip"+b]=mean(x!=r[1] for x,r in zip(outcomes,a) if x) if any(outcomes) else None
            if eligible:
                z["ok"]=1
                for k in arms:
                    z[k]=z[k+"0"]-z[k+"1"]
                    z[k+"_reduction"]=z["original"]-z[k]
                if extended:
                    z["walk"]=z["walk0"]-z["walk1"]
                    z["contrast"]=z["shuffle"]-z["pooled"]
                    for k in ("pooled","uniform"):
                        z[k+"_gap"]=z[k]-z["walk"]
            yield z


def score(rows):
    for rule in RULES:
        use=[r for r in rows if r["ok"] and r["rule"]==rule]
        q=dict(rule=rule,n=len(use))
        if len(use)>1:
            for k in use[0]:
                if k in ("rule","seed","status","ok") or "_hi" in k or "_cap" in k:
                    continue
                vals=[r[k] for r in use]
                q[k]=mean(vals)
                q[k+"_sd"]=stdev(vals)
                q[k+"_positive"]=sum(v>0 for v in vals)
        if len(use)>=12:
            if "contrast" in q:
                if rule==RULES[0]:
                    q["profile"]=q["shuffle"]>=.08 and q["contrast"]>=.05
                    q["matches"]=max(abs(q["pooled_gap"]),abs(q["uniform_gap"]))<=.03
                else:
                    q["comparison"]=abs(q["contrast"])<=.03
            elif rule==RULES[0]:
                q["natural"]=q["original"]>=.08
                q["full"]=q["shuffle_reduction"]>=.05
                q["heading"]=abs(q["reverse_reduction"])<.03
                q["retained"]=q["turn"]>=.75*q["original"]
            else:
                q["comparison"]=max(abs(q["original"]),abs(q["shuffle_reduction"]))<=.04
        yield q


stage=sys.argv[1]
rows=list(read(stage))
if stage in ("sham","extend"):
    print(sum(r["n0"]+r["n1"] for r in rows),"original paths checked")
elif stage=="pool":
    save("pool.csv",rows)
    save("profile.csv",score(rows))
else:
    save("tape.csv",rows)
    save("interventions.csv",score(rows))
