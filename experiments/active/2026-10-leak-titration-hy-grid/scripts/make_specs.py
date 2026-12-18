"""Write the registered spec chunks for the leak titration (README "Design (frozen)").

usage (repo root): uv run --frozen python experiments/active/2026-10-leak-titration-hy-grid/scripts/make_specs.py
Writes results/specs/<base>_<ef>.txt, one file per (base, EF) chunk, and results/specs.txt (all chunks, in
chunk order). Deterministic: no randomness, fixed ordering.
"""
from pathlib import Path

EXP = Path(__file__).resolve().parents[1]
ROOT = Path(__file__).resolve().parents[4]
RULES = (ROOT / "experiments/active/2026-10-wall-vs-memory/results/rules.txt").read_text().split()
SEEDS = list(range(2026102601, 2026102609))
GRID = [i / 20 for i in range(21)]  # 0, 0.05, ..., 1


def ef_label(ef: float) -> str:
    return f"{ef:.2f}"


def chunks():
    for base in ("R", "L"):
        for ef in GRID:
            if base == "L" and ef == 1.0:
                continue  # same trajectory as base R (identity, tests/leak_walker.rs)
            seeds = SEEDS[:1] if ef == 0.0 else SEEDS  # ef = 0 ignores its draws
            yield f"{base}_{ef_label(ef)}", [f"lk:{r}:{base}:{ef_label(ef)}:{s}" for r in RULES for s in seeds]


assert len(RULES) == 6
out = EXP / "results" / "specs"
out.mkdir(parents=True, exist_ok=True)
allspecs = []
for name, specs in chunks():
    (out / f"{name}.txt").write_text("\n".join(specs) + "\n")
    allspecs += specs
(EXP / "results" / "specs.txt").write_text("\n".join(allspecs) + "\n")
print(f"{len(allspecs)} specs in {len(list(chunks()))} chunks")
assert len(allspecs) == 1884
