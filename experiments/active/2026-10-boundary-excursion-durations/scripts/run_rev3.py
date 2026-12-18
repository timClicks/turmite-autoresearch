"""Run a registered stage from the root. See the Revision 3 recipe in README."""
import argparse
import csv
import hashlib
import io
import json
import os
import platform
import subprocess
import sys
import tempfile
import time
from collections import defaultdict
from pathlib import Path

from time_weighted import EXP, RES, SEEDS, panel, save, summarize, synthetic

ROOT = Path(__file__).resolve().parents[4]
SCRATCH = EXP / "scratch/rev3"
REGISTERED = "d3e31262"
SYN = RES / "rev3_synthetic.json"
CAL = RES / "rev3_calibration.json"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run_one(binary, spec, fingerprint):
    key = spec.replace(":", "-").replace("@", "-")
    marker = SCRATCH / (key + ".done")
    if marker.exists():
        cached = json.loads(marker.read_text())
        if cached["fingerprint"] == fingerprint:
            return cached["rows"]
    with tempfile.TemporaryDirectory(dir=SCRATCH) as tmp:
        exact, windows = (Path(tmp) / n for n in ["exact.csv", "windows.csv"])
        with windows.open("wb") as f:
            subprocess.run([binary, "24", "8192", "--check", "--exact", exact],
                           input=(spec + "\n").encode(), stdout=f, check=True, timeout=3600)
        rows = summarize(windows, exact, spec)
    part = marker.with_suffix(".tmp")
    save(part, {"fingerprint": fingerprint, "rows": rows})
    part.replace(marker)
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=["synthetic", "calibration", "confirmation"])
    parser.add_argument("--binary", type=Path)
    args = parser.parse_args()
    if args.stage == "synthetic":
        result = synthetic()
        save(SYN, result)
        print({p: result[p]["verdict"] for p in ("1", "2", "1.5")})
        return
    if not json.loads(SYN.read_text())["pass"]:
        sys.exit("Synthetic gate closed")
    if args.stage == "confirmation" and not json.loads(CAL.read_text())["pass"]:
        sys.exit("Walker gate closed")
    SCRATCH.mkdir(parents=True, exist_ok=True)
    binary = args.binary.resolve(strict=True)
    os.environ["RAYON_NUM_THREADS"] = "1"
    fingerprint = [sha(p) for p in (binary, Path(__file__), EXP / "scripts/time_weighted.py")]
    cutoff = time.monotonic() + 3600  # one thread, at most one hour per stage
    def smoke(specs, mutant=False):
        cmd = [binary, "14", "512", "--check", "--exact", SCRATCH / "smoke.csv"]
        if mutant:
            cmd.append("--mutant")
        return subprocess.run(cmd, input=specs.encode(), capture_output=True)
    smoke("rw:7\nrotor:7\neden:7\nidla:7\nmf:7\n").check_returncode()
    mutant = smoke("rw:7\n", True)
    if mutant.returncode == 0 or b"failed: window k=9" not in mutant.stderr:
        raise RuntimeError("boundary mutant did not fail at the expected oracle")
    if args.stage == "calibration":
        specs = [f"{kind}:{seed}" for kind in ("eden", "idla", "mf") for seed in SEEDS]
    else:
        specs = [s for s in (RES/"reserved_confirmation_specs.txt").read_text().splitlines()
                 if s and not s.startswith("#")]
        if len(specs) != 12 or len(set(specs)) != 12:
            raise ValueError("Reserved file must match the twelve original starts")
        by_rule = defaultdict(set)
        for spec in specs:
            rule, seed = spec.split("@")
            by_rule[rule].add(seed)
        if len(by_rule) != 6 or any(len(seeds) != 2 for seeds in by_rule.values()):
            raise ValueError("Expected two reserved starts per rule")
    groups = defaultdict(dict)
    flat = []
    for spec in specs:
        if time.monotonic() >= cutoff:
            sys.exit("Stage time budget exhausted")
        print(spec, flush=True)
        kind, seed = spec.replace("@", ":").split(":")
        for launch, rows in run_one(binary, spec, fingerprint).items():
            group = kind + ("/" + launch if kind == "idla" else "")
            groups[group][seed] = rows
            for w in rows:
                row = {k: v for k, v in w.items() if k != "quantiles"}
                for tag, vals in zip(["point", "lower", "upper"], w["quantiles"]):
                    row.update({f"{tag}_{q}": v for q, v in zip([25, 50, 75], vals)})
                flat.append({"spec": spec, "launch": launch, **row})
    output = RES / ("rev3_" + args.stage)
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=list(flat[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(flat)
    output.with_suffix(".csv").write_bytes(buf.getvalue().encode())
    results = {kind: panel(seeds, kind == "eden" or kind.startswith("idla/"))
               for kind, seeds in sorted(groups.items())}
    if args.stage == "confirmation":
        for kind, result in results.items():
            if len(groups[kind]) != 8:
                result["two_start_diagnostic"] = result["verdict"]
                result["verdict"] = "insufficient reserved seeds"
    verdicts = {k: v["verdict"] for k, v in results.items()}
    report = {"panels": results, "verdicts": verdicts}
    if args.stage == "calibration":
        report["pass"] = all(verdicts[k] == expected for k, expected in
                             [("eden", "2"), ("idla/boundary", "2"), ("mf", "1")])
    else:
        report["common"] = next((p for p, other in [("1", "2"), ("2", "1")]
                                 if list(verdicts.values()).count(p) >= 4
                                 and other not in verdicts.values()), "mixed or unresolved")
    save(output.with_suffix(".json"), report)
    save(RES / (output.name + "_recipe.json"), {
        "registration": REGISTERED, "code_at_run": subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        "sha256_binary_driver_analysis": fingerprint, "sha256_windows": sha(output.with_suffix(".csv")),
        "specs": specs, "grid": 8192, "max_log2": 24, "threads": 1, "check": True,
        "python": sys.version, "platform": platform.platform(),
        "rustc": subprocess.check_output(["rustc", "--version"], text=True).strip(),
        "cargo": subprocess.check_output(["cargo", "--version"], text=True).strip(),
        "args": ["uv","run","--frozen","python",str(Path(__file__).relative_to(ROOT).as_posix()),
                 args.stage,"--binary",str(binary.relative_to(ROOT).as_posix())
                 if binary.is_relative_to(ROOT) else str(binary)]})
    print(verdicts, report.get("pass", report.get("common")))


if __name__ == "__main__":
    main()

