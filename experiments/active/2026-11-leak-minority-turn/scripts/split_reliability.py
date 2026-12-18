# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""POST HOC split-half reliability; read committed fits, emit stdout, no simulation.

Usage: uv run --frozen python experiments/active/2026-11-leak-minority-turn/scripts/split_reliability.py
Shares pooled endpoint estimates across halves; tests sensitivity to mid-leak seed
assignment conditional on those estimates, not independent predictor validation.
"""
import csv
from collections import defaultdict
from pathlib import Path
from statistics import correlation, mean

RESULTS = Path(__file__).resolve().parents[1] / "results"


def read_csv(name):
    with (RESULTS / name).open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))


def main():
    rules = [r for r in read_csv("rules.csv") if r["scoreable"] == "true"]
    values = defaultdict(list)
    for row in read_csv("runs.csv"):
        ef = float(row["ef"])
        if row["cohort"] != "H" or ef not in (0.3, 0.5) or not row["early_a"]:
            continue
        a = float(row["early_a"])
        if a == a:
            seed = int(row["spec"].rsplit(":", 1)[-1])
            values[row["rule"], row["arm"], ef].append((seed, a))

    def estimate(row, seeds):
        fractions = {}
        for arm in ("R", "L"):
            for ef in (0.3, 0.5):
                fits = [a for seed, a in values[row["rule"], arm, ef] if seed in seeds]
                if not fits:
                    return None
                fractions[arm, ef] = (
                    (mean(fits) - float(row[f"a0_{arm}"])) / float(row[f"delta_{arm}"])
                )
        return mean(fractions["R", ef] - fractions["L", ef] for ef in (0.3, 0.5))

    all_seeds = set(range(2026111301, 2026111305))
    for partner in range(2026111302, 2026111305):
        left = {2026111301, partner}
        right = all_seeds - left
        pairs = [(estimate(row, left), estimate(row, right)) for row in rules]
        complete = [(a, b) for a, b in pairs if a is not None and b is not None]
        a, b = zip(*complete)
        print(f"{sorted(left)} versus {sorted(right)}: n={len(complete)}, r={correlation(a, b):.3f}")


if __name__ == "__main__":
    main()
