"""Run registered calibration only; never reads development results."""
import json
import numpy as np
from scipy.ndimage import distance_transform_cdt
from common import RES, summary, fit, contrast, theta, save

SEED=2026102503

def arrays(h,t,w=None,L=100):
    n=len(h)
    return dict(h=np.asarray(h),t=np.asarray(t),w=np.ones(n) if w is None else w,L=np.full(n,L),cens=np.zeros(n),id=np.arange(n))

def selected(t,runs=72,k=16):
    st=np.searchsorted([3,31,511],t,side="left")
    ids=[]; weights=[]
    for run in np.array_split(np.arange(len(t)),runs):
        for s in range(4):
            ix=run[st[run]==s]; ix=ix[:k]
            if len(ix):
                ids.extend(ix); weights.extend([np.sum(st[run]==s)/len(ix)]*len(ix))
    return np.array(ids),np.array(weights)

def take(a,ids,w):
    return dict({k:v[ids] for k,v in a.items()},w=w)

def disc(seed,n=5000,R=102,cap=1<<20):
    rng=np.random.default_rng(seed)
    g=np.arange(-R-2,R+3); X,Y=np.meshgrid(g,g,indexing="ij")
    v=X*X+Y*Y<=R*R
    inner=v&np.roll(v,1,0)&np.roll(v,-1,0)&np.roll(v,1,1)&np.roll(v,-1,1)
    depth=distance_transform_cdt(inner,metric="taxicab")
    starts=np.argwhere(depth==1); pos=starts[rng.integers(len(starts),size=n)].copy()
    t=np.zeros(n,dtype=np.int64); h=np.ones(n,dtype=np.int64); active=np.arange(n)
    moves=np.array([[1,0],[-1,0],[0,1],[0,-1]])
    for step in range(1,cap+1):
        if not len(active):break
        pos[active]+=moves[rng.integers(4,size=len(active))]
        d=depth[pos[active,0],pos[active,1]]
        h[active]=np.maximum(h[active],d);t[active]=step
        active=active[d>0]
    a=arrays(h,t,L=v.sum()/(v&~inner).sum());a["cens"][active]=1
    return a

def main():
    rng=np.random.default_rng(SEED); out={"seed":SEED,"worlds":200,"runs":72,"K":16}
    planted={}; paired={}
    for nu in [1.,1.5,2.]:
        estimates=[]
        for _ in range(200):
            h=np.minimum(np.ceil(1/rng.random(144000)),10000)
            t=np.maximum(1,np.round(2*h**nu*rng.lognormal(0,.7,len(h))))
            a=arrays(h,t);ix,w=selected(t)
            estimates.append(fit(summary(take(a,ix,w)))[0])
        planted[str(nu)]={"mean":float(np.nanmean(estimates)),"bias":float(np.nanmean(estimates)-nu),"sd":float(np.nanstd(estimates,ddof=1))}
    for delta,ratio in [(0,1),(0,.5),(-.5,1),(.5,1)]:
        estimates=[]
        for _ in range(200):
            h=np.minimum(np.ceil(1/rng.random(144000)),10000)
            # Replica h differs; independent depth is a deliberate transport stress test.
            hr=np.minimum(np.ceil(1/rng.random(len(h))),10000)
            t=np.maximum(1,np.round(512*(h/16)**2*rng.lognormal(0,.7,len(h))))
            tr=np.maximum(1,np.round(512*ratio*(hr/16)**(2+delta)*rng.lognormal(0,.7,len(h))))
            ix,w=selected(t)
            c=contrast(summary(take(arrays(h,t),ix,w)),summary(take(arrays(hr,tr),ix,w)))
            estimates.append([c["delta_nu"],c["log2_c_ratio"]])
        e=np.array(estimates); valid=np.all(np.isfinite(e),axis=1)
        paired[f"delta{delta}_ratio{ratio}"]={"valid":int(valid.sum()),"bias":(np.nanmean(e,axis=0)-[delta,np.log2(ratio)]).tolist(),"sd":np.nanstd(e,axis=0,ddof=1).tolist()}
    out["planted"]=planted;out["paired"]=paired
    # Time drift breaks exchangeability even with exactly the same weights.
    h=np.minimum(np.ceil(1/rng.random(144000)),10000)
    phase=np.tile(np.linspace(0,1,2000),72)
    t=np.maximum(1,np.round(2*h**2*2**(2*phase)))
    a=arrays(h,t);ix,w=selected(t)
    out["drift_diagnostic"]={"all_fit":fit(summary(a)),"firstK_fit":fit(summary(take(a,ix,w)))}
    batches=[disc(SEED+100+i) for i in range(12)]
    full={k:np.concatenate([a[k] for a in batches]) for k in batches[0]};full["id"]=np.arange(60000)
    truth=summary(full);est=[]
    for _ in range(200):
        ix=rng.integers(60000,size=144000)
        pool={k:v[ix] for k,v in full.items()};pool["id"]=np.arange(len(ix))
        keep,w=selected(pool["t"]);est.append(fit(summary(take(pool,keep,w)))[0])
    out["disc"]={"nu":fit(truth)[0],"theta":theta(truth),"L":float(full["L"][0]),"censored":int(full["cens"].sum()),"weighted_bias":float(np.nanmean(est)-fit(truth)[0]),"weighted_sd":float(np.nanstd(est,ddof=1))}
    out["pass"]=bool(all(abs(v["bias"])<=.15 for v in planted.values()) and
        all(v["valid"]>=190 and abs(v["bias"][0])<=.1 and abs(v["bias"][1])<=.15 for v in paired.values()) and
        1.6<=out["disc"]["nu"]<=2.4 and abs(out["disc"]["weighted_bias"])<=.2)
    # Small sufficient statistics allow notebooks/contrast analysis without raw disc trajectories.
    save("disc_batches.json",{"batches":[{k:np.asarray(v).tolist() for k,v in summary(a).items()} for a in batches]})
    save("calibration.json",out)
    print(json.dumps(out,indent=2))
    if not out["pass"]:raise SystemExit("Calibration failed; cohort gate CLOSED")

if __name__=="__main__":main()
