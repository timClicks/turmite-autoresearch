"""Check a two-turn suffix on new patches with the original training panel."""
from statistics import mean, stdev
import sys

from turns import (OPEN, WORDS, count, read, check_replay, estimates, save,
                   score, check, fit)


def suffix_model(rows, model):
    predictions = {}
    for i in range(24):
        for flag in (False, True):
            cells = [r for r in rows if r["stratum"] == i and r["turns"] in OPEN
                     and r["turns"].endswith("LR") == flag]
            base = model[i, "LLR"][1]
            p = (sum(r["long"] for r in cells) + 100 * base) / (sum(r["n"] for r in cells) + 100)
            for t in OPEN:
                if t.endswith("LR") == flag:
                    predictions[i, t] = p
    return predictions


def analyze(rows, model, suffix):
    row = {k: rows[0][k] for k in ("rule", "seed", "band", "status", "steps", "area")}
    for t in OPEN + ("LLL","RRR"):
        sub = [r for r in rows if r["turns"] == t]
        for k in ("n","w64","short","long"):
            row[t+"_"+k] = sum(r[k] for r in sub)
        row[t+"_max"] = max((r["max_hit"] for r in sub), default=0)
    row.update(zip(["rate","baseline","miss","full"],score(rows, model)))
    denom = count(row, OPEN)
    if denom == 0:
        return row
    sums = dict(suffix=0., miss_lr=0., full_lr=0., miss_other=0., full_other=0.)
    for r in rows:
        t = r["turns"]
        if t not in OPEN:
            continue
        group = "_lr" if t.endswith("LR") else "_other"
        key = r["stratum"], t
        _, base, miss, full = model[key]
        for y, n in [(1,r["long"]),(0,r["n"]-r["long"])]:
            sums["suffix"] += n*(y-suffix[key])**2
            for label,p in [("miss",miss),("full",full)]:
                sums[label+group] += n*((y-base)**2-(y-p)**2)
    row.update({k:v/denom for k,v in sums.items()})
    for k in ("miss","full"):
        assert abs(row[k+"_lr"]+row[k+"_other"]-row["baseline"]+row[k]) < 1e-12
    return row


def describe(records):
    for word in WORDS:
        ok = {r["seed"] for r in records if r["rule"] == word}
        ok -= {r["seed"] for r in records if r["rule"] == word and
               (r["status"] != "done" or count(r,OPEN)<1000)}
        for band in range(2):
            a = [r for r in records if r["rule"] == word and r["seed"] in ok and r["band"] == band]
            print(word, band, len(a))
            if len(a)<12:
                continue
            for t in OPEN:
                b = [r for r in a if r[t+"_n"]>=100]
                v = [r[t+"_long"]/r[t+"_n"] for r in b]
                print(t, sum(r[t+"_n"] for r in a), min(r[t+"_n"] for r in a),
                      sum(r[t+"_long"] for r in a), max(r[t+"_max"] for r in a), len(b),
                      (mean(v), stdev(v), mean(r[t+"_short"]/r[t+"_n"] for r in b)) if len(v)>=12 else "sparse")
            for k in ["miss","full","suffix","miss_lr","full_lr","miss_other","full_other"]:
                v = [r[k] if "_" in k else r["baseline"]-r[k] for r in a]
                print(k, mean(v), stdev(v),sum(x>0 for x in v))
            gain = mean(r["baseline"]-r["full"] for r in a)
            if gain>0:
                print("fraction",mean(r["baseline"]-r["suffix"] for r in a)/gain)


if __name__ == "__main__":
    check()
    toy = [dict(rule="toy",seed=1,band=0,status="done",steps=100,area=10,
                n=100,long=y,short=y,w64=y,turns=t,stratum=0,max_hit=0)
           for t,y in [("RLR",0),("LRR",100)]]
    result = analyze(toy, fit(toy), suffix_model(toy, fit(toy)))
    assert result["suffix"] == .0625 and result["full_lr"] == .09375
    train = read("train")
    check_replay(train)
    models = estimates(train)
    predictions = {}
    weights = []
    for (w,b),model in models.items():
        rows = [r for (word,_,band), group in train.items() if (word,band)==(w,b) for r in group]
        table = suffix_model(rows,model)
        predictions[w,b] = table
        for (i,t),p in table.items():
            if t in ("LLR","RRL"):
                weights.append(dict(rule=w,band=b,stratum=i,lr=int(t=="LLR"),p=p))
    save("suffix_weights",weights)
    if sys.argv[1]=="suffix":
        results = [analyze(rows,models[w,b],predictions[w,b]) for (w,_,b),rows in read("suffix").items()]
        save("suffix_test",results)
        describe(results)
    else:
        assert sys.argv[1]=="train"

