"""Typeset the working-paper figures using the synthesis plot recipes."""
from pathlib import Path
import os
import runpy
import shutil
import sys
import tempfile

import numpy as np
import polars as pl

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "scholarly-articles/cube-root-growth"
sys.path.insert(0, str(SOURCE))
import style as st
from matplotlib import font_manager, pyplot as plt

RECIPES = ("figures", "prefix_figure", "layers_figure", "edge_gap_figure",
           "late_switch_figure", "textbook_figs", "gallery")


def house_style():
    st.FORMAT_PLATE = format_plate
    fonts = Path(os.environ.get("FIELDNOTES_FONTS", "/mnt/c/Windows/Fonts"))
    for name in ("arial", "arialbd", "ariali", "arialbi"):
        font_manager.fontManager.addfont(fonts / (name + ".ttf"))
    st.INK, st.ANT, st.ROTOR = "#151515", "#1742ac", "#d62e12"
    st.LOG, st.RANDOM = "#007667", "#55595e"
    st.GUIDE.update(color="#63676b", lw=.8)
    st.RULES = [st.ANT, "#0077a7", "#76358d", "#956003", st.INK, "#636bb2"]
    st.RULE_COLOUR = dict(zip(st.RULE_COLOUR, [*st.RULES[:3], st.LOG], strict=True))
    st.CELL[:3] = ["#dededb", "#009379", "#f2ad32"]
    st.PRINT_STYLE.update({
        "font.family": "Arial", "mathtext.fontset": "dejavusans",
        "axes.titleweight": "bold", "axes.titlesize": 9, "axes.labelsize": 8.8,
        "axes.labelweight": "bold", "axes.spines.left": False,
        "axes.edgecolor": st.INK, "axes.linewidth": .6,
        "axes.grid": True, "axes.grid.axis": "y", "axes.axisbelow": True,
        "grid.color": "#d7d9da", "grid.linewidth": .45,
        "lines.linewidth": 1.25, "xtick.labelsize": 8, "ytick.labelsize": 8,
        "ytick.major.size": 0, "ytick.major.pad": 4, "xtick.major.pad": 4,
        "legend.fontsize": 7.5, "legend.labelcolor": st.INK,
    })


def format_plate(fig, name):
    """Put comparisons above the data and keep reference labels off the curves."""
    titles = {
        "growth_curves": ("Width in cells   /   slope 1/3", "Cells visited   /   slope 2/3"),
        "ck_time": ("Entry probability  c", "Relative edge occupation  κ"),
        "exponents": ("Bounding-box width", "Radius of gyration"),
        "edge_gap": ("(a)  Surface width", "(b)  Local exponent"),
        "deviations": ("Width exponent", "Area exponent"),
        "cmodel": ("Measured entry probability  c",),
        "census": ("Share of rules",),
    }
    if name not in titles:
        return
    for ax, title in zip(fig.axes, titles[name], strict=True):
        ax.set_title(title, loc="left", pad=9, fontsize=9, color=st.INK)
        if name != "exponents":
            ax.set_ylabel("")
        else:
            ax.set_xlabel("Fitted exponent")
        if name == "growth_curves":
            for note in list(ax.texts):
                if note.get_text().startswith("slope "):
                    note.remove()
        if name == "edge_gap":
            for note in list(ax.texts):
                if note.get_text().startswith("Kapri"):
                    note.remove()  # The caption identifies the dashed reference.
            ax.set_xlabel("Steps" if ax is fig.axes[0] else "Steps at window midpoint")
        if name == "ck_time":
            ax.set_xlabel(r"Time   $\log_2 t$")
        if name == "census":
            ax.get_legend().set_loc("lower right")
            ax.get_legend().set_bbox_to_anchor((1, 1.04))
    fig.tight_layout()


def gap():
    # Same population and bin boundaries as gap_robustness.py.
    census = pl.read_csv(HERE.parents[1] / "experiments/archive/2026-10-census-sweeps/results/census.csv")
    alpha = census.filter(pl.col("cls") != "builder")["alpha"].to_numpy()
    fig, axes = plt.subplots(1, 2, figsize=(st.W, 2.55), sharex=True)
    for ax, scale, title in zip(axes, ("linear", "log"), ("Rule count", "Rule count · logarithmic scale")):
        ax.hist(alpha, bins=np.arange(0, .62, .01), color=st.ANT, rwidth=.92)
        ax.set_yscale(scale)
        ax.axvline(.15, color=st.INK, lw=.9, ls="--")
        ax.text(.14, .94, "Cut  0.15", transform=ax.get_xaxis_transform(), ha="right", va="top")
        ax.set_title(title)
        ax.set_xlabel("Width exponent α")
    fig.tight_layout()
    st.save(fig, st.OUT / "alpha_gap.pdf")
    plt.close(fig)


if __name__ == "__main__":
    house_style()
    destination = HERE / "fig"
    destination.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as temp:
        # Keep auxiliary summaries, previews and unused plates out of both editions.
        st.OUT = Path(temp)
        for name in RECIPES:
            runpy.run_path(str(SOURCE / f"{name}.py"), run_name="__main__")
        gap()
        for pdf in sorted(st.OUT.glob("*.pdf")):
            if pdf.stem not in {"timeline", "gallery"}:
                shutil.copyfile(pdf, destination / pdf.name)
