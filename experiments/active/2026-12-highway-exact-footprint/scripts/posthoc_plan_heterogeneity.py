"""Post hoc, descriptive (review round 6, Minor 1): heterogeneity of the per-plan
counts of colour-first refusals at another cell, from the committed
results/posthoc_n8_failure_timing_r5.json. Stdlib only; no prediction, changes no verdict.
Usage: python3 posthoc_plan_heterogeneity.py <in.json> <out.json>
"""
import json, sys
from collections import defaultdict

src, out = sys.argv[1], sys.argv[2]
rows = json.load(open(src))["colour_earlier_other_cell_by_plan"]
N = sum(r["both_refused"] for r in rows)
K = sum(r["colour_earlier_other_cell"] for r in rows)
p = K / N
# Pearson chi-square of the 2 x plans table (yes / no per plan) against the pooled rate.
chi2 = sum((r["colour_earlier_other_cell"] - r["both_refused"] * p) ** 2
           / (r["both_refused"] * p * (1 - p)) for r in rows)
# The same sum over the "yes" cells only (no (1 - p) factor), for comparison with the review.
chi2_yes_only = sum((r["colour_earlier_other_cell"] - r["both_refused"] * p) ** 2
                    / (r["both_refused"] * p) for r in rows)
g = defaultdict(lambda: [0, 0, 0])
for r in rows:
    g[r["colours_read"]][0] += r["colour_earlier_other_cell"]
    g[r["colours_read"]][1] += r["both_refused"]
    g[r["colours_read"]][2] += 1
by_c = [{"colours_read": c, "plans": g[c][2], "colour_earlier_other_cell": g[c][0],
         "both_refused": g[c][1], "rate": round(g[c][0] / g[c][1], 4)} for c in sorted(g)]
res = {"plans": len(rows), "colour_earlier_other_cell": K, "both_refused": N,
       "pooled_rate": round(p, 4), "chi2_2xplans": round(chi2, 2),
       "chi2_yes_cells_only": round(chi2_yes_only, 2), "df": len(rows) - 1,
       "chi2_df30_q999": 59.70, "by_colours_read": by_c}
json.dump(res, open(out, "w"), indent=1, sort_keys=True)
print(json.dumps(res, sort_keys=True))
