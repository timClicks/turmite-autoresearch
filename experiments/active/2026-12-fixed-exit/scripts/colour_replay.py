"""Post hoc accounting of loss gains while the ant is inside its snapshot."""
import hashlib
import numpy as np
import polars as pl
from colours import P, WORDS, PATCH, panel, features, fit, save


def replay(first, lag, *cells):
    # Incoming direction is up, with the centre one step past departure.
    target = (3 if first else 1, 3)
    field = [v % 16 for v in cells]
    x, y, dx, dy = 2, 2, 0, -1
    for t in range(2, 65):
        i = y*5+x
        turn = WORDS[0][field[i]]
        if t <= 3:
            assert turn == "LR"[t-2]
        field[i] = (field[i]+1) % 12
        dx, dy = (-dy,dx) if turn=="R" else (dy,-dx)
        x, y = x+dx, y+dy
        if (x,y)==target:
            assert lag == t
            return "hit"
        assert lag > t
        if not (0 <= x < 5 and 0 <= y < 5):
            return "exit"
    return "pending"


def main():
    word = WORDS[0]
    train, test = [panel(stage,word)[0].filter(pl.col("band")==1) for stage in ("train","test")]
    x, z = features(train,word), features(test,word)
    result = np.array([replay(*row) for row in test.select("first","lag",*PATCH).iter_rows()])
    lag, seed = test["lag"].to_numpy(), test["seed"].to_numpy()
    manifest = pl.read_csv(P/"results/colour_manifest.csv")
    ref = pl.read_csv(P/"results/colour_scores.csv").filter(
        (pl.col("rule")==word)&(pl.col("band")==1)&(pl.col("group")=="all"))
    rows = []
    for h in (16,20):
        losses = {}
        for key in "BC":
            model = fit(x[key],(train["lag"].to_numpy()>2**h).astype(int),key)
            digest = hashlib.sha256(model.predict_proba(x[key])[:,1].astype("<f8").tobytes()).hexdigest()
            assert digest == manifest.filter(
                (pl.col("rule")==word)&(pl.col("band")==1)&(pl.col("power")==h)&
                (pl.col("model")==key))["digest"].item()
            losses[key] = ((lag>2**h).astype(int)-model.predict_proba(z[key])[:,1])**2
        gain = losses["B"]-losses["C"]
        for s in np.unique(seed):
            m = seed==s
            r = ref.filter((pl.col("seed")==s)&(pl.col("power")==h)).row(0,named=True)
            assert r["n"]==m.sum()
            for key in losses:
                assert abs(losses[key][m].mean()-r[key])<1e-12
            row = dict(seed=int(s),power=h,n=int(m.sum()),gain=gain[m].mean())
            for name, subset in [("hit",result=="hit"),("exit",result=="exit"),
                                 ("pending",result=="pending"),("quick",lag<=64),("later",lag>64)]:
                row[name] = int((m&subset).sum())
                row["gain_"+name] = gain[m&subset].sum()/m.sum()
            rows.append(row)
    save("replay",rows)
    for frame in pl.DataFrame(rows).partition_by("power",maintain_order=True):
        print(frame["power"][0],frame.height,frame["n"].sum())
        for k in ("hit","exit","pending","quick","later"):
            v = frame["gain_"+k]
            print(k,frame[k].sum(),v.mean(),v.std(),v.mean()/frame["gain"].mean())


if __name__=="__main__":
    main()
