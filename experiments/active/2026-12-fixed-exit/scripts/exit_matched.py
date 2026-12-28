"""Exploratory within-group accounting, holding the original forecasts fixed."""
import hashlib
import numpy as np
import polars as pl
from exit_forecast import P, WORDS, save, panel, derive, traced, design, fit


def split(err, groups):
    count = np.bincount(groups)
    mu = np.bincount(groups, weights=err)[groups] / count[groups]
    within = np.mean((err-mu)**2)
    between = np.mean(mu**2)
    assert abs(within + between - np.mean(err**2)) < 1e-12
    return within, between


def main():
    groups = np.array([0,0,3,3])
    assert split(np.array([1.,1.,0.,0.]),groups)==(0.,.5)
    assert split(np.array([-1.,1.,0.,0.]),groups)==(.5,0.)
    word = WORDS[0]
    def earlier(name):
        return pl.read_csv(P/f"results/colour_exit_{name}.csv").filter(
            (pl.col("rule")==word) & (pl.col("power")==20))
    scores, manifest = earlier("scores"), earlier("manifest")
    data = derive(panel("train",word)[0].filter(pl.col("band")==1),word).filter("out")
    fresh = traced(word)[0].filter("out")
    rows = []
    for name in ("exit","survive"):
        train, test = [t if name=="exit" else t.filter("w64") for t in (data,fresh)]
        x,z = design(train,word),design(test,word)
        errors = {}
        for k in ("E","CE"):
            model = fit(x[k],train["w20"].to_numpy().astype(int),"C")
            digest = hashlib.sha256(model.predict_proba(x[k])[:,1].astype("<f8").tobytes()).hexdigest()
            assert digest==manifest.filter((pl.col("group")==name)&(pl.col("model")==k))["digest"].item()
            errors[k] = model.predict_proba(z[k])[:,1]-test["w20"].to_numpy()
        for row in scores.filter(pl.col("group")==name).iter_rows(named=True):
            mask = test["seed"].to_numpy()==row["seed"]
            t = test.filter(mask)
            assert t.height==row["n"]
            for timed in (False,True):
                cols = ["first","u","v","h"] + (["stop"] if timed else [])
                _,index,count = np.unique(t.select(cols).to_numpy(),axis=0,
                                          return_inverse=True,return_counts=True)
                parts = {}
                for k,err in errors.items():
                    a,b = split(err[mask],index)
                    assert abs(a+b-row[k])<1e-12
                    parts["within_"+k],parts["between_"+k] = a,b
                rows.append(dict(group=name,seed=row["seed"],timed=timed,n=t.height,
                                 groups=len(count),singletons=int((count==1).sum()),**parts))
    save("exit_matched",rows)
    for key,t in pl.DataFrame(rows).partition_by(["group","timed"],as_dict=True).items():
        gain = t["within_E"]-t["within_CE"]
        print(key,t["n"].sum(),t["singletons"].sum(),gain.mean(),gain.std(),(gain>0).sum())


if __name__=="__main__":
    main()
