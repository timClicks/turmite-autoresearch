"""Prospective area-only forecast of the post-exit wait."""
from math import sqrt, pi
from statistics import mean, median, stdev
from analyze import collect, save, split, check


def factor(m):
    radius = sqrt(49152*sqrt(2)/pi)
    return (1.5*radius-m-8)/(radius-m-8)


def summary(rows):
    for rule, group in split(rows,lambda r:r["rule"]).items():
        pairs = split(group,lambda r:r["seed"])
        use = []
        for pair in pairs.values():
            assert [r["m"] for r in pair] == [24,72]
            if all(r["ok"] and min(r["exits0"],r["exits1"])>=40 for r in pair):
                use.append([r["duration_1"]/r["duration_0"] for r in pair])
        z = dict(rule=rule,n=len(use))
        if len(use)>=2:
            diff = [b-a for a,b in use]
            z.update(delta=mean(diff),delta_sd=stdev(diff),prediction=factor(72)-factor(24),
                     higher=sum(d>0 for d in diff))
            passed = z["higher"]>=12
            for m,obs in zip([24,72],zip(*use),strict=True):
                errors = [abs(factor(m)/x-1) for x in obs]
                baseline = [abs(1.5/x-1) for x in obs]
                stats = dict(disk=factor(m),observed=mean(obs),sd=stdev(obs),
                             err=median(errors),err_sd=stdev(errors),base=median(baseline))
                passed &= stats["err"]<=.15 and stats["err"]<stats["base"]
                z.update({f"{k}{m}":v for k,v in stats.items()})
            if len(use)>=12:
                z["H"]=passed
        yield z


check()
assert factor(72)>factor(24)>1.5
fixture = [dict(rule="test",seed=i,m=m,ok=1,exits0=40,exits1=40,
                duration_0=1,duration_1=factor(m)) for i in range(16) for m in (24,72)]
assert next(summary(fixture))["H"]
if __name__=="__main__":
    rows=list(collect("hold"))
    save("hold.csv",rows)
    save("forecast.csv",summary(rows))
