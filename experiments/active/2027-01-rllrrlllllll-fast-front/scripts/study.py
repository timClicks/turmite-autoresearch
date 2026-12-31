"""Run and score the registered RLLRRLLLLLLL fast-front and defect study.

Usage: uv run --frozen --offline experiments/active/2027-01-rllrrlllllll-fast-front/scripts/study.py oracle|calibration|target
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
EXAMPLE = "2026-12-rlrlrlll-large-area"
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



EXAMPLE = "2027-01-rllrrlllllll-fast-front"
TARGET = "RLLRRLLLLLLL"
COMPARATOR = "RLRLRRL"
METRICS = ["b", "u0", "u25", "u50", "u75", "g", "o", "z", "n", "top", "box", "v2", "q", "top2", "s"]
REPORT = ["s", "g", "o", "z", "v2", "n", "q", "top2", "box"]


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


def write_same(path, data):
    if path.exists() and path.read_text() != data:
        raise RuntimeError(f"refusing to overwrite differing result: {path}")
    path.write_text(data)


def interval(values):
    v = np.asarray(values, dtype=float)
    if len(v) == 0 or not np.all(np.isfinite(v)):
        return float("nan"), float("nan")
    lo, hi = np.percentile(v, [2.5, 97.5])
    return float(lo), float(hi)


def slope(ks, values):
    x = np.asarray(ks, dtype=float)
    y = np.asarray(values, dtype=float)
    if len(x) < 2 or np.any(y <= 0) or not np.all(np.isfinite(y)):
        return float("nan")
    x = x - x.mean()
    return float(np.dot(x, np.log2(y)) / np.dot(x, x))


def is_fast(d):
    return bool(d["s"] <= 4.0 and d["z"] >= 0.30 and d["box"] <= 1.25)


def ratio(num, den):
    return float(num) / float(den) if den else float("nan")


def wilson(x, n):
    if n == 0:
        return float("nan"), float("nan")
    z = 1.959963984540054
    p = x / n
    den = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return max(0.0, centre - half), min(1.0, centre + half)


def balanced(pairs):
    pos = [int(pred) for pred, actual in pairs if actual]
    neg = [int(not pred) for pred, actual in pairs if not actual]
    if not pos or not neg:
        return float("nan")
    return (float(np.mean(pos)) + float(np.mean(neg))) / 2


def analytic_checks():
    base = {"s": 4.0, "z": 0.30, "box": 1.25}
    assert is_fast(base)
    for key in base:
        changed = dict(base)
        changed[key] += -0.001 if key == "z" else 0.001
        assert not is_fast(changed), key
    ks = list(range(12, 19))
    assert abs(slope(ks, [0.2] * len(ks))) < 1e-12
    assert abs(slope(ks, [2 ** (-0.5 * k) for k in ks]) + 0.5) < 1e-12
    # Reuse the registered persistence and ordering predicates on synthetic trajectories.
    def band(k, fast, o=0.0, v2=0.9, n=0.9, q=0.8):
        return {"s": 2.0 if fast else 20.0, "z": 0.45 if fast else 0.01,
                "box": 1.02, "o": o if fast else 1.5, "v2": v2, "n": n, "q": q if fast else 0.2,
                "g": (2.0 if fast else 20.0) / 2 ** (k / 2), "top2": 0.9}
    persistent = {k: band(k, k >= 12) for k in range(10, 19)}
    alternating = {k: band(k, k % 2 == 0) for k in range(10, 19)}
    mixed = {k: band(k, False) for k in range(10, 19)}
    p = start_counts(persistent)
    a = start_counts(alternating)
    assert (p["transitions"], p["persisted"], p["established"], p["abandoned"], p["ordered"]) == (6, 6, 6, 6, 6), p
    assert p["E"] == 0 and p["L"] == 1 and p["final"] == 1, p
    assert a["persisted"] == 0 and a["transitions"] == 4, a
    m = start_counts(mixed)
    assert (m["transitions"], m["entered"], m["E"], m["L"], m["final"]) == (0, 0, 0, 0, 0), m
    assert balanced([(1, 1), (0, 0)]) == 1
    assert balanced([(1, 0), (0, 1)]) == 0
    lo, hi = wilson(5, 10)
    assert abs(lo - 0.2365930905) < 1e-8 and abs(hi - 0.7634069095) < 1e-8
    return "analytic fixtures: compact-fast thresholds, slopes, persistence, ordering, predictors, balanced accuracy and Wilson interval passed\n"


def start_counts(d):
    f = {k: is_fast(d[k]) for k in range(10, 19)}
    first = next((k for k in range(10, 19) if f[k]), None)
    established = [k for k in range(10, 19) if f[k] and first is not None and k > first]
    transitions = [k for k in range(10, 18) if f[k]]
    return {
        "entered": int(first is not None),
        "entered_by_17": int(first is not None and first <= 17),
        "first_k": -1 if first is None else first,
        "transitions": len(transitions),
        "persisted": sum(f[k + 1] for k in transitions),
        "established": len(established),
        "abandoned": sum(d[k]["o"] <= 0.10 for k in established),
        "ordered": sum(d[k]["v2"] >= 0.70 and d[k]["n"] >= 0.80 and d[k]["q"] >= 0.50 for k in established),
        "E": int(f[10] or f[11] or d[11]["q"] >= 0.50),
        "L": int(any(f[k] for k in range(10, 16))),
        "final": int(f[18]),
    }


def pooled(counts):
    total = lambda key: sum(c[key] for c in counts)
    e = balanced([(c["E"], c["final"]) for c in counts])
    l = balanced([(c["L"], c["final"]) for c in counts])
    return {
        "persistence": ratio(total("persisted"), total("transitions")),
        "abandonment": ratio(total("abandoned"), total("established")),
        "ordering": ratio(total("ordered"), total("established")),
        "balanced_E": e,
        "balanced_L": l,
        "balanced_difference": l - e,
        "false_positive_L": sum(c["L"] and not c["final"] for c in counts),
    }


def parse_run(path):
    lines = path.read_text().splitlines()
    header = next(csv.reader([lines[0]]))
    arms = {}
    current = {}
    current_arm = None
    for line in lines[1:]:
        if line.startswith("# "):
            status = dict(item.split("=") for item in line[2:].split(","))
            arm = status["arm"]
            assert current_arm in (None, arm)
            assert arm not in arms
            arms[arm] = {"status": status, "bands": current}
            current = {}
            current_arm = None
            continue
        values = next(csv.reader([line]))
        assert len(values) == len(header), line
        r = dict(zip(header, values))
        current_arm = r["arm"]
        d = {"arm": r["arm"], "walker": r["walker"], "seed": int(r["seed"])}
        for key in ["a", "tau_start", "tau_end", "duration", "qdx", "qdy", "edit"]:
            d[key] = int(r[key])
        for m in METRICS:
            if m != "s":
                d[m] = float(r[m])
        d["s"] = d["duration"] / d["a"]
        assert d["tau_end"] - d["tau_start"] == d["duration"]
        assert abs(d["g"] - d["duration"] / d["a"] ** 1.5) < 1e-10
        k = d["a"].bit_length() - 1
        assert d["a"] == 1 << k
        d["k"] = k
        d["fast"] = int(is_fast(d))
        current[k] = d
    assert not current
    return arms


def analyse(stage):
    specs = [r for r in csv.DictReader((EXP / "specs.csv").open()) if r["stage"] == stage]
    bands, runs, individual, summary = [], [], [], []
    all_runs = {}
    complete = {}
    for spec in specs:
        name, seed = spec["walker"], int(spec["seed"])
        stem = f"{name}_{seed}"
        path = RES / stage / f"{stem}.csv"
        assert (RES / stage / f"{stem}.done").exists(), stem
        arms = parse_run(path)
        assert "base" in arms
        all_runs[(name, seed)] = arms
        b = arms["base"]["bands"]
        expected = set()
        if name == TARGET:
            first = next((k for k in sorted(b) if b[k]["fast"]), None)
            if first is not None and first <= 16:
                expected.add("fast_defect")
            if all(k in b for k in [10, 11, 12]) and not any(b[k]["fast"] for k in [10, 11, 12]):
                expected.add("mixed_defect")
        assert set(arms) - {"base"} == expected, (stem, set(arms), expected)
        for arm, info in arms.items():
            status = info["status"]
            d = info["bands"]
            for k, row in d.items():
                assert row["walker"] == name and row["seed"] == seed
                bands.append(row)
            if status["status"] == "complete":
                assert sorted(d) == list(range(10, 19))
            runs.append({"walker": name, "seed": seed, "arm": arm, "status": status["status"],
                         "steps": int(status["steps"]), "area": int(status["area"]), "bands": len(d),
                         "edit_k": next((k for k in d if d[k]["edit"] >= 0), -1)})
            if status["status"] == "complete":
                counts = start_counts(d)
                alpha = 6 / math.log2(d[18]["tau_start"] / d[12]["tau_start"])
                individual.append({"walker": name, "seed": seed, "arm": arm, **counts,
                                   "alpha": alpha, "g_slope": slope(range(12, 19), [d[k]["g"] for k in range(12, 19)]),
                                   **{f"final_{m}": d[18][m] for m in REPORT}})
                if arm == "base":
                    complete.setdefault(name, []).append((seed, d))

    walkers = list(dict.fromkeys(s["walker"] for s in specs))
    verdicts = []
    for name in walkers:
        own = complete.get(name, [])
        arrays = {m: np.array([[d[k][m] for k in range(10, 19)] for _, d in own], dtype=float).reshape(len(own), 9)
                  for m in REPORT}
        for k in range(10, 19):
            for group in ["all", "fast", "not_fast"]:
                selected = [d[k] for _, d in own if group == "all" or bool(d[k]["fast"]) == (group == "fast")]
                if not selected:
                    continue
                row = {"walker": name, "k": k, "a": 2 ** k, "group": group, "starts": len(selected)}
                for m in REPORT:
                    values = [d[m] for d in selected]
                    row[m + "_mean"] = float(np.mean(values))
                    row[m + "_sd"] = sd(values)
                summary.append(row)
        alphas = [r["alpha"] for r in individual if r["walker"] == name and r["arm"] == "base"]
        entered = sum(any(d[k]["fast"] for k in d) for _, d in own)
        lo, hi = wilson(entered, len(own))
        late_fast = sum(d[k]["fast"] for _, d in own for k in range(12, 19))
        verdicts.append({
            "walker": name, "complete": len(own),
            "total": sum(s["walker"] == name for s in specs),
            "entered": entered, "entered_fraction": ratio(entered, len(own)),
            "entered_ci_low": lo, "entered_ci_high": hi,
            "late_fast_bands": late_fast,
            "g_slope": slope(range(12, 19), arrays["g"][:, 2:].mean(axis=0)) if own else float("nan"),
            "final_box": float(arrays["box"][:, -1].mean()) if own else float("nan"),
            "alpha_mean": float(np.mean(alphas)) if alphas else float("nan"),
            "alpha_sd": sd(alphas),
            "alpha_bias_from_2_3": float(np.mean(alphas) - 2 / 3) if alphas else float("nan"),
        })

    save_csv(RES / f"{stage}_bands.csv", bands)
    save_csv(RES / f"{stage}_runs.csv", runs)
    if summary:
        save_csv(RES / f"{stage}_summary.csv", summary)
    if individual:
        save_csv(RES / f"{stage}_individual.csv", individual)
    save_csv(RES / f"{stage}_verdicts.csv", verdicts)
    frame = pl.read_csv(RES / f"{stage}_bands.csv")
    assert frame.height == len(bands)
    assert frame.select(pl.struct(["walker", "seed", "arm", "a"]).n_unique()).item() == len(bands)

    v = {r["walker"]: r for r in verdicts}
    if stage == "calibration":
        passed = (
            all(r["status"] == "complete" for r in runs)
            and v["rotor"]["complete"] == 6 and v["rw"]["complete"] == 6
            and v["rotor"]["late_fast_bands"] == 0 and v["rw"]["late_fast_bands"] == 0
            and -0.15 <= v["rotor"]["g_slope"] <= 0.10
            and v["rw"]["g_slope"] <= -0.30
            and v["rw"]["final_box"] > 1.25
        )
        write_same(RES / "calibration_gate.txt", "PASS\n" if passed else "FAIL\n")
        if not passed:
            raise RuntimeError("calibration gate failed; target stage remains blocked")
        return

    counts = [start_counts(d) for _, d in complete.get(TARGET, [])]
    p = pooled(counts)
    comp = [start_counts(d) for _, d in complete.get(COMPARATOR, [])]
    ok_t = len(counts) >= 14
    ok_c = len(comp) >= 7
    total = lambda key: sum(c[key] for c in counts)

    def verdict(ok, value):
        return ("pass" if value else "fail") if ok else "inconclusive"

    preds = [
        ("P1", verdict(ok_t and total("transitions") > 0 and total("established") > 0,
                       total("entered_by_17") >= 4 and p["persistence"] >= 0.90 and p["abandonment"] >= 0.90)),
        ("P2", verdict(ok_t and total("established") > 0, p["ordering"] >= 0.80)),
        ("P3", verdict(ok_t and ok_c, sum(c["entered"] for c in comp) <= 1
                       and v[TARGET]["entered_fraction"] > v[COMPARATOR]["entered_fraction"])),
        ("P4", verdict(ok_t and math.isfinite(p["balanced_difference"]),
                       p["balanced_L"] > p["balanced_E"] and p["false_positive_L"] <= 1)),
    ]

    measurements = []

    def add(name, x, n):
        lo, hi = wilson(x, n)
        measurements.append({"measure": name, "x": int(x), "n": int(n), "fraction": ratio(x, n),
                             "ci_low": lo, "ci_high": hi})

    add("entered_by_17", total("entered_by_17"), len(counts))
    add("final_fast", total("final"), len(counts))
    add("persistence_bands", total("persisted"), total("transitions"))
    add("abandonment_bands", total("abandoned"), total("established"))
    add("ordering_bands", total("ordered"), total("established"))
    for predictor in ["E", "L"]:
        add(f"{predictor}_true_positive", sum(c[predictor] and c["final"] for c in counts), sum(c["final"] for c in counts))
        add(f"{predictor}_false_positive", sum(c[predictor] and not c["final"] for c in counts), sum(not c["final"] for c in counts))
        add(f"{predictor}_correct", sum(c[predictor] == c["final"] for c in counts), len(counts))

    branch_ok = True
    branch_frac = {}
    pairs_out = []
    for arm in ["fast_defect", "mixed_defect"]:
        eligible = [(seed, arms) for (name, seed), arms in all_runs.items() if name == TARGET and arm in arms]
        done = []
        for seed, arms in eligible:
            b, x = arms["base"], arms[arm]
            both = b["status"]["status"] == "complete" and x["status"]["status"] == "complete"
            edit_k = next(k for k in x["bands"] if x["bands"][k]["edit"] >= 0)
            pairs_out.append({
                "seed": seed, "arm": arm, "edit_k": edit_k,
                "base_status": b["status"]["status"], "branch_status": x["status"]["status"],
                "base_next_fast": b["bands"][edit_k + 1]["fast"] if edit_k + 1 in b["bands"] else "",
                "branch_next_fast": x["bands"][edit_k + 1]["fast"] if edit_k + 1 in x["bands"] else "",
                "base_final_fast": b["bands"][18]["fast"] if 18 in b["bands"] else "",
                "branch_final_fast": x["bands"][18]["fast"] if 18 in x["bands"] else "",
                "base_final_s": b["bands"][18]["s"] if 18 in b["bands"] else float("nan"),
                "branch_final_s": x["bands"][18]["s"] if 18 in x["bands"] else float("nan"),
            })
            if both:
                done.append((seed, b["bands"], x["bands"]))
        branch_ok = branch_ok and len(eligible) >= 3 and len(done) >= 0.8 * len(eligible) and len(done) > 0
        xfast = sum(x[18]["fast"] for _, _, x in done)
        branch_frac[arm] = ratio(xfast, len(done))
        add(arm + "_final_fast", xfast, len(done))
        add(arm + "_baseline_final_fast", sum(b[18]["fast"] for _, b, _ in done), len(done))
        add(arm + "_eligible_completed", len(done), len(eligible))
    preds.append(("P5", verdict(branch_ok, branch_frac["fast_defect"] >= 2 / 3
                               and branch_frac["fast_defect"] > branch_frac["mixed_defect"])))

    rng = np.random.default_rng(20270101)
    keys = ["persistence", "ordering", "balanced_difference"]
    samples = {key: [] for key in keys}
    if counts:
        for _ in range(4000):
            sample = pooled([counts[i] for i in rng.integers(0, len(counts), size=len(counts))])
            for key in keys:
                if math.isfinite(sample[key]):
                    samples[key].append(sample[key])
    boot = []
    for key in keys:
        lo, hi = interval(samples[key])
        boot.append({"measure": key, "estimate": p[key], "ci_low": lo, "ci_high": hi,
                     "undefined_resamples": 4000 - len(samples[key])})
    for key in ["balanced_E", "balanced_L", "abandonment", "false_positive_L"]:
        boot.append({"measure": key, "estimate": p[key], "ci_low": float("nan"), "ci_high": float("nan"),
                     "undefined_resamples": ""})

    save_csv(RES / "target_predictions.csv", [{"prediction": a, "verdict": b} for a, b in preds])
    save_csv(RES / "target_measurements.csv", measurements)
    save_csv(RES / "target_bootstrap.csv", boot)
    if pairs_out:
        save_csv(RES / "target_interventions.csv", pairs_out)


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
                "PROPTEST_RNG_SEED": "20270101", "POLARS_MAX_THREADS": "1"})
    with prov.open("w") as f:
        f.write(f"start_utc {stamp}\nhead {head}\n")
        f.write("command " + shlex.join(["uv", "run", "--frozen", "--offline", *sys.argv]) + "\n")
        f.write(f"script {Path(__file__).name}\nsha256sum {sha(__file__)}\n")
        for p in [ROOT / "examples" / f"{EXAMPLE}.rs", EXP / "specs.csv", ROOT / "Cargo.lock", ROOT / "uv.lock"]:
            f.write(f"sha256 {sha(p)} {p.relative_to(ROOT)}\n")
        f.write("environment RAYON_NUM_THREADS=4 RUST_TEST_THREADS=4 PROPTEST_RNG_SEED=20270101 POLARS_MAX_THREADS=1\n")
        f.write("parameters cap=1000000000 first_A=2^10 last_A=2^18\n")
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
            # The registration and the executing code must already be committed.
            for p in [EXP / "README.md", EXP / "specs.csv", Path(__file__).resolve(),
                      ROOT / "examples" / f"{EXAMPLE}.rs"]:
                rel = str(p.relative_to(ROOT))
                assert git("ls-files", "--", rel).strip(), f"uncommitted input: {rel}"
                assert not git("status", "--porcelain", "--", rel).strip(), f"modified input: {rel}"
            if stage == "target":
                assert (RES / "calibration_gate.txt").read_text().strip() == "PASS"
                for name in ["calibration_gate.txt", "calibration_verdicts.csv"]:
                    rel = str((RES / name).relative_to(ROOT))
                    assert git("ls-files", "--", rel).strip(), f"uncommitted calibration: {rel}"
                    assert not git("status", "--porcelain", "--", rel).strip()
            analytic = analytic_checks()
            f.write(analytic)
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
