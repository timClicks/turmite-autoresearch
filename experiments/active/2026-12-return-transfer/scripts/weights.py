"""Separate exact time weighting from finite-window episode bookkeeping."""
import csv
from pathlib import Path
import numpy as np
import polars as pl

p=Path(__file__).resolve()
src=p.parents[4]/"experiments/archive/2026-10-kappa-first-passage/results/confirm"
out=p.parents[1]/"results"


def compare(s,f):
    equal=np.mean(f)
    pooled=np.average(f,weights=s)
    gap=np.mean((s-np.mean(s))*(f-equal))/np.mean(s)
    assert abs(pooled-equal-gap)<1e-12
    return equal,pooled,gap


assert np.allclose(compare(np.array([1,3]),np.array([1.,0.])), [.5,.25,-.25])
starts=[]
rows=[]
for r in pl.read_csv(out/"rules.csv").iter_rows(named=True):
    rule=r["rule"]
    group=[]
    for seed in range(202610209001,202610209009):
        with (src/f"{rule}_{seed}.bands.csv").open() as handle:
            for b in csv.DictReader(handle):
                if b["band"]=="2" and b["reached_hi"]=="1":
                    group.append(dict(rule=rule,seed=seed,steps=int(b["steps"]),
                                      fraction=int(b["b_dep"])/int(b["steps"])))
    starts.extend(group)
    equal,pooled,gap=compare(*[np.array([x[k] for x in group]) for k in ("steps","fraction")])
    oracle=r["O2_D"]/(r["O2_D"]+r["O2_T"])
    assert len(group)==r["O2_n"] and abs(equal-r["O2_f"])<1e-12
    rows.append(dict(rule=rule,equal=equal,pooled=pooled,gap=gap,oracle=oracle,
                     residual=abs(oracle-pooled),error=abs(oracle-equal)))
pl.DataFrame(starts).write_csv(out/"starts.csv")
df=pl.DataFrame(rows)
df.write_csv(out/"weights.csv")
print(len(starts),df["residual"].mean(),df["error"].mean(),1-df["residual"].sum()/df["error"].sum())
print(df.filter(pl.col("rule")=="RLLRRLLLLLLL").to_dicts())
