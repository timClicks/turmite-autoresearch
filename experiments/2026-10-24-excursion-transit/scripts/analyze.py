# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "polars"]
# ///
"""O1-O4 of experiments/2026-10-24-excursion-transit (definitions: README + NOTEBOOK 10:12 entry).

usage: analyze.py controls | cohort
Reads only committed results/*_dep.csv and *_strata.csv written by build.py.
`cohort` withholds the verdict table unless results/ctl_analysis.json says the rw control passed.
"""
import json, sys
from pathlib import Path

import numpy as np
import polars as pl

RES = Path(__file__).resolve().parents[1] / "results"
SEED = 2026102401
NBOOT = 2000
MIN_N = 30
H_EDGES = [4, 8, 16, 32, 64, 128]
COLS = ["stratum", "w", "h", "T", "cens", "L", "dx", "dy", "run", "q0", "q8", "q32"]


def load(name: str):
    d = pl.read_csv(RES / f"{name}_dep.csv")
    d = d.with_columns((pl.col("spec") + ":" + pl.col("band").cast(pl.Utf8)).alias("run"))
    return d


def arrays(d: pl.DataFrame) -> dict:
    return dict(
        stratum=d["stratum"].to_numpy(), w=d["w"].to_numpy().astype(float), h=d["maxdepth"].to_numpy().astype(float),
        T=d["base_t"].to_numpy().astype(float), cens=d["base_cens"].to_numpy(), L=d["L"].to_numpy(),
        dx=d["base_dx"].to_numpy().astype(float), dy=d["base_dy"].to_numpy().astype(float),
        run=d["run"].to_numpy(), q0=d["mean_t_r0"].to_numpy(), q8=d["mean_t_r8"].to_numpy(), q32=d["mean_t_r32"].to_numpy(),
    )


def cat(parts: list[dict]) -> dict:
    return {k: np.concatenate([p[k] for p in parts]) for k in COLS}


def wmedian(x, w):
    o = np.argsort(x)
    c = np.cumsum(w[o])
    return float(x[o][np.searchsorted(c, 0.5 * c[-1])])


def ls_slope(x, y):
    return float(np.polyfit(x, y, 1)[0]) if len(x) >= 2 else float("nan")


def stats(a: dict, normalise: bool = False, fac: float = 0.5, edges=None) -> dict:
    edges = H_EDGES if edges is None else edges
    w = a["w"].copy()
    if normalise:  # post hoc sensitivity: every run counts once
        _, inv = np.unique(a["run"], return_inverse=True)
        w = w / np.bincount(inv, weights=w)[inv]
    inr = (a["cens"] == 0) & (a["h"] >= 4) & (a["h"] <= a["L"] * fac)
    lh, lt = np.log2(np.maximum(a["h"], 1)), np.log2(np.maximum(a["T"], 1))
    xs, ys, nb = [], [], []
    for lo, hi in zip(edges[:-1], edges[1:]):
        m = inr & (a["h"] >= lo) & (a["h"] < hi)
        if m.sum() >= MIN_N:
            xs.append(np.average(lh[m], weights=w[m]))
            ys.append(np.average(lt[m], weights=w[m]))
            nb.append(int(m.sum()))
    nu = ls_slope(xs, ys)
    sx, sy = [], []
    for h0 in edges[:-1]:
        ok = a["L"] * fac >= h0
        hit = ok & (a["h"] >= h0)
        if hit.sum() >= MIN_N and w[ok].sum() > 0:
            sx.append(np.log2(h0))
            sy.append(np.log2(w[hit].sum() / w[ok].sum()))
    theta = -ls_slope(sx, sy)
    m3 = inr & (a["stratum"] == 3)
    rho = wmedian((np.abs(a["dx"]) + np.abs(a["dy"]))[m3] / a["h"][m3], w[m3]) if m3.sum() >= MIN_N else float("nan")
    base = float((w * a["T"]).sum())
    out = dict(nu=nu, theta_h=theta, nu_minus_theta=nu - theta, rho=rho, n_bins=len(xs), bin_counts=nb, n_surv_pts=len(sx), n_stratum3_in_range=int(m3.sum()))
    for r in ("q0", "q8", "q32"):
        out[f"Q{r[1:]}"] = float((w * a[r]).sum() / base) if base > 0 else float("nan")
    return out


def boot(parts: dict[str, dict], cluster: str, normalise: bool = False):
    rng = np.random.default_rng(SEED)
    keys = sorted(parts)
    reps = []
    for _ in range(NBOOT):
        if cluster == "family":
            pick = [parts[keys[i]] for i in rng.integers(0, len(keys), len(keys))]
            reps.append(stats(cat(pick), normalise))
        else:  # departure-level, within (run, stratum): keeps N_s/n_s
            a = cat([parts[k] for k in keys])
            idx = np.arange(len(a["w"]))
            cell = {}
            for i, key in enumerate(zip(a["run"], a["stratum"])):
                cell.setdefault(key, []).append(i)
            sel = np.concatenate([rng.choice(v, len(v)) for v in cell.values()])
            reps.append(stats({k: v[sel] for k, v in a.items()}, normalise))
    return reps


def ci(reps: list[dict], key: str):
    v = np.array([r[key] for r in reps], float)
    v = v[np.isfinite(v)]
    return [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5)), int(len(v))] if len(v) else [float("nan")] * 2 + [0]


def within(c, lo, hi):
    return bool(np.isfinite(c[0]) and c[0] >= lo and c[1] <= hi)


def diagnostics(name: str, d: pl.DataFrame) -> dict:
    s = pl.read_csv(RES / f"{name}_strata.csv")
    s3 = s.filter(pl.col("stratum") == 3)
    miss = s.filter((pl.col("N") > 0) & (pl.col("n") == 0))
    c3 = d.filter(pl.col("stratum") == 3)
    wc = float((c3["w"] * c3["base_cens"]).sum() / c3["w"].sum()) if c3.height else float("nan")
    return dict(
        runs=int(d["run"].n_unique()), departures=d.height,
        strata_with_population_but_no_sample=miss.height, missing_population=int(miss["N"].sum()) if miss.height else 0,
        stratum3_hist_mass=int(s3["N"].sum()), stratum3_hist_mass_ge_2pow22=int(s3["n_ge_cap"].sum()),
        stratum3_share_ge_2pow22=float(s3["n_ge_cap"].sum() / max(s3["N"].sum(), 1)),
        runs_with_stratum3_n_lt_48=int(s3.filter(pl.col("n") < 48).height), runs_with_stratum3_total=s3.height,
        stratum3_weighted_censored_share=wc,
    )


def controls() -> None:
    out = {}
    rw = load("ctl_rw")
    ident = {}
    for r in (0, 8, 32):
        ident[f"r{r}"] = int(((rw[f"min_t_r{r}"] != rw["base_t"]) | (rw[f"max_t_r{r}"] != rw["base_t"])).sum())
    out["rw_identity_violations_by_r"] = ident
    out["rw_diagnostics"] = diagnostics("ctl_rw", rw)
    a = arrays(rw)
    out["rw_point"] = stats(a)
    parts = {"rw": a}
    reps = boot(parts, "departure")
    out["rw_ci"] = {k: ci(reps, k) for k in ("nu", "theta_h", "rho", "Q0", "Q8", "Q32")}
    half = (out["rw_ci"]["nu"][1] - out["rw_ci"]["nu"][0]) / 2
    nu_ok = within(out["rw_ci"]["nu"], 1.7, 2.3)
    out["rw_nu_halfwidth"] = half
    out["rw_pass"] = bool(sum(ident.values()) == 0 and nu_ok)
    out["rw_status"] = "PASS" if out["rw_pass"] else ("INSUFFICIENT (half-width >= 0.3 or nan)" if not np.isfinite(half) or half >= 0.3 else "FAIL")
    ro = load("ctl_rotor")
    ao = arrays(ro)
    out["rotor_diagnostics"] = diagnostics("ctl_rotor", ro)
    out["rotor_point_no_prediction"] = stats(ao)
    (RES / "ctl_analysis.json").write_text(json.dumps(out, indent=1, default=float))
    print(json.dumps({k: out[k] for k in ("rw_identity_violations_by_r", "rw_point", "rw_ci", "rw_nu_halfwidth", "rw_status", "rw_diagnostics", "rotor_point_no_prediction")}, indent=1, default=float))


def cohort() -> None:
    ctl = json.loads((RES / "ctl_analysis.json").read_text())
    cal = json.loads((RES / "calibration_all.json").read_text())
    # README "Amendment 1": rw identity + C-A weighted + C-B (i) and (ii); the original rw-nu gate is not evaluable
    gate = bool(sum(ctl["rw_identity_violations_by_r"].values()) == 0 and cal["C_A_weighted_pass"]
                and cal["C_B_i_truth_in_1.6_2.4"] and cal["C_B_ii_weighted_bias_le_0.2"])
    d = load("dev")
    out = dict(diagnostics=diagnostics("dev", d), gate_amendment1_met=gate, rw_nu_control=ctl["rw_status"], seed=SEED, nboot=NBOOT)
    fams = {f: arrays(d.filter(pl.col("family") == f)) for f in sorted(d["family"].unique())}
    out["n_families"] = len(fams)
    def block(label, dd, norm=False, cluster="family"):
        parts = {f: arrays(dd.filter(pl.col("family") == f)) for f in sorted(dd["family"].unique())}
        a = cat(list(parts.values()))
        reps = boot(parts, cluster, norm)
        return dict(point=stats(a, norm), ci={k: ci(reps, k) for k in ("nu", "theta_h", "nu_minus_theta", "rho", "Q0", "Q8", "Q32")})
    out["pooled"] = block("pooled", d)
    out["band0"] = block("band0", d.filter(pl.col("band") == 0))
    out["band1"] = block("band1", d.filter(pl.col("band") == 1))
    out["posthoc_run_normalised"] = block("norm", d, norm=True)
    p = out["pooled"]["ci"]
    nu, q0, rho = p["nu"], p["Q0"], p["rho"]
    verdict = {
        "H-D": bool(within(nu, 1.7, 2.3) and within(q0, 0.7, 1.4)),
        "H-B": bool(within(nu, 0.8, 1.3) and np.isfinite(q0[1]) and q0[1] <= 0.6),
        "H-R": bool(np.isfinite(rho[0]) and rho[0] >= 5),
        "H-R_excluded": bool(np.isfinite(rho[1]) and rho[1] <= 3),
        "identity_check_nu_minus_theta_within_0.3_of_1": bool(abs(out["pooled"]["point"]["nu_minus_theta"] - 1) <= 0.3),
        # named mixed cases of the registered table
        "named_diffusive_depth_but_needs_ordered_structure": bool(within(nu, 1.7, 2.3) and np.isfinite(q0[1]) and q0[1] <= 0.6),
        "named_intermediate_nu_1.3_1.7": bool(within(nu, 1.3, 1.7)),
    }
    out["verdict"] = verdict if gate else "WITHHELD: Amendment 1 gate not met"
    (RES / "dev_analysis.json").write_text(json.dumps(out, indent=1, default=float))
    print(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    {"controls": controls, "cohort": cohort}[sys.argv[1]]()
