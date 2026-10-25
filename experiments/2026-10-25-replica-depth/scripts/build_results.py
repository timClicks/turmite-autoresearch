"""Verify full legacy bytes; reduce raw sidecars to committed sufficient statistics."""
import json
import subprocess
import numpy as np
import polars as pl
from common import ROOT,EXP,RES,sha,save,summary,contrast,fit
from run import note

CONDITIONS=["base","r0","r8","r32","srw"]

def serial(s):return {k:np.asarray(v).tolist() for k,v in s.items()}

def main():
    assert json.loads((RES/"calibration.json").read_text())["pass"]
    raw=EXP/"scratch/cohort";old=ROOT/"experiments/2026-10-21-boundary-return-map/scratch/confirm"
    inputs={};deps=[];metrics=[];hists=[]
    for spec in (RES/"dev_specs.txt").read_text().splitlines():
        name=spec.replace("@","_")
        assert (raw/f"{name}.done").exists()
        for kind in ["dep","hist"]:
            a=old/f"{name}.{kind}.csv";b=raw/a.name
            subprocess.run(["cmp",str(a),str(b)],check=True)
        p=old/f"{name}.rep.csv";lines=p.read_bytes().splitlines(keepends=True)
        selected=lines[:1]+[x for x in lines[1:] if int(x.split(b",")[3]) in [0,8,32]]
        assert b"".join(selected)==(raw/p.name).read_bytes(),p.name
        for kind,acc in [("dep",deps),("metrics",metrics),("hist",hists)]:
            p=raw/f"{name}.{kind}.csv";inputs[p.name]=sha(p);acc.append(pl.read_csv(p))
        inputs[f"{name}.rep.csv"]=sha(raw/f"{name}.rep.csv")
    d=pl.concat(deps).sort("spec","band","dep").with_row_index("id")
    hist=pl.concat(hists).with_columns(pl.when(pl.col("bucket")<=2).then(0).when(pl.col("bucket")<=5).then(1).when(pl.col("bucket")<=9).then(2).otherwise(3).alias("stratum"))
    N=hist.group_by("spec","band","stratum").agg(pl.col("n").sum().alias("N"))
    counts=d.group_by("spec","band","stratum").agg(pl.len().alias("ns"))
    strata=N.join(counts,on=["spec","band","stratum"],how="left").with_columns(pl.col("ns").fill_null(0))
    d=d.join(strata,on=["spec","band","stratum"]).with_columns((pl.col("N")/pl.col("ns")).alias("w"),(pl.col("area")/pl.col("perim")).alias("L"),pl.col("spec").str.split("@").list.first().alias("rule"))
    d=d.with_columns(pl.col("rule").str.slice(0,6).alias("family"))
    m=pl.concat(metrics).join(d.select("spec","band","dep","id","w","L","rule","family"),on=["spec","band","dep"],how="left")
    assert d["live_ok"].min()==1,"Live replay mismatch"
    assert m["id"].null_count()==0,"Unknown departure in sidecar"
    assert set(m["condition"].unique())==set(CONDITIONS)
    sizes=m.group_by("id","condition").agg(pl.len().alias("n"),pl.col("rep").n_unique().alias("unique"),pl.col("rep").min().alias("lo"),pl.col("rep").max().alias("hi"))
    assert sizes.height==d.height*5
    for row in sizes.iter_rows(named=True):
        expected=1 if row["condition"]=="base" else 8
        assert (row["n"],row["unique"],row["lo"],row["hi"])==(expected,expected,0,expected-1),row
    m=m.with_columns(pl.when(pl.col("condition")=="base").then(pl.col("w")).otherwise(pl.col("w")/8).alias("w"))
    assert m.filter(pl.col("condition")=="base").height==d.height
    base=m.filter(pl.col("condition")=="base").join(d.select("id","base_t","maxdepth"),on="id",suffix="_old")
    assert base.filter((pl.col("t")!=pl.col("base_t"))|(pl.col("maxdepth")!=pl.col("maxdepth_old"))).height==0
    def arr(df):return {k:df[v].to_numpy() for k,v in {"h":"maxdepth","t":"t","w":"w","L":"L","cens":"cens","id":"id"}.items()}
    blocks={}
    for fac,minimum,label in [(2,4,"primary"),(1,4,"h_le_L"),(2,8,"h_ge_8")]:
        blocks[label]={}
        for fam in sorted(m["family"].unique()):
            blocks[label][fam]={}
            for band in [0,1]:
                blocks[label][fam][str(band)]={}
                for condition in CONDITIONS:
                    df=m.filter((pl.col("family")==fam)&(pl.col("band")==band)&(pl.col("condition")==condition))
                    blocks[label][fam][str(band)][condition]=serial(summary(arr(df),fac,minimum))
    rules=[]
    for rule in sorted(m["rule"].unique()):
        row={"rule":rule,"family":rule[:6],"fits":{}}
        for band in [0,1]:
            for seed in ["pooled","202610208001","202610208002"]:
                df=m.filter((pl.col("rule")==rule)&(pl.col("band")==band))
                if seed!="pooled":df=df.filter(pl.col("spec").str.ends_with(seed))
                sums={c:summary(arr(df.filter(pl.col("condition")==c))) for c in CONDITIONS}
                row["fits"][f"band{band}_{seed}"]=contrast(sums["base"],sums["r0"],min_n=5)
        rules.append(row)
    miss=strata.filter((pl.col("N")>0)&(pl.col("ns")==0))
    assert not miss.height,f"Missing population strata; stop inference: {miss}"
    diagnostics={"departures":d.height,"rules":d["rule"].n_unique(),"families":d["family"].n_unique(),"specs":d["spec"].n_unique(),
                 "all_live_ok":bool(d["live_ok"].min()==1),"missing_strata":miss.to_dicts(),
                 "hist_departures":int(hist["n"].sum()),"hist_departures_T_ge_cap":int(hist.filter(pl.col("bucket")>=21)["n"].sum()),
                 "cap_note":"bucket>=21 means T>=2^20, not exact overflow count; missing time not bounded",
                 "time_share_order":["h<4","4<=h<=L/2","L/2<h<=L","L<h<=2L","h>2L","h>=512","censored"],
                 "cap":1048576,"K":16,"gap":64,"reps":8,"full_legacy_cmp":True}
    save("sufficient_stats.json",{"blocks":blocks,"diagnostics":diagnostics,"inputs_sha256":inputs})
    save("per_rule.json",{"rules":rules})
    note("observation","Verified every cohort dep/hist byte and selected legacy rep byte against old run; reduced metrics to sufficient_stats.json and per_rule.json. Diagnostics and hashes committed before notebook use; inferential analysis pending.")
    print(json.dumps(diagnostics,indent=2))

if __name__=="__main__":main()
