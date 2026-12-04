"""Plot the preregistered score comparison from the committed Revision 4 result."""
import json
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import MultipleLocator

res = Path(__file__).resolve().parents[1] / "results"
panels = json.loads((res / "rev4_ants.json").read_bytes())["last"]
fig, ax = plt.subplots(figsize=(8.2, 4.5), layout="constrained")
for i, (rule, panel) in enumerate(sorted(panels.items())):
    linear, quadratic = panel["1"], panel["2"]
    point = quadratic[0] / linear[0]
    lo, hi = quadratic[1] / linear[2], quadratic[2] / linear[1]
    ax.plot([lo, hi], [i, i], color="#45827f", lw=3, solid_capstyle="round")
    ax.plot(point, i, "o", color="#123d49", ms=7)
    ax.text(hi + .009, i + .16, f"{hi:.3f}", fontsize=9, color="#274f55")
ax.axvline(.75, color="#a95524", lw=1.5, linestyle="--")
ax.set_yticks(range(len(panels)), sorted(panels), fontfamily="monospace")
ax.set_ylim(len(panels)-.55, -.65)
ax.set_xlim(.20, .84)
ax.xaxis.set_major_locator(MultipleLocator(.1))
ax.set_axisbelow(True)
ax.grid(axis="x", color="#e3e8e7")
ax.spines[["right","top","left"]].set_visible(False)
ax.tick_params(axis="y", length=0)
ax.set_xlabel("Quadratic score / linear score   (lower favours quadratic)")
ax.set_title("Excursion durations across eight starts per rule", loc="left", fontweight="bold")
ax.legend(handles=[
    Line2D([], [], color="#45827f", lw=3, marker="o", markerfacecolor="#123d49",
           label="Point estimate and censoring bounds"),
    Line2D([], [], color="#a95524", linestyle="--", label="Registered cutoff  0.750")],
    loc="lower left", bbox_to_anchor=(0, -0.34), frameon=False, ncol=2, fontsize=9)
fig.savefig(res / "figures/rev4_score_ratios.png", dpi=160)
