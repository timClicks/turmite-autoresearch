# /// script
# requires-python = ">=3.12"
# dependencies = ["polars", "numpy"]
# /// script
"""Run and score the registered ranked local-time study.

Usage: uv run --frozen --offline experiments/active/2026-12-ranked-local-times/scripts/study.py oracle|calibration|target
"""
import csv
import datetime
import hashlib
import io
import math
import os
from pathlib import Path
import shlex
import subprocess
import sys

import numpy as np
import polars as pl

EXP = Path(__file__).resolve().parents[1]
ROOT = Path(__file__).resolve().parents[4]
RES = EXP / "results"
EXAMPLE = "2026-12-ranked-local-times"
METRICS = ["b", "u0", "u25", "u50", "u75", "g", "o", "z", "n", "top", "box"]


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def utc():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def sd(values):
    a = np.asarray(list(values), dtype=float)
    return float(a.std(ddof=1)) if len(a) > 1 else None


def ratio(x, y):
    return float(x / y) if y != 0 else float("nan")


def checks(early, late):
    p1 = 2 / 3 <= ratio(late["b"], early["b"]) <= 1.5
    p2 = ratio(late["u0"], early["u0"]) <= 1.5
    p3 = late["o"] >= 0.5 and ratio(late["o"], early["o"]) >= 2 / 3
    p4 = 2 / 3 <= ratio(late["g"], early["g"]) <= 1.5
    return {"P1": p1, "P2": p2, "P3": p3, "P4": p4}


def save_csv(path, rows):
    assert rows
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    for row in rows:
        w.writerow({k: ("nan" if isinstance(v, float) and math.isnan(v) else v) for k, v in row.items()})
    data = buf.getvalue()
    if path.exists() and path.read_text() != data:
        raise RuntimeError(f"refusing to overwrite differing result: {path}")
    path.write_text(data)


def analyse(stage):
    specs = [r for r in csv.DictReader((EXP / "specs.csv").open()) if r["stage"] == stage]
    bands, runs, alphas = [], [], []
    for spec in specs:
        name, seed = spec["walker"], int(spec["seed"])
        stem = f"{name.replace(':', '-')}_{seed}"
        path = RES / stage / f"{stem}.csv"
        assert (RES / stage / f"{stem}.done").exists(), stem
        lines = path.read_text().splitlines()
        status = dict(item.split("=") for item in lines[-1][2:].split(","))
        rows = list(csv.DictReader(lines[:-1]))
        parsed = []
        for r in rows:
            d = {"walker": r["walker"], "seed": int(r["seed"])}
            for k in ["a", "tau_start", "tau_end", "duration"]:
                d[k] = int(r[k])
            for k in METRICS:
                d[k] = float(r[k])
            assert d["tau_end"] - d["tau_start"] == d["duration"]
            parsed.append(d)
        bands.extend(parsed)
        runs.append({"walker": name, "seed": seed, "status": status["status"],
                     "steps": int(status["steps"]), "area": int(status["area"]), "bands": len(parsed)})
        by_a = {r["a"]: r for r in parsed}
        if 4096 in by_a and 131072 in by_a:
            alphas.append({"walker": name, "seed": seed,
                           "alpha": math.log(32) / math.log(by_a[131072]["tau_start"] / by_a[4096]["tau_start"])})

    summary, verdicts = [], []
    walkers = list(dict.fromkeys(s["walker"] for s in specs))
    for name in walkers:
        own = [r for r in bands if r["walker"] == name]
        complete = {r["seed"] for r in runs if r["walker"] == name and r["status"] == "complete"}
        for a in sorted({r["a"] for r in own}):
            selected = [r for r in own if r["a"] == a and (r["seed"] in complete or name.startswith("blank:"))]
            if not selected:
                continue
            row = {"walker": name, "a": a, "starts": len(selected)}
            for m in METRICS:
                vals = [r[m] for r in selected]
                row[m + "_mean"] = float(np.mean(vals))
                row[m + "_sd"] = sd(vals)
            summary.append(row)
        row = {"walker": name, "complete": len(complete),
               "total": sum(r["walker"] == name for r in runs)}
        pairs = []
        for seed in sorted(complete):
            by_a = {r["a"]: r for r in own if r["seed"] == seed}
            pairs.append((by_a[4096], by_a[131072]))
        for m in ["b", "u0", "u25", "u50", "u75", "g", "o"]:
            if pairs:
                early = float(np.mean([e[m] for e, _ in pairs]))
                late = float(np.mean([l[m] for _, l in pairs]))
                ratios = [ratio(l[m], e[m]) for e, l in pairs]
                finite = [v for v in ratios if math.isfinite(v)]
            else:
                early = late = float("nan")
                ratios, finite = [], []
            row[m + "_early"] = early
            row[m + "_late"] = late
            row[m + "_ratio"] = ratio(late, early)
            row[m + "_paired_sd"] = sd(finite)
            row[m + "_undefined_pairs"] = len(ratios) - len(finite)
        if pairs:
            verdict = checks(
                {m: row[m + "_early"] for m in ["b", "u0", "g", "o"]},
                {m: row[m + "_late"] for m in ["b", "u0", "g", "o"]},
            )
        else:
            verdict = {p: False for p in ["P1", "P2", "P3", "P4"]}
        for p in ["P1", "P2", "P3", "P4"]:
            supported = len(complete) >= (1 if name.startswith("blank:") else 5)
            row[p] = ("pass" if verdict[p] else "fail") if supported else "inconclusive"
            row[p + "_starts"] = sum(checks(e, l)[p] for e, l in pairs)
        aa = [r["alpha"] for r in alphas if r["walker"] == name and r["seed"] in complete]
        row["alpha_mean"] = float(np.mean(aa)) if aa else float("nan")
        row["alpha_sd"] = sd(aa)
        row["alpha_bias_from_2_3"] = float(np.mean(aa) - 2 / 3) if aa else float("nan")
        verdicts.append(row)

    save_csv(RES / f"{stage}_bands.csv", bands)
    save_csv(RES / f"{stage}_runs.csv", runs)
    save_csv(RES / f"{stage}_summary.csv", summary)
    save_csv(RES / f"{stage}_verdicts.csv", verdicts)

    # Read back with the project's tabular library and verify coverage.
    frame = pl.read_csv(RES / f"{stage}_bands.csv")
    assert frame.height == len(bands)
    assert frame.select(pl.struct(["walker", "seed", "a"]).n_unique()).item() == len(bands)

    if stage == "calibration":
        v = {r["walker"]: r for r in verdicts}
        passed = (
            all(r["status"] == "complete" for r in runs)
            and v["rotor"]["complete"] == 6 and v["rw"]["complete"] == 6
            and 0.5 <= v["rotor"]["g_ratio"] <= 2
            and v["rw"]["g_ratio"] <= 0.5
        )
        (RES / "calibration_gate.txt").write_text("PASS\n" if passed else "FAIL\n")
        if not passed:
            raise RuntimeError("calibration gate failed; target stage remains blocked")


def main():
    assert len(sys.argv) == 2 and sys.argv[1] in {"oracle", "calibration", "target"}
    stage = sys.argv[1]
    RES.mkdir(exist_ok=True)
    stamp = utc()
    # Preserve earlier logs: a resumed invocation gets a distinct numbered log.
    i = 1
    while (RES / f"{stage}-{i}.provenance.txt").exists():
        i += 1
    prefix = RES / f"{stage}-{i}"
    prov = Path(str(prefix) + ".provenance.txt")
    log = Path(str(prefix) + ".log")
    head = git("rev-parse", "HEAD").strip()
    status = git("status", "--porcelain", "--untracked-files=all")
    env = dict(os.environ)
    env.update({"RAYON_NUM_THREADS": "4", "RUST_TEST_THREADS": "4",
                "PROPTEST_RNG_SEED": "20261230", "POLARS_MAX_THREADS": "1"})
    with prov.open("w") as f:
        f.write(f"start_utc {stamp}\nhead {head}\n")
        f.write("command " + shlex.join(["uv", "run", "--frozen", "--offline", *sys.argv]) + "\n")
        f.write(f"script {Path(__file__).name}\nsha256sum {sha(__file__)}\n")
        for p in [ROOT / "examples" / f"{EXAMPLE}.rs", EXP / "specs.csv", ROOT / "Cargo.lock", ROOT / "uv.lock"]:
            f.write(f"sha256 {sha(p)} {p.relative_to(ROOT)}\n")
        f.write("environment RAYON_NUM_THREADS=4 RUST_TEST_THREADS=4 PROPTEST_RNG_SEED=20261230 POLARS_MAX_THREADS=1\n")
        f.write("parameters cap=2^29 first_A=2^10 last_A=2^17\n")
        f.write("git status --porcelain (including untracked):\n" + status)
        f.write("experiment status:\n" + git("status", "--porcelain", "--untracked-files=all", "--", str(EXP)))

    oracle = ["cargo", "test", "--release", "--locked", "-j", "4", "--example", EXAMPLE]
    commands = [oracle]
    if stage != "oracle":
        commands += [
            ["cargo", "build", "--release", "--locked", "-j", "4", "--example", EXAMPLE],
            [str(Path(env.get("CARGO_TARGET_DIR", str(ROOT / "target"))) / "release" / "examples" / EXAMPLE),
             str(EXP.relative_to(ROOT)), stage],
        ]
    code = 0
    with log.open("w") as f:
        f.write(f"start_utc {stamp}\nhead {head}\n")
        try:
            if stage == "target":
                assert (RES / "calibration_gate.txt").read_text().strip() == "PASS"
            for cmd in commands:
                if cmd[0].endswith("/" + EXAMPLE):
                    f.write(f"binary sha256 {sha(cmd[0])}\n")
                shown = [str(Path(cmd[0]).relative_to(ROOT)) if Path(cmd[0]).is_absolute() and Path(cmd[0]).is_relative_to(ROOT) else cmd[0], *cmd[1:]]
                f.write("$ " + shlex.join(shown) + "\n")
                f.flush()
                proc = subprocess.run(cmd, cwd=ROOT, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
                # Parallel completion messages are nondeterministic; retain sorted job lines.
                out = proc.stdout.splitlines()
                jobs = sorted(l for l in out if " bands, " in l and l.endswith(" steps"))
                other = [l for l in out if not (" bands, " in l and l.endswith(" steps"))]
                f.write("\n".join(other + jobs) + "\n")
                f.write(f"exit {proc.returncode}\n")
                f.flush()
                if proc.returncode:
                    code = proc.returncode
                    break
            if code == 0 and stage != "oracle":
                analyse(stage)
        except Exception as exc:
            f.write(f"error {type(exc).__name__}: {exc}\n")
            code = 1
        finally:
            end = utc()
            f.write(f"end_utc {end}\nhead {head}\nexit_status {code}\n")
            with prov.open("a") as p:
                p.write(f"end_utc {end}\nexit_status {code}\n")
    print(log.read_text())
    return code


if __name__ == "__main__":
    sys.exit(main())
