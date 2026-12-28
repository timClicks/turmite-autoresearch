"""Forecast the first uninterrupted excursion outside the rotated pre-L square."""
import hashlib
import sys
import numpy as np
import polars as pl
from colours import P, WORDS, panel, fit, check, save
from exit_forecast import design, derive
from exit_matched import split

POWERS = [1,2,4,6,8,12,16,20]
LIMIT = 2**20


def sample(stage, word):
    root = P/"scratch/colours"/("entry-"+stage)
    blocks = [202612290201] if stage=="test" else [202612280201]
    if stage=="train" and word==WORDS[0]:
        blocks.append(202612280301)
    frames, runs = [], []
    for first in blocks:
        for seed in range(first,first+16):
            stem = root/f"{word}_{seed}"
            w,s,status,steps,area = stem.with_suffix(".done").read_text().split(",")
            assert (word,seed)==(w,int(s))
            rec = dict(rule=word,seed=seed,status=status,steps=int(steps),area=int(area))
            runs.append(rec)
            if status!="done":
                assert stage=="test"
                continue
            frame = pl.read_csv(stem.with_suffix(".csv")).with_columns(pl.lit(seed).alias("seed"))
            z = derive(frame,word)
            exits = z.filter("out")
            assert (exits["end"]+exits["stop"]+LIMIT<=int(steps)).all()
            assert exits["outside"].min()>=2 and exits["outside"].max()<=LIMIT+1
            # The target is strictly inside. Re-entry must precede its next visit.
            exact = exits.filter(pl.col("outside")<=LIMIT)
            assert (exact["stop"]+exact["outside"] < exact["lag"]).all()
            assert (exits["outside"]<=exits["lag"]-exits["stop"]).all()
            rec.update(n=z.height,hit=z["hit"].sum(),exits=exits.height,
                       pending=z.height-z["hit"].sum()-exits.height)
            frames.append(z)
    z = pl.concat(frames)
    if stage=="train":
        ref = panel("train",word)[0].filter(pl.col("band")==1).drop("band")
        assert ref.equals(z.select(ref.columns))
    t = z.filter("out")
    x = design(t,word)
    return t,dict(ED=x["ED"],CED=np.column_stack([x["CE"],t["stop"]])),runs


def train():
    check()
    manifest, models, runs = [], {}, []
    for word in WORDS:
        t,x,meta = sample("train",word)
        runs.extend(meta)
        for k in POWERS:
            y = (t["outside"].to_numpy()>2**k).astype(int)
            eligible = min(y.sum(),len(y)-y.sum())>=100
            for key,z in x.items():
                digest = ""
                if eligible:
                    m = fit(z,y,"C",numeric_last=True)
                    digest = hashlib.sha256(m.predict_proba(z)[:,1].astype("<f8").tobytes()).hexdigest()
                    models[word,k,key] = m
                manifest.append(dict(rule=word,power=k,model=key,n=len(y),late=int(y.sum()),digest=digest))
            print(word,k,len(y),y.sum(),eligible,flush=True)
    save("entry_train",runs)
    save("entry_manifest",manifest)
    return models

def score(models):
    rows, runs = [], []
    for word in WORDS:
        t,x,meta = sample("test",word)
        runs.extend(meta)
        for k in POWERS:
            y = (t["outside"].to_numpy()>2**k).astype(int)
            err = {key:models[word,k,key].predict_proba(z)[:,1]-y
                   for key,z in x.items() if (word,k,key) in models}
            for seed in np.unique(t["seed"].to_numpy()):
                mask = t["seed"].to_numpy()==seed
                s = t.filter(mask)
                _,groups,count = np.unique(s.select("first","u","v","stop").to_numpy(),
                                           axis=0,return_inverse=True,return_counts=True)
                record = dict(rule=word,seed=int(seed),power=k,n=s.height,
                              outside=int(y[mask].sum()),target=(s["lag"]>s["stop"]+2**k).sum(),
                              singletons=int((count==1).sum()))
                for key,errors in err.items():
                    record[key] = np.mean(errors[mask]**2)
                    record["within_"+key] = split(errors[mask],groups)[0]
                rows.append(record)
    save("entry_runs",runs)
    save("entry_scores",rows)


def report():
    runs = pl.read_csv(P/"results/colour_entry_runs.csv")
    scores = pl.read_csv(P/"results/colour_entry_scores.csv")
    for word in WORDS:
        r = runs.filter(pl.col("rule")==word)
        print(word,r["status"].value_counts().rows(),r.select("n","hit","exits","pending").sum().row(0))
        t = scores.filter((pl.col("rule")==word)&(pl.col("n")>=100)).with_columns(
            gain=pl.col("ED")-pl.col("CED"),within=pl.col("within_ED")-pl.col("within_CED"),
            tail=pl.col("outside")/pl.col("n"),wait=pl.col("target")/pl.col("n"))
        print("min exits",t["n"].min(),"starts",t["seed"].n_unique())
        for k in [*POWERS,None]:
            q = (t.filter(pl.col("power")==k) if k is not None else
                 t.group_by("seed").agg(pl.col("ED","CED","gain","within").mean(),
                                        pl.col("gain").count().alias("valid")).filter(pl.col("valid")==len(POWERS)))
            q = q.sort("seed")
            if k is not None:
                print(k,q["outside"].sum(),q["target"].sum(),
                      *[f"{q[c].mean():.6f}±{q[c].std():.6f}" for c in ("tail","wait")])
            if q["gain"].count()<12:
                print("unsupported")
                continue
            print(k or "average",f"{q['ED'].mean():.7f} {q['CED'].mean():.7f}",
                  *[f"{q[c].mean():.8f}±{q[c].std():.8f} {(q[c]>0).sum()}" for c in ("gain","within")])


if __name__=="__main__":
    mode, = sys.argv[1:]
    assert mode in ("train","test","report")
    if mode=="test":
        assert (P/"results/colour_entry_manifest.csv").exists()
        score(train())
    elif mode=="train":
        train()
    if mode!="train":
        report()
