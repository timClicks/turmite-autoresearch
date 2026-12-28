"""Third-arrival forecasts fixed before testing the 401 panel."""
import hashlib
from pathlib import Path
import sys

import numpy as np
import polars as pl
from sklearn.ensemble import HistGradientBoostingClassifier

P = Path(__file__).resolve().parents[1]
WORDS = ["RLLLRRLRRRLR", "RLRLLLLLLRLR"]
PATCH = [f"p{j}" for j in range(25)]
SURROUND = [j for j in range(25) if j not in (11, 12)]
MODELS = "AVBTQC"


def save(name, data):
    dest = P / "results" / f"colour_{name}.csv"
    text = pl.DataFrame(data, infer_schema_length=None).write_csv()
    if dest.exists():
        assert dest.read_text() == text, f"{dest.name} differs"
    else:
        dest.write_bytes(text.encode())


def panel(stage, word):
    root = P / "scratch/colours" / stage
    blocks = [4] if stage == "test" else ([2, 3] if word == WORDS[0] else [2])
    frames, totals = [], []
    for block in blocks:
        old = None
        if stage == "train":
            name = "turn" if block == 2 else "suffix"
            old = pl.read_csv(P / "results" / f"{name}_test.csv")
        for j in range(1,17):
            seed = 202612280000 + block*100 + j
            stem = root / f"{word}_{seed}"
            meta = pl.read_csv(stem.with_suffix(".done"))
            assert meta.height == 4
            totals.extend(meta.to_dicts())
            if (meta["status"] != "done").any():
                assert stage == "test"
                continue
            if old is not None:
                for row in meta.iter_rows(named=True):
                    key = ("LLR","RLR")[row["first"]]
                    ref = old.filter((pl.col("rule")==word) & (pl.col("seed")==seed) &
                                     (pl.col("band")==row["band"])).row(0,named=True)
                    assert row["steps"] == ref["steps"] and row["final_area"] == ref["area"]
                    for k, col in [("n","n"),("w64","w64"),("w20","short"),("w23","long")]:
                        assert row[k] == ref[f"{key}_{col}"]
            frame = pl.read_csv(stem.with_suffix(".csv"))
            stride = 1 if word == WORDS[0] else 32
            for b in (0,1):
                expected = meta.filter(pl.col("band")==b)["n"].sum()
                assert frame.filter(pl.col("band")==b).height == (expected+stride-1)//stride
            frames.append(frame.with_columns(pl.lit(seed).alias("seed")))
    print(stage, word, len(frames), "complete", flush=True)
    return pl.concat(frames), totals


def features(t, word):
    context = t.select("first","area","end","age","inside").to_numpy()
    a = t.select(PATCH).to_numpy()
    mask, phase = a//16, a%16
    assert mask.max()<=1 and phase.max()<12
    turn = np.array([int(x=="R") for x in word])[phase]
    assert (turn[:,12]==0).all() and (turn[:,11]==1).all()
    outer = phase[:,SURROUND]
    hist = np.column_stack([(outer==c).sum(axis=1) for c in range(12)])
    v = np.column_stack([context,mask])
    base = np.column_stack([v,phase[:,[12,11]]])
    return {"A":context, "V":v, "B":base,
            "T":np.column_stack([base,turn[:,SURROUND]]),
            "C":np.column_stack([base,outer]),
            "Q":np.column_stack([base,hist])}


def fit(x,y,key, *, numeric_last=False):
    categorical = np.zeros(x.shape[1],dtype=bool)
    if key not in "AV":
        categorical[30:32] = True
    if key=="C":
        categorical[32:] = True
    if numeric_last:
        categorical[-1] = False
    return HistGradientBoostingClassifier(
        max_iter=80, learning_rate=.06, max_leaf_nodes=7,
        min_samples_leaf=50, l2_regularization=2, early_stopping=False,
        random_state=20261228, categorical_features=categorical
    ).fit(x,y)


def brier(y,p):
    return np.mean((y-p)**2)


def check():
    y = np.tile([0.,1.],500)
    assert brier(y,.5)==.25 and brier(y,.25+.5*y)==.0625
    x = np.zeros((len(y),55))
    x[:,32] = y
    assert brier(y,fit(x,y,"C").predict_proba(x)[:,1]) < .001
    assert brier(y,fit(x[:,:32],y,"B").predict_proba(x[:,:32])[:,1]) == .25
    print("Known predictions and planted outer-colour control passed",flush=True)

def train():
    manifest, counts, models = [], [], {}
    for word in WORDS:
        data, rows = panel("train", word)
        counts.extend(rows)
        for band in (0,1):
            t = data.filter(pl.col("band")==band)
            x = features(t,word)
            for power in (16,20):
                y = (t["lag"].to_numpy() > 2**power).astype(int)
                ok = min(y.sum(),len(y)-y.sum())>=100
                for k in MODELS:
                    digest = ""
                    if ok:
                        model = fit(x[k],y,k)
                        prediction = model.predict_proba(x[k])[:,1]
                        digest = hashlib.sha256(prediction.astype("<f8").tobytes()).hexdigest()
                        models[word,band,power,k] = model
                    manifest.append(dict(rule=word,band=band,power=power,model=k,n=len(y),
                                         late=int(y.sum()),digest=digest))
                print("training",word,band,power,len(y),y.sum(),"ok",ok,flush=True)
    save("train",counts)
    save("manifest",manifest)
    return models


def score(models):
    results, counts = [], []
    for word in WORDS:
        data, rows = panel("test",word)
        counts.extend(rows)
        for band in (0,1):
            t = data.filter(pl.col("band")==band)
            x = features(t,word)
            seeds = t["seed"].to_numpy()
            first = t["first"].to_numpy()
            for power in (16,20):
                if (word,band,power,"A") not in models:
                    continue
                y = (t["lag"].to_numpy() > 2**power).astype(int)
                pred = {k: models[word,band,power,k].predict_proba(x[k])[:,1] for k in MODELS}
                for seed in np.unique(seeds):
                    for label in ("all","LLR","RLR"):
                        mask = (seeds==seed)
                        if label != "all":
                            mask &= first==int(label=="RLR")
                        n = int(mask.sum())
                        if n<5:
                            continue
                        obs = y[mask]
                        row = dict(rule=word,band=band,power=power,seed=int(seed),group=label,n=n,late=int(obs.sum()))
                        for k in MODELS:
                            p = pred[k][mask]
                            row[k] = brier(obs,p)
                            if k in "BC":
                                order = np.argsort(p,kind="stable")
                                # Break ties by enrolment, with neither tail overlapping.
                                m = n//5
                                row[k+"_low"] = obs[order[:m]].mean()
                                row[k+"_high"] = obs[order[-m:]].mean()
                                row[k+"_mean"] = p.mean()
                        results.append(row)
    save("test",counts)
    save("scores",results)
    report(pl.DataFrame(results))


def report(data):
    for t in data.filter(pl.col("n")>=100).sort(["rule","band","power","group","seed"]).partition_by(
            ["rule","band","power","group"],maintain_order=True):
        rule,b,power,group = t.select("rule","band","power","group").row(0)
        print(rule,b,power,group,"starts",t.height,"n",t["n"].sum(),"late",t["late"].sum())
        if t.height<12:
            print("insufficient")
            continue
        print("always return, A V B T Q C",round((t["late"]/t["n"]).mean(),7),
              *(round(t[k].mean(),7) for k in MODELS))
        print("C low high",round(t["C_low"].mean(),6),round(t["C_high"].mean(),6))
        for pair in ("VB","BC","QC","TC"):
            d = t[pair[0]]-t[pair[1]]
            print(pair,round(d.mean(),8),round(d.std(),8),int((d>0).sum()))


if __name__=="__main__":
    stage = sys.argv[1]
    if stage=="report":
        report(pl.read_csv(P/"results/colour_scores.csv"))
    else:
        assert stage in ("check","train","test")
        check()
        if stage!="check":
            fitted = train()
            if stage=="test":
                score(fitted)
