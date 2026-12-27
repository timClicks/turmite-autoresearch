"""Separate the next landing, inner neighbours and outer ring."""
from colours import WORDS, SURROUND, PATCH, panel, features, fit, brier, save, np, hashlib, sys

NEAR = [6,7,8,13,16,17,18]
GROUPS = {"landing":[6], "inner":NEAR, "ring":[i for i in SURROUND if i not in NEAR]}


def sample(stage):
    data, _ = panel(stage, WORDS[0])
    t = data.filter(data["band"]==1)
    base = features(t,WORDS[0])["B"]
    colours = t.select(PATCH).to_numpy()%16
    x = {k:np.column_stack([base,colours[:,cols]]) for k,cols in GROUPS.items()}
    return t,x


def main():
    t, x = sample("train")
    models, checks = {}, []
    for h in (16,20):
        y = (t["lag"].to_numpy()>2**h).astype(int)
        for k, v in x.items():
            model = fit(v,y,"C")
            models[h,k] = model
            p = model.predict_proba(v)[:,1]
            checks.append(dict(power=h,group=k,digest=hashlib.sha256(p.astype("<f8").tobytes()).hexdigest()))
    save("local_manifest",checks)
    if sys.argv[1]=="train":
        return
    assert sys.argv[1]=="test"
    t,x = sample("test")
    seeds = t["seed"].to_numpy()
    scores = []
    for h in (16,20):
        y = (t["lag"].to_numpy()>2**h).astype(int)
        p = {k:models[h,k].predict_proba(v)[:,1] for k,v in x.items()}
        for seed in np.unique(seeds):
            m = seeds==seed
            scores.append(dict(seed=int(seed),power=h,n=int(m.sum()),
                               **{k:brier(y[m],z[m]) for k,z in p.items()}))
        print(h, {k:np.mean([r[k] for r in scores if r["power"]==h and r["n"]>=100]) for k in p})
    save("local",scores)


if __name__=="__main__":
    main()
