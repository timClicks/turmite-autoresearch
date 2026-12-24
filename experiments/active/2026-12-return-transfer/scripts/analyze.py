"""Secondary analysis of the frozen first-passage summaries. No model fitting."""
import csv
import hashlib
import json
from pathlib import Path
from collections import defaultdict
import numpy as np
import polars as pl

script = Path(__file__).resolve()
src = script.parents[4]/"experiments/archive/2026-10-kappa-first-passage/results"
out = script.parents[1]/"results"
digest = hashlib.sha256()


def read(name):
    data = (src/name).read_bytes().replace(b"\r\n", b"\n")
    digest.update(name.encode()+b"\0"+data)
    return list(csv.DictReader(data.decode().splitlines()))


def split(a, b):
    # Each vector holds short steps per entry, long fraction and long mean.
    s, p, m = a
    t, q, n = b
    terms = np.array([t-s, (q-p)*(n+m)/2, (n-m)*(p+q)/2])
    assert np.isclose(sum(terms), t+q*n-s-p*m)
    return terms


assert np.allclose(split((1,.5,10),(1,.5,20)), [0,0,5])
assert np.allclose(split((1,.25,20),(1,.5,20)), [0,5,0])
assert np.allclose(split((1,.5,20),(6,.5,20)), [5,0,0])
ref = {r["rule"]: r for r in read("confirm_predictions_skipP3.csv")}
roles = read("confirm_roles.csv")
assert len(roles) == 768 and len(ref) == 46
assert list(dict.fromkeys(r["rule"] for r in roles)) == (script.parents[1]/"rules.txt").read_text().splitlines()
groups = defaultdict(list)
audit = []
for r in roles:
    spec = r["spec"]
    stem = "confirm/"+spec.replace("@","_")
    bands = read(stem+".bands.csv")
    hist = read(stem+".hist.csv")
    for b in bands:
        j = int(b["band"])
        reason = ("ineligible" if r["rule"] not in ref else
                  "incomplete" if int(b["reached_hi"]) != 1 else "included")
        audit.append(dict(spec=spec, band=j, decision=reason))
        if reason != "included":
            continue
        h = [(int(x["bin"]),int(x["n"]),int(x["steps"])) for x in hist
             if x["label"]=="I" and int(x["band"])==j]
        N, T = int(b["I_entered_complete"]), int(b["I_entered_complete_steps"])
        assert sum(x[1] for x in h)==N and sum(x[2] for x in h)==T
        groups[r["rule"],r["role"],j].append((N,T,int(b["B_entered_complete"]),
            int(b["B_entered_complete_steps"]),int(b["b_dep"])/int(b["steps"]),h,
            int(b["I_entered_unresolved"])))


def stats(rows, octave):
    N,T,B,D = [sum(x[i] for x in rows) for i in range(4)]
    tail = [(n,t) for x in rows for k,n,t in x[5] if k>=4*octave]
    count = sum(n for n,t in tail)
    steps = sum(t for n,t in tail)
    f = np.array([x[4] for x in rows])
    ts = [x[1]/x[0] for x in rows if x[0]]
    return dict(n=len(rows), trips=N, unresolved=sum(x[6] for x in rows),
                T=T/N, D=D/B, f=f.mean(), f_sd=f.std(ddof=1),
                f_scaled=np.mean(f/(2-f)), T_sd=np.std(ts,ddof=1), n_T=len(ts),
                short=(T-steps)/N,p=count/N,m=steps/count if count else 0,
                long_count=count, share=steps/T)


def vector(x):
    return x["short"], x["p"], x["m"]


def ratio(x,y):
    return x/y if y else np.nan


rows = []
for rule,r in sorted(ref.items()):
    k0,k1,o1,o2 = [groups[rule,role,j] for role,j in
                   [("kernel",0),("kernel",1),("outcome",1),("outcome",2)]]
    a,b,c,d,pool = [stats(x,12) for x in (k1,o2,o1,k0,k0+k1)]
    for key,val in [("obs_ET",b["T"]),("obs_BS",b["f"]),("kernel_ET_band1_emp",a["T"])]:
        assert np.isclose(float(r[key]),val,rtol=1e-9,atol=0), (rule,key,val,r[key])
    row = {k:r[k] for k in ("rule","family","stratum")}
    for prefix,st in zip(("K1","O2","O1","K0","pool"),(a,b,c,d,pool)):
        row.update({prefix+"_"+k:v for k,v in st.items()})
    for name,x,y,j in [("fixed",k1,o2,12),("low",k1,o2,10),("high",k1,o2,14),
                       ("control",k1,o1,12),("pooled",k0+k1,o2,12),("paired",o1,o2,12)]:
        u,v = stats(x,j),stats(y,j)
        s,f,t = split(vector(u),vector(v))
        supported = bool(u["p"] and v["p"])
        row.update({name+"_"+key:value for key,value in dict(short=s,freq=f,duration=t,
                    support=int(supported),win=int(supported and t>abs(f)+abs(s)),
                    pr=ratio(v["p"],u["p"]),mr=ratio(v["m"],u["m"])).items()})
    z = stats(o2,14)
    pr,mr = ratio(z["p"],a["p"]),ratio(z["m"],a["m"])
    row.update(move_p=pr,move_m=mr,move_n=z["long_count"],
               move_win=int(.4<=pr<=.625 and 3.2<=mr<=5),
               growth=b["T"]/a["T"], M2_pool=float(r["ET_M2"])/pool["T"],
               M2_ratio=float(r["ET_M2"])/b["T"], same_ratio=c["T"]/a["T"])
    for key,pred in dict(double=2*a["T"],persist=a["T"],M2=float(r["ET_M2"])).items():
        row["T_err_"+key]=abs(pred/b["T"]-1)
    for key,pred in dict(double=a["D"]/(a["D"]+2*a["T"]),start=a["f_scaled"],
                         persist=a["f"],M2=float(r["pred_M2"]),
                         oracle=b["D"]/(b["D"]+b["T"])).items():
        row["B_err_"+key]=abs(pred/b["f"]-1)
        row["B_abs_"+key]=abs(pred-b["f"])
    rows.append(row)

df=pl.DataFrame(rows)
df.write_csv(out/"rules.csv")
pl.DataFrame(audit).write_csv(out/"audit.csv")
rng=np.random.default_rng(20261224)
summary={"input_sha256":digest.hexdigest(),"specs":len(roles)}
for name in ["all","stationary","drifting"]:
    sub=df if name=="all" else df.filter(pl.col("stratum")==name)
    fam=sub["family"].to_numpy()
    ids=[np.where(fam==f)[0] for f in sorted(set(fam))]
    samples=[np.concatenate([ids[i] for i in draw]) for draw in
             rng.integers(len(ids),size=(2000,len(ids)))]
    res={"rules":len(sub),"families":len(ids)}
    for key in sub.columns[3:]:
        a=sub[key].to_numpy()
        if key.endswith(("_win","_support","_unresolved")):
            res[key]=int(sum(a))
        elif key.startswith("B_abs"):
            res[key]=float(a.mean())
        else:
            res[key]=float(np.nanmedian(a))
        if key in ("fixed_win","move_win","growth","move_p","move_m","T_err_double",
                   "fixed_pr","fixed_mr","B_err_start","B_err_double"):
            stat=np.mean if key.endswith("_win") else np.nanmedian
            res[key+"_range"]=np.quantile([stat(a[ix]) for ix in samples],[.025,.975]).tolist()
    summary[name]=res
(out/"summary.json").write_text(json.dumps(summary,indent=2,allow_nan=False)+"\n",encoding="utf8",newline="\n")
for name in ("all","stationary","drifting"):
    print(name,{k:round(v,5) for k,v in summary[name].items() if k in
                ("fixed_win","move_win","growth","fixed_pr","fixed_mr","move_p","move_m",
                 "T_err_double","B_err_start","B_err_double","B_abs_start")})
