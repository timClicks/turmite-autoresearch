"""Registered bin estimators; no file reads or measurements on import."""
from pathlib import Path
import hashlib
import json
import subprocess
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
EXP = Path(__file__).resolve().parents[1]
RES = EXP / "results"
EDGES = np.array([4, 8, 16, 32, 64, 128, 256, 512])

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def save(name, obj):
    p = RES / name
    if p.exists():
        raise FileExistsError(p)
    obj["provenance"] = {"revision": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
                         "command": subprocess.list2cmdline(__import__("sys").argv),
                         "timestamp": subprocess.check_output(["date", "--iso-8601=seconds"], text=True).strip(),
                         "scripts_sha256": {p.name: sha(p) for p in sorted(Path(__file__).parent.glob("*.py"))}}
    p.write_text(json.dumps(obj, indent=2, allow_nan=True) + "\n")

def summary(a, fac=2, minimum=4):
    h,t,w,L,c = (a[k] for k in ["h","t","w","L","cens"])
    eligible=(h>=minimum)&(h<=fac*L)&(c==0)
    bins=[]
    for lo,hi in zip(EDGES[:-1],EDGES[1:]):
        m=eligible&(h>=lo)&(h<hi)
        bins.append([w[m].sum(),np.sum(w[m]*np.log2(h[m]/16)),np.sum(w[m]*np.log2(t[m])),len(np.unique(a["id"][m])),np.sum(w[m]*t[m])])
    surv=[]
    for h0 in EDGES[:-1]:
        ok=fac*L>=h0
        hit=ok&(h>=h0)
        surv.append([w[ok].sum(),w[hit].sum(),len(np.unique(a["id"][hit]))])
    return {"bins":np.array(bins),"surv":np.array(surv),"time":np.sum(w*t),"weight":w.sum(),"cap_weight":np.sum(w*c),
            "shares":np.array([np.sum(w[m]*t[m]) for m in [h<4,(h>=4)&(h<=L/2),(h>L/2)&(h<=L),(h>L)&(h<=2*L),h>2*L,h>=512,c!=0]])}

def total(parts):
    return {k:sum(p[k] for p in parts) for k in parts[0]}

def resampled(parts, chosen):
    """Bootstrap mass has multiplicity; support counts ORIGINAL departure IDs once."""
    s=total([parts[i] for i in chosen])
    unique=total([parts[i] for i in sorted(set(chosen))])
    s["bins"][:,3]=unique["bins"][:,3]
    s["surv"][:,2]=unique["surv"][:,2]
    return s

def fit(s, mask=None, min_n=30):
    b=s["bins"]
    good=b[:,3]>=min_n
    if mask is not None: good &= mask
    ix=np.flatnonzero(good)
    if len(ix)<3 or ix[-1]-ix[0]<2: return (float("nan"),float("nan"))
    x=b[good,1]/b[good,0]; y=b[good,2]/b[good,0]
    slope,intercept=np.polyfit(x,y,1)
    return float(slope),float(intercept)

def contrast(base, other, min_n=30):
    mask=(base["bins"][:,3]>=min_n)&(other["bins"][:,3]>=min_n)
    b,a=fit(base,mask,min_n); r,c=fit(other,mask,min_n)
    return {"base_nu":b,"other_nu":r,"delta_nu":r-b,"log2_c_ratio":c-a,"c_ratio":2**(c-a),
            "base_c16":2**a,"other_c16":2**c,"bins":np.flatnonzero(mask).tolist(),
            "base_time_coverage":float(base["bins"][mask,4].sum()/base["time"]),
            "other_time_coverage":float(other["bins"][mask,4].sum()/other["time"])}

def theta(s,min_n=30):
    z=s["surv"]; good=(z[:,2]>=min_n)&(z[:,0]>0)&(z[:,1]>0)
    if good.sum()<3:return float("nan")
    return float(-np.polyfit(np.log2(EDGES[:-1][good]),np.log2(z[good,1]/z[good,0]),1)[0])

def interval(x):
    x=np.asarray(x); x=x[np.isfinite(x)]
    return [*np.quantile(x,[.025,.975]).tolist(),len(x)] if len(x) else [float("nan"),float("nan"),0]

def decision(d,a):
    if min(d[2],a[2])<1900:return "unresolved: bootstrap support"
    if d[0]>=-.2 and d[1]<=.2 and a[1]<=.8:return "amplitude shortening"
    if d[1]<-.2 or d[0]>.2:return "exponent change"
    return "unresolved"
