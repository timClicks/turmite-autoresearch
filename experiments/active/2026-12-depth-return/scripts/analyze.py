"""Paired decomposition. Run --check before simulating."""
from pathlib import Path
import sys
import numpy as np
import polars as pl

base=Path(__file__).resolve().parents[1]
raw=base/"scratch/raw"
out=base/"results"


def split(x,y,width):
    def binning(a):
        h=a[:,1]//width
        n=np.bincount(h,minlength=256)
        means=[np.bincount(h,weights=a[:,j],minlength=256)/np.maximum(n,1) for j in [0,2]]
        return n/len(a),*means
    p,t,r=binning(x)
    q,u,s=binning(y)
    w=np.minimum(p,q)
    common=w>0
    avg=(p+q)*common/2
    mix=((q-p)*common)@((t+u)/2)
    clock=avg@(u-t)
    back=avg@(s-r)
    extra=(q*~common)@u
    lost=(p*~common)@t
    delta=y[:,0].mean()-x[:,0].mean()
    assert abs(delta-(mix+clock+extra-lost))<1e-6
    return dict(overlap0=p[common].sum(),overlap1=q[common].sum(),mass=w.sum(),
                mix=mix,back=back,before=clock-back,extra=extra,lost=lost,
                ratio=(w@s)/(w@r) if w.sum() else None)


def check():
    a=[5000,20,3000]
    b=[9000,40,6000]
    x=np.array([a,a,b])
    m=split(x,np.array([a,b,b]),8)
    assert abs(m["mix"]-4000/3)<1e-8 and m["ratio"]==1
    y=x.copy()
    y[:,0]+=y[:,2]
    y[:,2]*=2
    c=split(x,y,8)
    assert c["ratio"]==2 and c["mix"]==0 and c["before"]==0
    assert split(x,np.array([[6000,80,3500]]),8)["ratio"] is None
    print("mix, clock and disjoint controls passed")


def crossing(a):
    h=a[a[:,1]>=16,3]
    low=a[(a[:,1]>=16)&(a[:,1]<32),3]
    return len(h),len(low),h.mean() if len(h) else None,low.mean() if len(low) else None


def analyze():
    rows=[]
    status=[]
    for rule in (base/"rules.txt").read_text().splitlines():
        for seed in range(202612240101,202612240109):
            stem=raw/f"{rule}_{seed}"
            key,s,state,t,area=stem.with_suffix(".done").read_text().strip().split(",")
            assert (key,int(s))==(rule,seed)
            status.append(dict(rule=rule,seed=seed,state=state,t=int(t),area=int(area)))
            if state!="done":
                continue
            data=pl.read_csv(stem.with_suffix(".csv"),schema_overrides={k:pl.Int64 for k in
                ["band","t","peak","back","from16","deep"]}).to_numpy()
            xs=[data[data[:,0]==i,1:] for i in range(2)]
            (h,l,ta,la),(j,k,tb,lb)=map(crossing,xs)
            cross=min(h,j)>=100 and min(l,k)>=50
            for cutoff,width in [(4096,8),(4096,4),(4096,1),(2048,8)]:
                x,y=[z[z[:,0]>=cutoff] for z in xs]
                row=dict(rule=rule,seed=seed,cutoff=cutoff,width=width,n0=len(x),n1=len(y),
                    hits0=h,hits1=j,low0=l,low1=k,cross=cross,
                    hit_ratio=tb/ta if cross else None,low_ratio=lb/la if cross else None,ok=False)
                if min(len(x),len(y)):
                    row.update(split(x,y,width))
                    for i,z in enumerate((x,y)):
                        for col,name in enumerate(["T","H","return","hit","deep"]):
                            if name!="hit":
                                row[name+str(i)]=z[:,col].mean()
                    row.update(delta=row["T1"]-row["T0"],dh=row["H1"]-row["H0"])
                    row["ok"]=bool(min(len(x),len(y))>=100 and min(row["overlap0"],row["overlap1"])>=.5)
                    assert row["deep0"]==0
                rows.append(row)
    pl.DataFrame(status).write_csv(out/"status.csv")
    df=pl.DataFrame(rows,infer_schema_length=None)
    df.write_csv(out/"starts.csv")
    results=[]
    for (rule,cut,width),g in df.group_by(["rule","cutoff","width"],maintain_order=True):
        q=g.filter(pl.col("ok"))
        c=g.filter(pl.col("cross"))
        r=dict(rule=rule,cutoff=cut,width=width,paired=len(g),n=len(q),nc=len(c))
        for a,keys in [(q,"delta dh T0 T1 H0 H1 deep1 ratio mass mix back before extra lost"),(c,"hit_ratio low_ratio")]:
            for key in keys.split():
                r[key]=a[key].mean()
                r[key+"_sd"]=a[key].std()
        r.update(P1=r["delta"]>0 and r["dh"]>0 and r["deep1"]>r["delta"]/2 if len(q)>=6 else None,
                 P2=.8<=r["ratio"]<=1.25 if len(q)>=6 else None,
                 P3=r["hit_ratio"]>=1.5 and .8<=r["low_ratio"]<=1.25 if len(c)>=6 else None)
        results.append(r)
    pl.DataFrame(results,infer_schema_length=None).write_csv(out/"rules.csv")
    for r in results:
        if r["cutoff"]==4096 and r["width"]==8:
            print(*(round(v,3) if isinstance(v,float) else v for v in
                  (r[k] for k in "rule n nc delta dh deep1 ratio hit_ratio low_ratio P1 P2 P3".split())))


if __name__=="__main__":
    check()
    if "--check" not in sys.argv:
        analyze()
