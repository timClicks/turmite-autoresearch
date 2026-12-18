"""Draw the RLL fields at a common lattice pitch from the archived snapshot recipe."""
import os
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import polars as pl

HERE = Path(__file__).resolve().parent
GAL = Path(os.environ.get("GAL", Path.home() / "gal"))
PROBE = HERE.parents[1] / "experiments/archive/2026-10-probe-growth-census/results/probe_all.csv"


def main():
    rows = pl.read_csv(PROBE).filter(pl.col("rule") == "RLL", pl.col("k").is_in([14, 17, 20, 23])).sort("k")
    assert rows.height == 4
    fig = plt.figure(figsize=(7, 4.1))
    ax = fig.add_axes([0, 0, 1, 1], xlim=(0, 770), ylim=(0, 451))
    ax.set_axis_off()
    plt.rcParams.update({"pdf.fonttype": 42, "font.family": "Lato"})
    for x, row in zip((0, 85, 200, 400), rows.iter_rows(named=True), strict=True):
        k, w, h = row["k"], row["width"], row["height"]
        grid = np.memmap(GAL / f"RLL_k{k}.bin", mode="r", dtype=np.uint8, shape=(8192, 8192))
        # Zero includes both untouched and revisited cells. Only print the two nonzero states.
        yy, xx = np.nonzero(grid)
        field = grid[yy.min():yy.max()+1, xx.min():xx.max()+1]
        assert field.shape == (h, w) and row["t"] == 2**k
        pixels = np.array([[255, 255, 255], [25, 25, 24], [219, 49, 19]], dtype=np.uint8)[field]
        ax.imshow(pixels, extent=(x, x+w, 54, 54+h), interpolation="none", origin="upper")
        ax.plot([x, x+w], [46, 46], color="#191918", lw=.55, solid_capstyle="butt")
        ax.text(x, 31, str(w), size=13, weight="heavy", va="center")
        ax.text(x, 6, f"2{str(k).translate(str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹'))} steps", size=8.3, va="bottom")
    fig.savefig(HERE / "fig/rll_scale.pdf", metadata={"CreationDate": None, "ModDate": None})


if __name__ == "__main__":
    main()
