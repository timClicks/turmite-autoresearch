"""Forecast natural late escape, with paired independent simulations at each site."""
import csv
import sys
from itertools import product
from statistics import mean, stdev, median
from analyze import P, save, split

RULES = ("RLLLRRLRRRLR", "RLRLLLLLLRLR")
MODELS = ("D", "P", "C", "prior")


def losses(errors):
    # Independent halves remove finite-simulation variance even in centred scores.
    x, y = zip(*errors)
    risk = mean(a*b for a,b in errors)
    return dict(loss=risk, within=risk-mean(x)*mean(y),
                raw=mean(((a+b)/2)**2 for a,b in errors),
                half1=mean(x), half2=mean(y))


def summarize_window(rows, baseline):
    z = {"natural":mean(y for y,_,_ in rows),
         "shuffle":mean(draws[2] for _,draws,_ in rows)}
    for j,k in enumerate(MODELS):
        pairs = []
        for y,draws,_ in rows:
            a,b,c,d = draws[6+4*j:10+4*j] if j<3 else [baseline]*4
            pairs.append(((a+b)/2-y,(c+d)/2-y))
        stats=losses(pairs)
        z.update({k+"_"+name:value for name,value in stats.items()})
        z[k]=z["natural"]+(stats["half1"]+stats["half2"])/2
    return z


def paired(bands, prior):
    x,y=[summarize_window(a,p) for a,p in zip(bands,prior,strict=True)]
    out={}
    for k in (*MODELS,"natural","shuffle"):
        out[k+"0"],out[k+"1"]=x[k],y[k]
        out[k]=x[k]-y[k]
    for k in MODELS:
        out[k+"_ae"]=abs(out[k]-out["natural"])
        for field in ("loss","within","raw"):
            name=k+"_"+field
            out[name]=(x[name]+y[name])/2
    for field in ("loss","within","raw"):
        out["gain_"+field]=out["P_"+field]-out["D_"+field]
    out["depth_gap"]=out["D"]-out["shuffle"]
    out["advantage"]=out["D"]-out["P"]
    out["coarse"]=out["C"]-out["P"]
    return out


def collect(stage):
    with (P/"results/profile.csv").open() as f:
        priors={r["rule"]:[float(r["original"+i]) for i in "01"] for r in csv.DictReader(f)}
    seeds = range(202612244701,202612244703) if stage=="precheck" else range(202612245101,202612245117)
    for rule in RULES:
        for seed in seeds:
            f=P/"scratch"/stage/f"{rule}_{seed}"
            status=f.with_suffix(".done").read_text().split(",")[2]
            with f.with_suffix(".csv").open() as src:
                trip=0
                meta=[]
                for r in csv.DictReader(src):
                    trip+=int(r["first"])
                    meta.append((int(r["band"]),trip))
            bands=[[],[]]
            with f.with_suffix(".forks").open() as src:
                paths=[list(map(int,r)) for r in csv.reader(src)]
            if stage=="precheck":
                old=P/"scratch/pool"/f.with_suffix(".forks").name
                with old.open() as src:
                    assert [r[:15] for r in paths]==[list(map(int,r)) for r in csv.reader(src)]
            with f.with_suffix(".attempts").open() as src:
                assert [(r[0],r[1]) for r in paths]==[(int(r[0]),24 if int(r[1])==3 else 88)
                    for r in csv.reader(src) if int(r[1])>=2]
            caps=0
            for row in paths:
                assert len(row)==39 and row[1:3]==row[3:5]
                b,t=meta[row[0]]
                exits=row[3::2]
                caps+=exits.count(0)
                bands[b].append((int(row[1]==24),[int(d==24) for d in exits],t))
            z=dict(rule=rule,seed=seed,status=status,caps=caps,ok=0)
            first=[]
            for i,a in enumerate(bands):
                first.append([v[0] for v in split(a,lambda r:r[2]).values()])
                z[f"n{i}"],z[f"trips{i}"]=len(a),len(first[i])
            if stage=="predict" and status=="done" and not caps and min(map(len,bands))>=100 and min(map(len,first))>=10:
                z["ok"]=1
                z.update(paired(bands,priors[rule]))
                z.update({"first_"+k:v for k,v in paired(first,priors[rule]).items() if k.startswith("gain")})
            yield z


def score(data):
    for rule in RULES:
        rows=[r for r in data if r["rule"]==rule and r["ok"]]
        z=dict(rule=rule,n=len(rows))
        if len(rows)>=2:
            for k in rows[0]:
                if k in {"rule","seed","status","ok","caps"}:
                    continue
                vals=[r[k] for r in rows]
                z[k]=mean(vals)
                z[k+"_sd"]=stdev(vals)
                z[k+"_pos"]=sum(v>0 for v in vals)
                z[k+"_med"]=median(vals)
        if len(rows)>=12:
            if rule==RULES[0]:
                z["P_pass"]=z["gain_loss"]>=.005 and z["gain_loss_pos"]>=12
                z["within_pass"]=z["gain_within"]>=.002
                z["Q_pass"]=z["D_ae"]<=.055 and z["D_ae"]<z["P_ae"]
                z["replacement"]=abs(z["depth_gap"])<=.03 and z["advantage"]>=.05
                z["broad"]=z["advantage"]>0 and z["coarse"]>=.75*z["advantage"]
            else:
                z["comparison"]=abs(z["gain_loss"])<=.003
        yield z


# Exact enumeration of independent fair coin draws against y=0.
fixture=losses([((a+b)/2,(c+d)/2) for a,b,c,d in product(range(2),repeat=4)])
assert fixture["loss"]==.25 and fixture["within"]==0 and fixture["raw"]==.3125
assert losses([(0,0),(1,1)])["within"]==.25
if __name__=="__main__":
    stage=sys.argv[1]
    assert stage in ("precheck","predict")
    data=list(collect(stage))
    if stage=="precheck":
        print(len(data),sum(z["n0"]+z["n1"] for z in data),sum(z["caps"] for z in data))
    else:
        save("predict.csv",data)
        save("prediction.csv",score(data))
