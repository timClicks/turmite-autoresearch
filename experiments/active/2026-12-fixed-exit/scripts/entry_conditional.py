"""Post-score follow-up. Condition on having stayed outside continuously."""
import numpy as np
import polars as pl
from entry import P, WORDS, sample, fit, save


def main():
    word = WORDS[0]
    train,x,_ = sample("train",word)
    test,z,_ = sample("test",word)
    ref = pl.read_csv(P/"results/colour_entry_scores.csv").filter(pl.col("rule")==word)
    rows = []
    for cutoff in (2,64):
        selected = train["outside"].to_numpy()>cutoff
        eligible = test["outside"].to_numpy()>cutoff
        seeds = test["seed"].to_numpy()
        for power in (16,20):
            y = (train["outside"].to_numpy()[selected]>2**power).astype(int)
            assert min(y.sum(),len(y)-y.sum())>=100
            actual = (test["outside"].to_numpy()[eligible]>2**power).astype(int)
            loss = {}
            for key in x:
                model = fit(x[key][selected],y,"C",numeric_last=True)
                loss[key] = (actual-model.predict_proba(z[key][eligible])[:,1])**2
            for seed in np.unique(seeds):
                mask = seeds[eligible]==seed
                base = ref.filter(pl.col("seed")==seed)
                assert mask.sum()==base.filter(2**pl.col("power")==cutoff)["outside"].item()
                assert actual[mask].sum()==base.filter(pl.col("power")==power)["outside"].item()
                rows.append(dict(seed=int(seed),cutoff=cutoff,power=power,train=len(y),
                                 train_late=int(y.sum()),n=int(mask.sum()),late=int(actual[mask].sum()),
                                 **{k:v[mask].mean() for k,v in loss.items()}))
    save("entry_conditional",rows)
    for key,t in pl.DataFrame(rows).partition_by(["cutoff","power"],as_dict=True).items():
        print(key,"total",t["n"].sum(),"min",t["n"].min())
        t = t.filter(pl.col("n")>=100)
        if t.height>=12:
            d = t["ED"]-t["CED"]
            print(t.height,t["ED"].mean(),t["CED"].mean(),d.mean(),d.std(),(d>0).sum())
        else:
            print("unsupported")


if __name__=="__main__":
    main()
