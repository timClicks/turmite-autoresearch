"""Run and score the registered large-area RLRLRLLL drift study.

Usage: uv run --frozen --offline experiments/active/2026-12-rlrlrlll-large-area/scripts/study.py oracle|calibration|target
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



PREV = ROOT / "experiments/active/2026-12-ranked-local-times/results/target_summary.csv"
PREV_SHA = "7f567c9cf4ce36bf41a3dafd723e1a124dc5ace18311a304f3b2a65d5b8be6bf"
EARLY = list(range(12, 18))
LATE = list(range(17, 22))
FORECAST_K = list(range(18, 22))
FROZEN = {
    "flat": 0.23660542521233333,
    "power_intercept": -0.1600231888202062,
    "power_slope": -0.11209631836613734,
    "log": 4.176898129033655,
    "corr_const": 0.15679009691920937,
    "corr_coef": 1.598194985840929,
}


def fit_previous():
    assert sha(PREV) == PREV_SHA
    rows = [r for r in csv.DictReader(PREV.open()) if r["walker"] == "RLRLRLLL" and int(math.log2(int(r["a"]))) in EARLY]
    rows.sort(key=lambda r: int(r["a"]))
    k = np.array([math.log2(int(r["a"])) for r in rows])
    g = np.array([float(r["g_mean"]) for r in rows])
    s, b = np.polyfit(k, np.log2(g), 1)
    x = np.column_stack([np.ones(len(k)), 2 ** (-k / 4)])
    c = np.linalg.lstsq(x / g[:, None], np.ones(len(k)), rcond=None)[0]
    return {"flat": float(g[-1]), "power_intercept": float(b), "power_slope": float(s),
            "log": float(np.exp(np.mean(np.log(g * k)))),
            "corr_const": float(c[0]), "corr_coef": float(c[1])}


def forecast(name, ks):
    k = np.asarray(ks, dtype=float)
    f = FROZEN
    if name == "flat":
        return np.full(len(k), f["flat"])
    if name == "power":
        return 2 ** (f["power_intercept"] + f["power_slope"] * k)
    if name == "log":
        return f["log"] / k
    if name == "correction":
        return f["corr_const"] + f["corr_coef"] * 2 ** (-k / 4)
    raise ValueError(name)


def slope(ks, values):
    x = np.asarray(ks, dtype=float)
    y = np.asarray(values, dtype=float)
    if np.any(y <= 0) or not np.all(np.isfinite(y)):
        return float("nan")
    x = x - x.mean()
    return float(np.dot(x, np.log2(y)) / np.dot(x, x))


def classify(s):
    if not math.isfinite(s):
        return "undefined"
    if s >= -0.035:
        return "flattened"
    if s >= -0.095:
        return "slowing decline"
    return "steep continuing decline"


def errors(means):
    y = np.asarray(means, dtype=float)
    out = {}
    for name in ["flat", "power", "log", "correction"]:
        if np.any(y <= 0) or not np.all(np.isfinite(y)):
            out[name] = float("nan")
        else:
            out[name] = float(np.sqrt(np.mean(np.log(y / forecast(name, FORECAST_K)) ** 2)))
    return out


def analytic_checks():
    fitted = fit_previous()
    for key, value in FROZEN.items():
        assert abs(fitted[key] - value) <= 1e-9 * max(abs(value), 1e-12), (key, fitted[key], value)
    k = np.array(LATE, dtype=float)
    curves = {
        "constant": (np.full(len(k), 0.2), 0.0, "flattened"),
        "power": (0.2 * 2 ** (-0.125 * (k - 17)), -0.125, "steep continuing decline"),
        "random-walk-like": (0.2 * 2 ** (-0.4 * (k - 17)), -0.4, "steep continuing decline"),
    }
    lines = []
    for name, (y, expected, category) in curves.items():
        got = slope(k, y)
        assert abs(got - expected) < 1e-9 and classify(got) == category
        lines.append(f"{name}: slope={got:.12f} category={classify(got)}")
    logy = forecast("log", k)
    got = slope(k, logy)
    assert classify(got) == "slowing decline"
    # Independent closed form for the inverse-log fixture.
    expected = float(np.polyfit(k, np.log2(FROZEN["log"] / k), 1)[0])
    assert abs(got - expected) < 1e-9
    lines.append(f"inverse logarithm: slope={got:.12f} category={classify(got)}")
    for name in ["flat", "power", "log", "correction"]:
        e = errors(forecast(name, FORECAST_K))
        assert e[name] < 1e-12
        assert all(e[name] < e[other] for other in e if other != name)
        lines.append(f"forecast fixture {name}: " + " ".join(f"{a}={b:.6f}" for a, b in e.items()))
    assert classify(-0.035) == "flattened" and classify(-0.095) == "slowing decline"
    assert math.isnan(slope(k, np.zeros(len(k))))
    return "\n".join(lines) + "\n"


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


def analyse(stage):
    specs = [r for r in csv.DictReader((EXP / "specs.csv").open()) if r["stage"] == stage]
    bands, runs = [], []
    data = {}
    for spec in specs:
        name, seed = spec["walker"], int(spec["seed"])
        stem = f"{name}_{seed}"
        path = RES / stage / f"{stem}.csv"
        assert (RES / stage / f"{stem}.done").exists(), stem
        lines = path.read_text().splitlines()
        status = dict(item.split("=") for item in lines[-1][2:].split(","))
        parsed = {}
        for r in csv.DictReader(lines[:-1]):
            d = {"walker": r["walker"], "seed": int(r["seed"])}
            assert d["walker"] == name and d["seed"] == seed
            for key in ["a", "tau_start", "tau_end", "duration"]:
                d[key] = int(r[key])
            for m in METRICS:
                d[m] = float(r[m])
            assert d["tau_end"] - d["tau_start"] == d["duration"]
            assert abs(d["g"] - d["duration"] / d["a"] ** 1.5) < 1e-10
            bands.append(d)
            parsed[int(math.log2(d["a"]))] = d
        if status["status"] == "complete":
            assert sorted(parsed) == list(range(10, 22))
            data.setdefault(name, []).append((seed, parsed))
        runs.append({"walker": name, "seed": seed, "status": status["status"],
                     "steps": int(status["steps"]), "area": int(status["area"]), "bands": len(parsed)})

    summary, verdicts, individual = [], [], []
    boot = {}
    rng = np.random.default_rng(20261231)
    walkers = list(dict.fromkeys(s["walker"] for s in specs))
    for name in walkers:
        own = data.get(name, [])
        n = len(own)
        total = sum(s["walker"] == name for s in specs)
        arrays = {m: np.array([[d[k][m] for k in range(10, 22)] for _, d in own], dtype=float).reshape(n, 12)
                  for m in METRICS}

        def col(m, k):
            return arrays[m][:, k - 10]

        for k in range(10, 22):
            if n:
                row = {"walker": name, "a": 2 ** k, "starts": n}
                for m in METRICS:
                    row[m + "_mean"] = float(col(m, k).mean())
                    row[m + "_sd"] = sd(col(m, k))
                summary.append(row)

        alphas = []
        for i, (seed, d) in enumerate(own):
            alpha = 4 / math.log2(d[21]["tau_start"] / d[17]["tau_start"])
            alphas.append(alpha)
            row = {"walker": name, "seed": seed}
            for m in ["g", "b", "u0"]:
                row[m + "_early_slope"] = slope(EARLY, [d[k][m] for k in EARLY])
                row[m + "_late_slope"] = slope(LATE, [d[k][m] for k in LATE])
            row.update({"g_final": d[21]["g"], "o_final": d[21]["o"], "z_final": d[21]["z"],
                        "n_final": d[21]["n"], "box_final": d[21]["box"], "alpha": alpha})
            individual.append(row)

        row = {"walker": name, "complete": n, "total": total}
        for m in ["g", "b", "u0"]:
            for label, window in [("early", EARLY), ("late", LATE)]:
                row[f"{m}_{label}_slope"] = (
                    slope(window, [col(m, k).mean() for k in window]) if n else float("nan"))
            row[m + "_late_individual_sd"] = sd(
                [r[m + "_late_slope"] for r in individual if r["walker"] == name])
        row["g_late_negative_starts"] = sum(
            r["g_late_slope"] < 0 for r in individual if r["walker"] == name)
        row["o_final"] = float(col("o", 21).mean()) if n else float("nan")
        row["alpha_mean"] = float(np.mean(alphas)) if n else float("nan")
        row["alpha_sd"] = sd(alphas)
        row["alpha_bias_from_2_3"] = float(np.mean(alphas) - 2 / 3) if n else float("nan")
        e = errors([col("g", k).mean() for k in FORECAST_K]) if n else {
            x: float("nan") for x in ["flat", "power", "log", "correction"]}
        for model, value in e.items():
            row["forecast_error_" + model] = value
        if n:
            late = np.column_stack([col("g", k) for k in LATE])
            samples = []
            for _ in range(4000):
                samples.append(slope(LATE, late[rng.integers(0, n, size=n)].mean(axis=0)))
            boot[name] = np.array(samples)
        else:
            boot[name] = np.array([])
        lo, hi = interval(boot[name])
        row["g_late_ci_low"], row["g_late_ci_high"] = lo, hi
        category = classify(row["g_late_slope"])
        row["category"] = category
        row["category_resolved"] = bool(
            math.isfinite(lo) and classify(lo) == category and classify(hi) == category)
        verdicts.append(row)

    save_csv(RES / f"{stage}_bands.csv", bands)
    save_csv(RES / f"{stage}_runs.csv", runs)
    if summary:
        save_csv(RES / f"{stage}_summary.csv", summary)
        save_csv(RES / f"{stage}_individual.csv", individual)
    save_csv(RES / f"{stage}_verdicts.csv", verdicts)
    if bands:
        frame = pl.read_csv(RES / f"{stage}_bands.csv")
        assert frame.height == len(bands)
        assert frame.select(pl.struct(["walker", "seed", "a"]).n_unique()).item() == len(bands)

    v = {r["walker"]: r for r in verdicts}
    if stage == "calibration":
        passed = (
            all(r["status"] == "complete" for r in runs)
            and v["rotor"]["complete"] == 6 and v["rw"]["complete"] == 6
            and -0.06 <= v["rotor"]["g_late_slope"] <= 0.06
            and v["rw"]["g_late_slope"] <= -0.30
        )
        write_same(RES / "calibration_gate.txt", "PASS\n" if passed else "FAIL\n")
        if not passed:
            raise RuntimeError("calibration gate failed; target stage remains blocked")
        return

    t, c = v["RLRLRLLL"], v["RLRLRRL"]
    cal = {r["walker"]: r for r in csv.DictReader((RES / "calibration_verdicts.csv").open())}
    rotor = float(cal["rotor"]["g_late_slope"])
    ok_t, ok_c = t["complete"] >= 7, c["complete"] >= 7

    def verdict(ok, value):
        return ("pass" if value else "fail") if ok else "inconclusive"

    preds = [
        ("P1", verdict(ok_t, t["g_late_slope"] < -0.035 and t["g_late_negative_starts"] >= 6)),
        ("P2", verdict(ok_t, t["forecast_error_log"] < t["forecast_error_flat"]
                       and t["forecast_error_log"] < t["forecast_error_power"])),
        ("P3", verdict(ok_t, t["b_late_slope"] < 0 and t["u0_late_slope"] < 0 and t["o_final"] >= 0.5)),
        ("P4", verdict(ok_t and ok_c,
                       t["g_late_slope"] - c["g_late_slope"] <= -0.02
                       and t["g_late_slope"] < rotor)),
    ]
    save_csv(RES / "target_predictions.csv", [{"prediction": p, "verdict": x} for p, x in preds])

    diff = t["g_late_slope"] - c["g_late_slope"]
    lo, hi = (interval(boot["RLRLRLLL"] - boot["RLRLRRL"])
              if len(boot["RLRLRLLL"]) and len(boot["RLRLRRL"]) else (float("nan"), float("nan")))
    save_csv(RES / "target_contrast.csv", [{
        "contrast": "RLRLRLLL minus RLRLRRL late G slope", "difference": diff,
        "ci_low": lo, "ci_high": hi,
        "rotor_difference": t["g_late_slope"] - rotor}])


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
                "PROPTEST_RNG_SEED": "20261231", "POLARS_MAX_THREADS": "1"})
    with prov.open("w") as f:
        f.write(f"start_utc {stamp}\nhead {head}\n")
        f.write("command " + shlex.join(["uv", "run", "--frozen", "--offline", *sys.argv]) + "\n")
        f.write(f"script {Path(__file__).name}\nsha256sum {sha(__file__)}\n")
        for p in [ROOT / "examples" / f"{EXAMPLE}.rs", EXP / "specs.csv", PREV, ROOT / "Cargo.lock", ROOT / "uv.lock"]:
            f.write(f"sha256 {sha(p)} {p.relative_to(ROOT)}\n")
        f.write("environment RAYON_NUM_THREADS=4 RUST_TEST_THREADS=4 PROPTEST_RNG_SEED=20261231 POLARS_MAX_THREADS=1\n")
        f.write("parameters cap=4000000000 first_A=2^10 last_A=2^21\n")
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
