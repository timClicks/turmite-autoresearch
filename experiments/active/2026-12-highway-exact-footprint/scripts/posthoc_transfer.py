"""POST HOC (written after the transfer result): list every (phase, epoch interval) on which the K = 3 board's read colour
differs from the K = 100 plan's declared colour, with the initial colours on that ray. Descriptive only.

usage (repo root): uv run --frozen python experiments/active/2026-12-highway-exact-footprint/scripts/posthoc_transfer.py DUMPDIR OUT_TXT
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hwy  # noqa: E402
from anchor import load_decide  # noqa: E402
from transfer import RULE, P, V, T3, T100  # noqa: E402


def main():
    dd, out = Path(sys.argv[1]), Path(sys.argv[2])
    decide = load_decide()
    d3, d100 = decide.load(dd / f"dump_{T3}.txt"), decide.load(dd / f"dump_{T100}.txt")
    plan100 = hwy.plan_from_board(RULE, d100["cells"], d100["ant"], P)
    plan = dict(plan100, a=(d3["ant"][0], d3["ant"][1]))
    C3, n = d3["cells"], len(RULE)
    th = hwy._thresholds(plan)
    lines = [f"# POST HOC. rule {RULE}, K=3 board (t={T3}) against the K=100 plan; frame of the dump (y down)",
             "# phase i, epoch k, cell, initial colour, prior visits N, read colour, declared colour, turn(read), turn(declared)"]
    kmax = max((max(t) for t in th if t), default=0) + 1
    bad = 0
    nz_on = set()
    for i, ri in enumerate(plan["r"]):
        q = (plan["a"][0] + ri[0], plan["a"][1] + ri[1])
        hits = [k for z in C3 for k in [hwy.solve_k((z[0] - q[0], z[1] - q[1]), V)] if k is not None and k >= 0]
        for k in range(0, max([kmax] + hits) + 2):
            cell = (q[0] + k * V[0], q[1] + k * V[1])
            N = sum(1 for s in th[i] if s <= k)
            init = C3.get(cell, 0)
            if init:
                nz_on.add(cell)
            got = (init + N) % n
            want = plan["w"][i]
            if got != want:
                bad += 1
                lines.append(f"{i} {k} {cell[0]},{cell[1]} {init} {N} {got} {want} {RULE[got]} {RULE[want]}")
    lines.append(f"# mismatching reads: {bad}; turn mismatches: "
                 f"{sum(1 for ln in lines if not ln.startswith('#') and ln.split()[-1] != ln.split()[-2])}")
    lines.append(f"# distinct initially non-zero cells on the footprint (K=3 board): {len(nz_on)}; "
                 f"non-zero cells on the board: {len(C3)}")
    out.write_text("\n".join(lines) + "\n")
    print("\n".join(lines[-2:]))


if __name__ == "__main__":
    main()
