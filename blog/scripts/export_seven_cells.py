"""Export existing fits and the checked Cai fold as display data for Seven cells a decade."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
CSV = "experiments/active/2026-11-survivor-slow-growers/results/growth_fit.csv"
HW = "experiments/active/2026-12-highway-exact-footprint"
SEED = HW + "/fixtures/seed.json"
INPUTS = [CSV, SEED, *(HW + "/scripts/" + name for name in
                       ("check_cai_fold.py", "check_rl_certificate.py", "hwy.py"))]
OUT = ROOT / "blog/_data/seven_cells.json"


def shifts():
    with (ROOT / CSV).open(newline="") as f:
        rows = {row["rule"]: row for row in csv.DictReader(f)}
    # The census mirrors L-leading words. Reflection preserves the larger box side.
    word = "RRRLL"
    for k in range(len(word)):
        rule = word[k:] + word[:k]
        key = rule if rule[0] == "R" else rule.translate(str.maketrans("LR", "RL"))
        row = rows[key]
        yield dict(rule=rule, source=key, sides=[int(row[f"s1e{i}"]) for i in range(7, 12)],
                   **{name: float(row[name]) for name in
                      ("log_a", "log_b", "alpha_hat", "pred1e7_log", "pred1e7_power")})


def spiral():
    sys.path.insert(0, str(ROOT / HW / "scripts"))
    from check_cai_fold import check_fold, fold, point, preimage, run

    check_fold()
    seed = json.loads((ROOT / SEED).read_text())
    board = {point(p): 1 for p in seed["black"]}
    b0, pos, _ = run("RL", board, (*point(seed["pos"]), seed["heading"]), seed["steps"])
    b1, pos, first = run("RL", b0, pos, 4536)
    _, _, second = run("RL", b1, pos, 5048)

    # All coordinates in the display follow Cai, with north positive.
    diff = {(x, -y) for x, y in b1} ^ preimage({(x, -y) for x, y in b0})
    paths = []
    for p in sorted(diff):
        chain = [p, fold(p)]
        while fold(chain[-1]) != chain[-1]:
            chain.append(fold(chain[-1]))
        paths.append(chain)
    reads = [sorted({(x, -y) for x, y, _, _ in lap}) for lap in (first, second)]
    assert preimage(reads[0]) == set(reads[1])
    assert diff.isdisjoint(reads[1])
    assert {p for chain in paths for p in chain[1:]}.isdisjoint(reads[0])
    return dict(reads=reads, paths=paths)


def export():
    if not __debug__:
        raise RuntimeError("Run without Python -O")
    revision = subprocess.check_output(
        ["git", "log", "-1", "--format=%H", "--", *INPUTS], cwd=ROOT, text=True).strip()
    hashes = {}
    for name in INPUTS:
        raw = (ROOT / name).read_bytes()
        if raw != subprocess.check_output(["git", "show", f"{revision}:{name}"], cwd=ROOT):
            raise ValueError(f"Commit source changes before exporting {name}")
        hashes[name] = hashlib.sha256(raw).hexdigest()
    data = dict(revision=revision, inputs=hashes, command="uv run --frozen blog/scripts/export_seven_cells.py",
                shifts=list(shifts()), spiral=spiral())
    return json.dumps(data, separators=(",", ":")) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    content = export()
    if parser.parse_args().check:
        if OUT.read_text(encoding="utf-8") != content:
            sys.exit("Stale seven_cells.json. Run the exporter and commit its output.")
    else:
        OUT.write_text(content, encoding="utf-8", newline="\n")
