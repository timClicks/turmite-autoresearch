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


def summarize_window(rows, baseline,models):
    z = {"natural":mean(y for y,_,_ in rows),
         "shuffle":mean(draws[2] for _,draws,_ in rows)}
    for j,k in enumerate(models):
        pairs = []
        for y,draws,_ in rows:
            if k=="prior":
                a,b,c,d=[baseline]*4
            elif k=="blend":
                a,b,c,d=[(v+baseline)/2 for v in draws[14:18]]
            else:
                a,b,c,d=draws[6+4*j:10+4*j]
            pairs.append(((a+b)/2-y,(c+d)/2-y))
        stats=losses(pairs)
        z.update({k+"_"+name:value for name,value in stats.items()})
        z[k]=z["natural"]+(stats["half1"]+stats["half2"])/2
    return z


def paired(bands, prior,models=MODELS):
    x,y=[summarize_window(a,p,models) for a,p in zip(bands,prior,strict=True)]
    out={}
    for k in (*models,"natural","shuffle"):
        out[k+"0"],out[k+"1"]=x[k],y[k]
        out[k]=x[k]-y[k]
    for k in models:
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
    factor=stage.startswith("factor")
    models=("D","P","C","T","H","O","I","prior","blend") if factor else MODELS
    seeds={"precheck":range(202612244701,202612244703),"predict":range(202612245101,202612245117),
           "factorcheck":range(202612245101,202612245103),"factor":range(202612245201,202612245217)}[stage]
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
            if stage=="factorcheck":
                with (P/"scratch/predict"/f.with_suffix(".forks").name).open() as src:
                    assert [r[:39] for r in paths]==[list(map(int,r)) for r in csv.reader(src)]
            with f.with_suffix(".attempts").open() as src:
                assert [(r[0],r[1]) for r in paths]==[(int(r[0]),24 if int(r[1])==3 else 88)
                    for r in csv.reader(src) if int(r[1])>=2]
            caps=fallback=0
            for row in paths:
                if factor:
                    fallback+=row.pop()
                assert len(row)==(71 if factor else 39) and row[1:3]==row[3:5]
                b,t=meta[row[0]]
                exits=row[3::2]
                caps+=exits.count(0)
                bands[b].append((int(row[1]==24),[int(d==24) for d in exits],t))
            z=dict(rule=rule,seed=seed,status=status,caps=caps,ok=0)
            first=[]
            for i,a in enumerate(bands):
                first.append([v[0] for v in split(a,lambda r:r[2]).values()])
                z[f"n{i}"],z[f"trips{i}"]=len(a),len(first[i])
            if factor:
                z["fallback"]=fallback
            if stage in ("predict","factor") and status=="done" and not caps and min(map(len,bands))>=100 and min(map(len,first))>=10:
                z["ok"]=1
                z.update(paired(bands,priors[rule],models))
                if factor:
                    z.update(factor_terms(z))
                z.update({"first_"+k:v for k,v in paired(first,priors[rule]).items() if k.startswith("gain")})
            yield z


def factor_terms(z):
    def terms(a,b):
        left=z[a]-z["P"]
        right=z["C"]-z[b]
        return (left+right)/2,right-left
    h,interaction=terms("H","T")
    outer,location=terms("O","I")
    return dict(hidden=h,interaction=interaction,outer=outer,location=location,
                hidden_win=int(z["H"]>z["T"]),blend_gain=z["prior_loss"]-z["blend_loss"],
                blend_within=z["prior_within"]-z["blend_within"])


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
            if "hidden" in z:
                if rule==RULES[0]:
                    z["contrast_pass"]=z["coarse"]>=.05
                    z["hidden_pass"]=z["coarse"]>0 and z["hidden"]>=.7*z["coarse"] and z["hidden_win_pos"]>=12
                    z["outer_pass"]=z["coarse"]>0 and z["outer"]>=.7*z["coarse"]
                    z["blend_pass"]=z["blend_ae"]<min(.055,z["prior_ae"],z["C_ae"]) and z["blend_loss"]<min(z["prior_loss"],z["C_loss"])
                else:
                    z["comparison"]=abs(z["coarse"])<=.03
            elif rule==RULES[0]:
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
toy=dict(C=1,P=0,H=1,T=0,O=1,I=0,prior_loss=0,blend_loss=0,prior_within=0,blend_within=0)
assert factor_terms(toy)["hidden"]==factor_terms(toy)["outer"]==1
assert factor_terms(toy)["interaction"]==0
if __name__=="__main__":
    stage=sys.argv[1]
    assert stage in ("precheck","predict","factorcheck","factor")
    data=list(collect(stage))
    if stage.endswith("check"):
        print(len(data),sum(z["n0"]+z["n1"] for z in data),sum(z["caps"] for z in data))
    elif stage=="factor":
        save("factor.csv",data)
        save("components.csv",score(data))
    else:
        save("predict.csv",data)
        save("prediction.csv",score(data))
