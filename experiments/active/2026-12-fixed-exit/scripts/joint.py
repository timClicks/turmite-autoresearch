"""Freeze rule-specific fits before scoring the next untouched panel."""
import csv
import math
import sys
from statistics import mean, stdev

import numpy as np
from analyze import P, save, split
from predict import RULES


def read(path):
    with path.open() as f:
        return list(csv.DictReader(f))


def traces(stage, rule, seed):
    path = P/"scratch"/stage/f"{rule}_{seed}"
    trip = 0
    meta = []
    for r in read(path.with_suffix(".csv")):
        trip += int(r["first"])
        meta.append((int(r["band"]), trip))

    def raw(stage):
        with (P/"scratch"/stage/path.with_suffix(".forks").name).open() as f:
            return [list(map(int, r)) for r in csv.reader(f)]

    rows = raw(stage)
    if stage != "joint":
        for r, old in zip(rows, raw("factor"), strict=True):
            assert r[:15] == old[:15]
            if stage == "jointcheck":
                assert r[23:31]+r[39:47] == old[23:31]+old[39:47]
        if stage == "jointcheck":
            assert [r[-5:] for r in rows] == [r[-5:] for r in raw("fit")]
    with path.with_suffix(".attempts").open() as f:
        assert [(r[0], r[1]) for r in rows] == [
            (int(i), 24 if int(k) == 3 else 88) for i,k,*_ in csv.reader(f) if int(k) >= 2]
    bands = [[], []]
    caps = fallback = 0
    for r in rows:
        assert len(r) == (21 if stage == "fit" else 53)
        caps += r[3:-6:2].count(0)
        if r[3]:
            assert r[1:3] == r[3:5]
        b,t = meta[r[0]]
        missing,area,n,a,m,c = r[-6:]
        assert 0 <= a <= n and 0 <= c <= m and n*m > 0
        fallback += missing
        x = (math.log2(area/49152), a/n, c/m)
        arms = r[15:-6:2]
        bands[b].append((x, int(r[1] == 24), t,
                         *(arms[j:j+4].count(24)/4 for j in range(0,len(arms),4))))
    first = [[v[0] for v in split(b,lambda row: row[2]).values()] for b in bands]
    status = path.with_suffix(".done").read_text().split(",")[2]
    ok = status == "done" and not caps and min(map(len,bands)) >= 100 and min(map(len,first)) >= 10
    return dict(rule=rule, seed=seed, status=status, caps=caps, fallback=fallback,
                n0=len(bands[0]), n1=len(bands[1]), trips0=len(first[0]), trips1=len(first[1]),
                ok=int(ok)), bands, first


def fit(starts, dim):
    x,y,w = zip(*[(x[:dim], y, 1/(len(starts)*2*len(b)))
                  for bands in starts for b in bands for x,y,*_ in b])
    x,y,w = map(np.asarray,(x,y,w))
    intercept = math.fsum(w*y)
    mu = np.array([math.fsum(w*v) for v in x.T])
    scale = np.array([math.sqrt(math.fsum(w*(v-m)**2)) for v,m in zip(x.T,mu)])
    z = (x-mu)/scale
    gram = np.array([[math.fsum(w*u*v) for v in z.T] for u in z.T])
    rhs = [math.fsum(w*v*(y-intercept)) for v in z.T]
    slopes = np.linalg.solve(gram+.01*np.eye(dim), rhs)
    result = dict(intercept=intercept, dim=dim, starts=len(starts), launches=len(x))
    for i in range(dim):
        result.update({f"mu{i}":mu[i], f"sd{i}":scale[i], f"beta{i}":slopes[i]})
    return result


def forecast(x, model):
    y = float(model["intercept"])
    for i in range(int(model["dim"])):
        y += float(model[f"beta{i}"])*(x[i]-float(model[f"mu{i}"]))/float(model[f"sd{i}"])
    return min(1.,max(0.,y))


def score(bands, models):
    out = {}
    for i,band in enumerate(bands):
        for name,j in zip(("natural","S","P","J","T"),(1,3,4,5,6)):
            out[name+str(i)] = mean(r[j] for r in band)
        for name,m in models.items():
            err = [forecast(x,m)-y for x,y,*_ in band]
            loss = mean(e*e for e in err)
            out[name+str(i)] = out["natural"+str(i)]+mean(err)
            for key,val in (("_loss",loss),("_within",loss-mean(err)**2)):
                out[name+key] = out.get(name+key,0)+val/2
    for name in ("natural","S","P","J","T",*models):
        out[name] = out[name+"0"]-out[name+"1"]
    for name in models:
        out[name+"_ae"] = abs(out[name]-out["natural"])
    for a,b in (("T","P"),("S","P"),("S","J"),("J","P")):
        out[a+b] = out[a]-out[b]
    for k in ("loss","within","ae"):
        out["gain_"+k] = out["area_"+k]-out["turn_"+k]
    return out


def check():
    # Triplication of one window must leave the two-point fit unchanged.
    toy = [[ [((0,),0)]*3, [((1,),1)] ]]
    m = fit(toy,1)
    assert math.isclose(m["beta0"],.5/1.01) and m["intercept"] == .5
    assert forecast((2,),m) == 1 and forecast((-1,),m) == 0
    a = dict(m,beta0=0)
    data = [[((i,),i,0,i,0,0,i)] for i in (1,0)]
    s = score(data,dict(area=a,turn=m))
    assert s["SP"] == 1 and s["gain_within"] == 0
    assert math.isclose(s["gain_loss"],.25-(.5-.5/1.01)**2)


def run(stage):
    check()
    base,n = {"jointcheck":(201,2),"fit":(201,16),"joint":(301,16)}[stage]
    rows,weights,summary = [],[],[]
    for rule in RULES:
        valid = []
        if stage == "joint":
            models = {r["model"]:r for r in read(P/"results/weights.csv") if r["rule"] == rule}
        for seed in range(202612245000+base,202612245000+base+n):
            z,bands,first = traces(stage,rule,seed)
            rows.append(z)
            if z["ok"]:
                valid.append(bands)
                if stage == "joint":
                    z.update(score(bands,models))
                    z.update({"first_"+k:v for k,v in score(first,models).items()})
        print(rule,len(valid),sum(len(b) for start in valid for b in start))
        if stage == "jointcheck":
            assert len(valid) == n
            continue
        if len(valid) < 12:
            continue
        if stage == "fit":
            for model,d in (("area",1),("turn",3)):
                weights.append(dict(rule=rule,model=model,**fit(valid,d)))
        else:
            a = [r for r in rows if r["rule"] == rule and r["ok"]]
            s = dict(rule=rule,n=len(a))
            for k in list(a[0])[list(a[0]).index("natural0"):]:
                v = [r[k] for r in a]
                s.update({k:mean(v),k+"_sd":stdev(v),k+"_pos":sum(x>0 for x in v)})
            if rule == RULES[0]:
                s.update(turn_pass=s["TP"]>=.04 and s["SP"]>=.75*s["TP"] and s["SJ_pos"]>=12,
                         error_pass=s["turn_ae"]<min(.055,s["area_ae"]),
                         gain_pass=s["gain_loss"]>=.002 and s["gain_loss_pos"]>=12,
                         within_pass=abs(s["gain_within"])<.002)
            else:
                s.update(comparison=abs(s["TP"])<=.03)
            summary.append(s)
    if stage == "fit":
        save("training.csv",rows)
        assert len(weights)==4
        save("weights.csv",weights)
    if stage == "joint":
        save("joint.csv",rows)
        save("shallow.csv",summary)


if __name__ == "__main__":
    run(sys.argv[1])
