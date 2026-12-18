# /// script
# requires-python = ">=3.10"
# dependencies = ["nbformat", "nbclient", "ipykernel", "numpy", "polars"]
# ///
"""Build and execute notebook.ipynb (reads only committed results/). usage: build_notebook.py"""
from pathlib import Path

import nbformat as nbf
from nbclient import NotebookClient

EXP = Path(__file__).resolve().parents[1]

md = nbf.v4.new_markdown_cell
code = nbf.v4.new_code_cell

cells = [
    md("""# What carries the interior time budget of the blob-regime ants?

*For a colleague who has not seen the work.* In the blob regime the boundary-access constant kappa is stable and
the mean interior return time E[T] tracks the boundary scale L = A/P. That is accounting (any near-uniform walker gives
it), so it cannot say what *kind of motion* makes up the long interior excursions. This notebook reports a Stage-1
discrimination test on **existing** data (36 rules, 12 families, 8252 sampled departures from
`experiments/2026-10-21-boundary-return-map`).

Three registered explanations: **H-D** (depth is an unbiased recurrent walk: T given max depth h grows as h^nu with nu = 2),
**H-B** (directed transit: nu = 1, destroyed by shuffling colours), **H-R** (rim-running at shallow depth).
Registration, estimator calibration and every deviation are in `README.md` and `NOTEBOOK.md`; predictions were committed
before any statistic was computed (git `7383a35`)."""),
    code("""import json, hashlib, pathlib
import numpy as np, polars as pl
R = pathlib.Path('results')
inp = json.loads((R/'dev_inputs.json').read_text())
print('git HEAD at build time of the departure table:', inp['git_head'])
print('departures:', inp['n_departures'], ' runs:', inp['n_runs'])
for f in ['dev_dep.csv','dev_strata.csv','dev_analysis.json','calibration_all.json','posthoc_range.json']:
    print(f, hashlib.sha256((R/f).read_bytes()).hexdigest()[:16])"""),
    md("## Calibration (known answers) and the gate"),
    code("""cal = json.loads((R/'calibration_all.json').read_text())
for nu, v in cal['C_A'].items():
    print(f"planted nu={nu}: weighted {v['weighted_mean']:.3f} (bias {v['weighted_bias_vs_planted']:+.3f}), naive {v['naive_mean']:.3f} (bias {v['naive_bias_vs_planted']:+.3f})")
b = cal['C_B']
print(f"random walk in a disc: L={b['L']:.1f}, unstratified nu={b['truth_nu']:.3f}, theta_h={b['truth_theta_h']:.3f}, weighted bias {b['weighted_bias_vs_truth']:+.3f}")
ctl = json.loads((R/'ctl_analysis.json').read_text())
print('rw identity violations:', ctl['rw_identity_violations_by_r'], '| rw nu control:', ctl['rw_status'], '(not evaluable: territory too ragged)')"""),
    md("## Registered result (family-bootstrap 95% intervals, 12 families, 2000 resamples)"),
    code("""d = json.loads((R/'dev_analysis.json').read_text())
print('amended gate met:', d['gate_amendment1_met'])
for k in ['nu','theta_h','nu_minus_theta','rho','Q0','Q8','Q32']:
    p = d['pooled']['point'][k]; lo, hi, _ = d['pooled']['ci'][k]
    print(f"{k:15s} {p:7.3f}  [{lo:6.3f}, {hi:6.3f}]")
print(json.dumps(d['verdict'], indent=1))"""),
    md("""**What this shows.** In the registered depth range the ants' T given max depth scales like h^1.9 and the lateral displacement
is of order h. H-D fails because shuffling every colour outside the departure cell shortens the population-mean excursion time by
about a factor of three (Q(0) = 0.32; the trapping bias acts the other way). H-B fails on the exponent. H-R is excluded for h >= 4.
This is the registered named case "diffusive depth statistics that nevertheless need ordered structure"."""),
    md("## Where the time actually is (post hoc, Amendment 2)"),
    code("""p = json.loads((R/'posthoc_range.json').read_text())
print('weighted share of interior time by max depth (all runs):', {k: round(v,3) for k,v in p['time_share_by_depth_all'].items()})
for f in ['fac_0.5','fac_1.0','fac_2.0']:
    c, ci, t = p[f]['cohort_point'], p[f]['cohort_ci'], p[f]['disc_truth']
    print(f"{f}: cohort nu {c['nu']:.2f} [{ci['nu'][0]:.2f}, {ci['nu'][1]:.2f}], theta_h {c['theta_h']:.2f} | random-walk disc nu {t['nu']:.2f}, theta_h {t['theta_h']:.2f}")"""),
    md("""**Caveat that changes the headline.** Only 4.9% of the interior time lies in the registered fit range; 87.5% sits at max depth
h > L. The post hoc extension keeps nu near 1.85 out to h = 2L, within the interval of the random-walk disc (2.0), but the ants'
theta_h (0.80) is lower than the disc's (1.1 to 1.2): deep excursions are more probable than for a random walk (untested for significance).

## What this does and does not show
* Shows: T given max depth, the depth-reach law and lateral displacement are random-walk-like in this cohort, including where the time is;
  a within-depth-class colour shuffle shortens the mean excursion time ~3x (r = 0), ~2x (r = 8), and is within error of no change at r = 32.
* Does not show: that the ants are diffusers (a rotor-like compact explorer gives the same three summaries); that structure sets an amplitude rather
  than an exponent (no replica depth was recorded, so the shuffled-field exponent was never measured); which structure matters; anything about kappa's
  level (0.81 x uniform), drift, or occupation prediction; anything beyond A0 = 2^17. Development cohort only; no fresh-seed or fresh-family test yet.

## Next steps (not registered)
Replica depth in the sampler; a random-walk interior on the same territories; rotor seeds through this pipeline at matched area; distinct cells per
excursion (compact vs diffusive); an interval for the theta_h gap; then a Stage 2 that must beat geometry-conditional kappa persistence on fresh seeds
and whole fresh families (`notes/ACTIVE.md`, Priority 1)."""),
]

nb = nbf.v4.new_notebook(cells=cells, metadata={"kernelspec": {"name": "python3", "display_name": "Python 3", "language": "python"}})
NotebookClient(nb, timeout=600, kernel_name="python3", resources={"metadata": {"path": str(EXP)}}).execute()
nbf.write(nb, EXP / "notebook.ipynb")
print("wrote", EXP / "notebook.ipynb")
