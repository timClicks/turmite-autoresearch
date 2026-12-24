"""Fresh-start analysis. No weights proportional to run duration."""
from analyze import base, out, split, check
import sys
import numpy as np
import polars as pl


def clock(a):
    return np.mean(a[:,3]), np.mean(a[:,8])


def measure(x,y):
    overlap=split(x,y,1)
    z=dict(matched=overlap["ratio"],mass=overlap["mass"])
    for i,a in enumerate([x,y]):
        assert np.all(np.diff(a[:,[0,5,6,7,4]],axis=1)<=0)
        assert np.all((a[:,1]>=128)==(a[:,4]>0))
        for key,j in zip(["T","H","d32","d64","d96","d128"],[0,1,5,6,7,4]):
            z[key+str(i)]=a[:,j].mean()
        z["new"+str(i)]=a[a[:,1]>=128,0].sum()/len(a)
        z["p128_"+str(i)]=(a[:,1]>=128).mean()
        legs=a[a[:,1]>=64,9]
        z["legs"+str(i)]=len(legs)
        z["last64_"+str(i)]=legs.mean() if len(legs) else None
    for key in ["T","H","d32","d64","d96","d128","new"]:
        z[key]=z[key+"1"]-z[key+"0"]
    assert z["new0"]==0
    if z["legs0"] and z["legs1"]:
        z["leg_ratio"]=z["last64_1"]/z["last64_0"]
    return z


def controls():
    check()
    x=np.array([[5000,64,2000,4900,0,2000,1,0,16,2000]])
    y=np.array([[9000,128,4000,8900,1500,6000,4001,3000,16,2000]])
    z=measure(x,y)
    assert z["T"]==z["d64"]==4000 and z["new"]==9000 and z["d128"]==1500
    assert clock(y)[1]==clock(x)[1] and z["leg_ratio"]==1
    print("depth and last exit accounting passed")


def main():
    rows=[]
    for rule in (base/"rules.txt").read_text().splitlines():
        for seed in range(202612240201,202612240217):
            stem=base/f"scratch/follow/{rule}_{seed}"
            key,s,state,t,area=stem.with_suffix(".done").read_text().strip().split(",")
            assert (key,int(s))==(rule,seed)
            row=dict(rule=rule,seed=seed,state=state,steps=int(t),area=int(area),ok=False,cross=False,strong=False)
            rows.append(row)
            if state!="done":
                continue
            a=pl.read_csv(stem.with_suffix(".csv")).to_numpy().astype(np.int64)
            assert np.all((a[:,9]>0)==(a[:,2]>=16))
            assert np.all((a[:,10]>0)==(a[:,2]>=64))
            assert np.all(a[:,4]>=a[:,9])
            bands=[a[a[:,0]==i,1:] for i in [0,1]]
            x,y=[b[b[:,0]>=4096] for b in bands]
            u,v=[b[b[:,1]>=16] for b in bands]
            row.update(n0=len(x),n1=len(y),hits0=len(u),hits1=len(v),ok=min(len(x),len(y))>=20,
                       strong=min(len(x),len(y))>=100,cross=min(len(u),len(v))>=40)
            if len(u) and len(v):
                f,l=clock(u)
                g,m=clock(v)
                row.update(first0=f,first1=g,final0=l,final1=m,first=g/f,final=m/l)
            if len(x) and len(y):
                row.update(measure(x,y))
                # Exploratory restriction of the first/last comparison to long trips.
                i,j=x[x[:,1]>=16],y[y[:,1]>=16]
                if len(i) and len(j):
                    f,l=clock(i)
                    g,m=clock(j)
                    row.update(long_first=g/f,long_final=m/l)
    df=pl.DataFrame(rows,infer_schema_length=None)
    df.write_csv(out/"follow_starts.csv")
    results=[]
    for (rule,),group in df.group_by("rule",maintain_order=True):
        for gate in ["ok","strong"]:
            a=group.filter(pl.col(gate))
            b=group.filter(pl.col("cross"))
            z=dict(rule=rule,gate=gate,n=len(a),cross=len(b))
            for sample,cols in [(a,"T0 T1 H0 H1 T H d32 d64 d96 d128 new p128_1 matched mass leg_ratio long_first long_final"),
                                (b,"first0 first1 final0 final1 first final")]:
                for k in cols.split():
                    z[k]=sample[k].mean()
                    z[k+"_sd"]=sample[k].std()
                    z[k+"_n"]=sample[k].count()
            if len(a)>=12:
                z["A"]=z["T"]>0 and z["H"]>0 and z["d64"]>z["T"]/2
                z["C"]=z["T"]>0 and z["new"]>z["T"]/2
            if len(b)>=12:
                z["B"]=z["first"]>=1.5 and .8<=z["final"]<=1.25
            results.append(z)
            if gate=="ok":
                print(*(round(z[k],3) if isinstance(z.get(k),float) else z.get(k)
                        for k in "rule n cross T H d64 new first final matched mass leg_ratio A B C".split()))
    pl.DataFrame(results,infer_schema_length=None).write_csv(out/"follow_rules.csv")


if __name__=="__main__":
    controls()
    if "--check" not in sys.argv:
        main()
