"""Post hoc partition of nested returns on joint holdout support."""
import csv
from statistics import mean, stdev
from analyze import P, save, split


def partition(k0,k1,w0,w1,v0,v1):
    count = (k1-k0)*(w0+w1)/2
    clock = (w1-w0)*(k0+k1)/2
    b0,b1 = v0-k0*w0,v1-k1*w1
    assert min(b0,b1)>=0
    assert abs(count+clock+b1-b0-(v1-v0))<1e-6
    return dict(k0=k0,k1=k1,count=count,clock=clock,rest=b1-b0,change=v1-v0)


def summarize():
    with (P/"results/hold.csv").open() as file:
        groups=split(csv.DictReader(file),lambda r:r["rule"])
    for rule,rows in groups.items():
        sample=[]
        for pair in split(rows,lambda r:r["seed"]).values():
            if not all(r["ok"]=="1" and min(int(r["exits0"]),int(r["exits1"]))>=40 for r in pair):
                continue
            a,b=pair
            assert (a["m"],b["m"])==("24","72")
            k=[int(b["exits"+i])/int(a["exits"+i]) for i in "01"]
            z=partition(*k,*(float(r["duration_"+i]) for r in (b,a) for i in "01"))
            for r in pair:
                for key in ("diamond","strip","deep"):
                    z[key+r["m"]]=float(r[key])
            sample.append(z)
        out=dict(rule=rule,n=len(sample))
        for key in sample[0]:
            out[key]=mean(z[key] for z in sample)
            out[key+"_sd"]=stdev(z[key] for z in sample)
        out["share"]=out["count"]/out["change"]
        yield out


assert partition(1,2,5,5,10,15)["count"]==5
assert partition(2,2,5,6,12,14)["clock"]==2
save("nested.csv",summarize())
