"""Does the first outside tile explain the pre-L colour forecast?"""
import hashlib
import sys
import numpy as np
import polars as pl
from colours import P, WORDS, PATCH, panel, features, fit, check, save

DIR = [(0,-1), (1,0), (0,1), (-1,0)]


def replay(word, first, *cells):
    # No return information or true path enters this computation.
    field = [v % 16 for v in cells]
    x = y = h = 0
    for t in range(2,65):
        j = 12 + x + 5*y
        turn = word[field[j]]
        field[j] = (field[j]+1) % len(word)
        h = (h + (1 if turn=="R" else -1)) % 4
        x, y = x+DIR[h][0], y+DIR[h][1]
        if max(abs(x),abs(y)) == 3 or (x,y)==(2*first-1,1):
            break
    return t, x, y, h


def derive(t, word):
    r = np.array([replay(word,*row) for row in t.select("first",*PATCH).iter_rows()])
    if "stop" in t.columns:
        np.testing.assert_array_equal(r,t.select("stop","u","v","h").to_numpy())
    stop, u, v, h = r.T
    out = np.maximum(abs(u),abs(v)) == 3
    hit = (u==2*t["first"].to_numpy()-1) & (v==1)
    lag = t["lag"].to_numpy()
    assert np.all(np.where(hit,lag==stop,lag>stop))
    assert np.all(out | hit | (stop==64))
    assert np.all(np.array(DIR)[h[out]] == np.trunc(np.column_stack([u[out],v[out]])/3))
    return t.with_columns(**dict(zip(["stop","u","v","h"],r.T)),
                          out=out, hit=hit, w64=lag>64, w16=lag>2**16, w20=lag>2**20)


def traced(word, validation=False):
    root = P/"scratch/colours"/("exit-check" if validation else "exit-fresh")
    frames, runs = [], []
    start = 202612280401 if validation else 202612290101
    for seed in range(start,start+16):
        stem = root/f"{word}_{seed}"
        w,s,status,steps,area = stem.with_suffix(".done").read_text().strip().split(",")
        assert w==word and int(s)==seed
        run = dict(rule=word,seed=seed,status=status,steps=int(steps),area=int(area))
        runs.append(run)
        if status != "done":
            continue
        z = derive(pl.read_csv(stem.with_suffix(".csv")).with_columns(pl.lit(seed).alias("seed")),word)
        exits = z.filter("out")
        run.update(n=z.height,hit=z["hit"].sum(),exit=exits.height,
                   pending=z.height-z["hit"].sum()-exits.height, surviving=exits["w64"].sum())
        frames.append(z)
    return pl.concat(frames), runs


def validate():
    check()
    z,runs = traced(WORDS[0],True)
    old = panel("test",WORDS[0])[0].filter(pl.col("band")==1).drop("band")
    assert z.select(old.columns).equals(old)
    ref = pl.read_csv(P/"results/colour_replay.csv").filter(pl.col("power")==20)
    cols = ["seed","n","hit","exit","pending"]
    assert ref.select(cols).sort("seed").equals(pl.DataFrame(runs).select(cols))
    print("Reference replay matched",ref.select(cols[1:]).sum().row(0),flush=True)


def design(t, word):
    x = features(t,word)
    tile = 7*(t["v"].to_numpy()+3)+t["u"].to_numpy()+3
    return dict(B=x["B"], C=x["C"], H=np.column_stack([x["B"],t["h"]]),
                E=np.column_stack([x["B"],tile]), CE=np.column_stack([x["C"],tile]),
                D=np.column_stack([x["B"],t["stop"]]),
                ED=np.column_stack([x["B"],tile,t["stop"]]))


def cohorts(t,word):
    yield "original", t, ["B","C"]
    exits = t.filter("out")
    yield "exit", exits, ["B","C","H","E","CE","D","ED"]
    if word==WORDS[0]:
        yield "survive", exits.filter("w64"), ["B","C","E","CE"]


def train():
    old = pl.read_csv(P/"results/colour_manifest.csv").filter(pl.col("band")==1)
    models, rows = {}, []
    for word in WORDS:
        t = derive(panel("train",word)[0].filter(pl.col("band")==1),word)
        for group,z,keys in cohorts(t,word):
            x = design(z,word)
            for power in (16,20):
                y = z[f"w{power}"].to_numpy().astype(int)
                assert min(y.sum(),len(y)-y.sum())>=100
                for k in keys:
                    model = fit(x[k],y,"C",numeric_last=k in ("D","ED"))
                    prediction = model.predict_proba(x[k])[:,1]
                    digest = hashlib.sha256(prediction.astype("<f8").tobytes()).hexdigest()
                    if group=="original":
                        assert digest==old.filter((pl.col("rule")==word)&(pl.col("power")==power)&
                                                  (pl.col("model")==k))["digest"].item()
                    models[word,group,power,k] = model
                    rows.append(dict(rule=word,group=group,power=power,model=k,n=len(y),
                                     late=int(y.sum()),digest=digest))
                print(word,group,power,len(y),y.sum(),flush=True)
    save("exit_manifest",rows)
    return models

def score(models):
    runs, rows, tiles = [], [], []
    for word in WORDS:
        t, meta = traced(word)
        runs.extend(meta)
        tab = (t.filter("out").group_by("seed","first","u","v","h")
               .agg(pl.len().alias("n"), pl.col("w64","w16","w20").sum())
               .sort("seed","first","u","v","h"))
        tiles.extend([dict(rule=word,**row) for row in tab.to_dicts()])
        for group,z,keys in cohorts(t,word):
            if group=="original":
                continue
            x = design(z,word)
            seeds = z["seed"].to_numpy()
            for power in (16,20):
                y = z[f"w{power}"].to_numpy().astype(int)
                losses = {}
                for k in keys:
                    m = models[word,group,power,k]
                    losses[k] = (y-m.predict_proba(x[k])[:,1])**2
                if group=="exit":
                    for k in ("B","C"):
                        m = models[word,"original",power,k]
                        losses[k+"0"] = (y-m.predict_proba(x[k])[:,1])**2
                for seed in np.unique(seeds):
                    mask = seeds==seed
                    rows.append(dict(rule=word,group=group,power=power,seed=int(seed),
                                     n=int(mask.sum()),late=int(y[mask].sum()),
                                     **{k:v[mask].mean() for k,v in losses.items()}))
    save("exit_runs",runs)
    save("exit_tiles",tiles)
    save("exit_scores",rows)


def report():
    runs, scores, tiles = [pl.read_csv(P/f"results/colour_exit_{name}.csv")
                           for name in ("runs","scores","tiles")]
    for word in WORDS:
        run = runs.filter(pl.col("rule")==word)
        print(word, run["status"].value_counts().rows(), "n hit exit pending surviving",
              run.select("n","hit","exit","pending","surviving").sum().row(0))
        print("first,u,v,h,n,w64,w16,w20")
        for r in (tiles.filter(pl.col("rule")==word).group_by("first","u","v","h")
                  .agg(pl.col("n","w64","w16","w20").sum()).sort("first","u","v").rows()):
            print(*r)
    for (word,group,power),z in scores.partition_by(["rule","group","power"],as_dict=True).items():
        z = z.filter(pl.col("n")>=100)
        print(word,group,power,z.height,z["n"].sum(),z["late"].sum(),"min",z["n"].min())
        if z.height<12:
            print("unsupported")
            continue
        pairs = ["B-C","B-E","E-CE","C-CE"]
        if group=="exit":
            pairs.extend(["B0-C0","B-H","H-E","B-D","D-ED","E-ED"])
        g = (z["B"]-z["C"]).mean()
        print("B C E CE",z.select("B","C","E","CE").mean().row(0))
        for pair in pairs:
            a,b = pair.split("-")
            d = z[a]-z[b]
            print(pair, f"{d.mean():.8f} {d.std():.8f}", (d>0).sum(),
                  f"{d.mean()/g:.4f}" if g>0 else "NA")


if __name__=="__main__":
    mode, = sys.argv[1:]
    assert mode in ("train","test","report")
    if mode!="report":
        validate()
        if mode=="test":
            assert (P/"results/colour_exit_manifest.csv").exists()
        models = train()
        if mode=="test":
            score(models)
    if mode!="train":
        report()
