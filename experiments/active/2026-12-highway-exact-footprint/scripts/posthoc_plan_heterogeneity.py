"""Post hoc, descriptive (review round 6, Minor 1): heterogeneity of the per-plan
counts of colour-first refusals at another cell, from the committed
results/posthoc_n8_failure_timing_r5.json. Stdlib only; no prediction, changes no verdict.
Usage: uv run --frozen python posthoc_plan_heterogeneity.py <in.json> <out.json> [<draws> <seed>]
With <draws> and <seed> (review round 7, Minor 1: every plan's expected "yes" count is < 5, so the chi-square(30)
reference is a weak approximation), it adds a post hoc, descriptive permutation p-value: the K "yes" labels are
shuffled over the N both-refused boards (plan sizes fixed) with random.Random(seed), <draws> times; it reports how many
draws give a Pearson chi-square >= the observed one and p = (count + 1) / (draws + 1). Not a registered test.
Without them, the output is the round-6 output unchanged.
"""
import json, random, sys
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
if len(sys.argv) > 3:
    draws, seed = int(sys.argv[3]), int(sys.argv[4])
    sizes = [r["both_refused"] for r in rows]
    labels = [1] * K + [0] * (N - K)
    exp = [n * p for n in sizes]
    den = [n * p * (1 - p) for n in sizes]
    rng = random.Random(seed)
    tol = 1e-9 * chi2  # float-rounding tolerance only; the observed chi2 is a draw-reachable value
    ge, mx = 0, 0.0
    for _ in range(draws):
        rng.shuffle(labels)
        i, stat = 0, 0.0
        for n, e, d in zip(sizes, exp, den):
            stat += (sum(labels[i:i + n]) - e) ** 2 / d
            i += n
        ge += stat >= chi2 - tol
        mx = max(mx, stat)
    res["permutation"] = {
        "post_hoc_descriptive_not_registered": True, "draws": draws, "seed": seed,
        "rng": "random.Random(seed).shuffle of the K yes / N-K no labels, plan sizes fixed, rows in input order",
        "observed_chi2_2xplans": round(chi2, 6), "draws_ge_observed": ge,
        "p_value_k1_n1": round((ge + 1) / (draws + 1), 6), "max_draw_chi2": round(mx, 2),
        "min_expected_yes_per_plan": round(min(exp), 2),
        "plans_expected_yes_lt5": sum(e < 5 for e in exp)}
json.dump(res, open(out, "w"), indent=1, sort_keys=True)
print(json.dumps(res, sort_keys=True))
