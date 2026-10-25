"""Family-paired inference from small sufficient statistics only."""
import json
import numpy as np
from common import RES,sha,total,resampled,contrast,theta,interval,decision,save
from run import note
from build_results import CONDITIONS

def decode(d):return {k:np.asarray(v) for k,v in d.items()}

def block(families,bands,disc,seed=2026102502):
    parts=[{c:total([decode(families[f][b][c]) for b in bands]) for c in CONDITIONS} for f in sorted(families)]
    point={c:total([p[c] for p in parts]) for c in CONDITIONS}
    means={c:float(point[c]["time"]/point[c]["weight"]) for c in CONDITIONS}
    pooled_disc=total(disc)
    out={"mean_restricted_T":means,"contrasts":{},"theta":{c:theta(point[c]) for c in CONDITIONS},
         "ant_srw_mean_ratio":means["base"]/means["srw"],"ant_disc_theta_gap":theta(point["base"])-theta(pooled_disc),
         "ant_srw_theta_gap":theta(point["base"])-theta(point["srw"]),"disc_theta":theta(pooled_disc),
         "diagnostics":{c:{"bins":point[c]["bins"].tolist(),"time_shares":(point[c]["shares"]/point[c]["time"]).tolist(),
                           "censored_weight_share":float(point[c]["cap_weight"]/point[c]["weight"])} for c in CONDITIONS}}
    draws={c:{"delta_nu":[],"c_ratio":[],"base_nu":[],"other_nu":[]} for c in CONDITIONS[1:]}
    th={c:[] for c in CONDITIONS};ratios=[];gaps=[];samegaps=[]
    rng=np.random.default_rng(seed)
    for _ in range(2000):
        chosen=rng.integers(len(parts),size=len(parts))
        ss={c:resampled([p[c] for p in parts],chosen) for c in CONDITIONS}
        for c in CONDITIONS[1:]:
            v=contrast(ss["base"],ss[c])
            for k in draws[c]:draws[c][k].append(v[k])
        for c in CONDITIONS:th[c].append(theta(ss[c]))
        ds=resampled(disc,rng.integers(len(disc),size=len(disc)))
        gaps.append(theta(ss["base"])-theta(ds));samegaps.append(theta(ss["base"])-theta(ss["srw"]))
        ratios.append(float(ss["base"]["time"]/ss["base"]["weight"]/(ss["srw"]["time"]/ss["srw"]["weight"])))
    for c in CONDITIONS[1:]:
        v=contrast(point["base"],point[c]);ci={k:interval(x) for k,x in draws[c].items()}
        mask=np.array(v["bins"],dtype=int)
        supporting=sum(bool(p["base"]["bins"][mask,0].sum()>0 and p[c]["bins"][mask,0].sum()>0) for p in parts)
        support_ok=supporting>=8 and np.isfinite(v["delta_nu"]) and np.isfinite(v["c_ratio"])
        verdict=decision(ci["delta_nu"],ci["c_ratio"]) if support_ok else "unresolved: point/family support"
        out["contrasts"][c]={"point":v,"ci":ci,"supporting_families":supporting,"conditional_verdict":verdict,
                             "covers_observed_time_budget":bool(min(v["base_time_coverage"],v["other_time_coverage"])>=.9)}
    out["theta_ci"]={c:interval(v) for c,v in th.items()}
    out["ant_srw_mean_ratio_ci"]=interval(ratios);out["ant_disc_theta_gap_ci"]=interval(gaps);out["ant_srw_theta_gap_ci"]=interval(samegaps)
    lo,hi,_=out["ant_srw_mean_ratio_ci"]
    out["mean_verdict"]="ant slowdown" if lo>=1.25 else "ant speedup" if hi<=.8 else "practical similarity" if lo>=.8 and hi<=1.25 else "unresolved"
    return out

def main():
    source=json.loads((RES/"sufficient_stats.json").read_text())
    disc=[decode(s) for s in json.loads((RES/"disc_batches.json").read_text())["batches"]]
    out={"seed":2026102502,"nboot":2000,"blocks":{},"confounds":["deterministic first-K selection","unsampled overflow time unbounded","complete-case depth fits","finite depth range","12 development families only","conditional geometric time is not causal fixed-depth time"]}
    out["inputs_sha256"]={name:sha(RES/name) for name in ["sufficient_stats.json","disc_batches.json","per_rule.json","calibration.json"]}
    for label,fams in source["blocks"].items():
        for band,bands in [("pooled",["0","1"]),("band0",["0"]),("band1",["1"])]:
            if label!="primary" and band!="pooled":continue
            out["blocks"][f"{label}_{band}"]=block(fams,bands,disc)
            if label!="primary":
                for key in ["ant_disc_theta_gap","ant_disc_theta_gap_ci","disc_theta"]:
                    del out["blocks"][f"{label}_{band}"][key]
    rules=json.loads((RES/"per_rule.json").read_text())["rules"]
    measurable=[r["rule"] for r in rules if np.isfinite(r["fits"]["band0_pooled"]["c_ratio"])]
    pairs=[]
    bandpairs=[]
    for r in rules:
        a=r["fits"]["band0_202610208001"]["c_ratio"];b=r["fits"]["band0_202610208002"]["c_ratio"]
        if np.isfinite(a) and np.isfinite(b):pairs.append([a,b])
        early=r["fits"]["band0_pooled"]["c_ratio"];late=r["fits"]["band1_pooled"]["c_ratio"]
        if np.isfinite(early) and np.isfinite(late):bandpairs.append([early,late])
    out["stage2"]={"measurable_early_rules":measurable,"n":len(measurable),"seed_pairs_supported":len(pairs),
                   "seed_pair_log2_abs_difference_median":float(np.median(np.abs(np.log2(np.array(pairs)[:,0]/np.array(pairs)[:,1])))) if pairs else None,
                   "band_pairs_supported":len(bandpairs),
                   "band_pair_log2_abs_difference_median":float(np.median(np.abs(np.log2(np.array(bandpairs)[:,0]/np.array(bandpairs)[:,1])))) if bandpairs else None,
                   "eligible":bool(len(measurable)>=24 and out["blocks"]["primary_pooled"]["contrasts"]["r0"]["conditional_verdict"] in ["amplitude shortening","exponent change"])}
    out["sensitivity_verdict_changed"]=len({out["blocks"][f"{x}_pooled"]["contrasts"]["r0"]["conditional_verdict"] for x in ["primary","h_le_L","h_ge_8"]})>1
    save("analysis.json",out)
    note("observation","Ran registered family bootstrap and per-rule support analysis; results/analysis.json records outcomes, interval valid counts, sensitivity and Stage2 gate. No fresh-seed data used.")
    print(json.dumps({"primary":out["blocks"]["primary_pooled"]["contrasts"]["r0"],"stage2":out["stage2"]},indent=2))

if __name__=="__main__":main()
