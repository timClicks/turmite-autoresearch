"""Revision 4. Registered protocol 4300c45c. Run controls, then ants."""
import argparse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
import csv
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import tempfile
from threading import Lock

from time_weighted import EXP, RES, panel, save, summarize, synthetic

ROOT = Path(__file__).resolve().parents[4]
REG = "4300c45ca52717fb7b065caa4481a41baf672f8e"
RULES = ("RLLLLRLR", "RLLLRLRL", "RLLLRRLL", "RLLLLRRR", "RLLRLLL", "RLLRLLLL")
HORIZONS = (26, 28, 30, 32)
GRIDS = (8192, 16384, 32768)
SCRATCH = EXP / "scratch/rev4"
LARGE_GRID = Lock()


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def support(rows):
    keep = [w for w in rows if not w["escaped"] and w["L"] >= 4 and w["n"] >= 200
            and w["missing"] <= 0.10 * w["exposure"]]
    widths = [w["L"] for w in keep]
    span = max(widths) / min(widths) if widths else 0
    return {"retained": len(keep), "min_L": min(widths, default=None),
            "max_L": max(widths, default=None), "span": span,
            "pass": len(keep) >= 4 and span >= 3}


def measure(binary, spec, k, grid, folder):
    exact, windows = folder/"exact.csv", folder/"windows.csv"
    args = [binary, str(k), str(grid), "--check", "--exact", exact]
    def invoke(command):
        with windows.open("wb") as output:
            return subprocess.run(command, input=(spec+"\n").encode(),
                                  stdout=output, stderr=subprocess.PIPE)
    proc = invoke(args)
    if proc.returncode:
        if b"window count" not in proc.stderr:
            raise RuntimeError(proc.stderr.decode(errors="replace"))
        args.remove("--check")
        invoke(args).check_returncode()
        with windows.open() as f:
            flags = [r["escaped"] for r in csv.DictReader(f)]
        if not flags or set(flags) != {"true"}:
            raise RuntimeError("Window count failure without a verified escape: " + spec)
        return {"escaped": True, "rows": {}}
    rows = summarize(windows, exact, spec, band=(12, k))
    if any(w["escaped"] for w in rows["boundary"]):
        return {"escaped": True, "rows": {}}
    if [w["k"] for w in rows["boundary"]] != list(range(12, k+1)):
        raise RuntimeError("Missing octave for " + spec)
    return {"escaped": False, "rows": rows}


def trajectory(binary, fingerprint, spec):
    folder = SCRATCH / fingerprint / spec.replace(":", "-").replace("@", "-")
    folder.mkdir(parents=True, exist_ok=True)
    attempts = []
    baseline = None
    for k in HORIZONS:
        for grid in GRIDS:
            done = folder / f"{k}-{grid}.done"
            if not done.exists():
                with tempfile.TemporaryDirectory(dir=folder) as tmp:
                    if grid > GRIDS[0]:
                        with LARGE_GRID:
                            data = measure(binary, spec, k, grid, Path(tmp))
                    else:
                        data = measure(binary, spec, k, grid, Path(tmp))
                save(done.with_suffix(".tmp"), data)
                done.with_suffix(".tmp").replace(done)
            data = json.loads(done.read_bytes())
            rows = data["rows"]
            state = support(rows.get("boundary", []))
            attempts.append(dict(k=k, grid=grid, escaped=data["escaped"], **state))
            if not data["escaped"]:
                break
        if baseline is None:
            baseline = rows
        if state["pass"] or data["escaped"]:
            break
    print(spec, "k", k, "span", round(state["span"], 3), "windows", state["retained"], flush=True)
    return {"spec": spec, "attempts": attempts, "first": baseline, "last": rows}


def classify(by_seed, compact, expected):
    assert len(by_seed) == expected
    result = panel(by_seed, compact)
    for seed, rows in by_seed.items():
        s = support(rows)
        result["seeds"][str(seed)]["width_support"] = s
        if not s["pass"]:
            result["verdict"] = "insufficient support"
    return result


def outputs(name, records, fingerprint, binary, source_hashes):
    groups = {"first": defaultdict(dict), "last": defaultdict(dict)}
    ledger, flat = {}, []
    for r in records:
        kind, seed = r["spec"].replace("@", ":").split(":")
        ledger[r["spec"]] = r["attempts"]
        for stage, bins in groups.items():
            for launch in (["boundary", "centre"] if kind == "idla" else ["boundary"]):
                rows = r[stage].get(launch, [])
                group = kind + "/" + launch if kind == "idla" else kind
                bins[group][seed] = rows
                if stage == "last":
                    for w in rows:
                        row = dict(spec=r["spec"], launch=launch)
                        row.update({k:v for k,v in w.items() if k != "quantiles"})
                        for metric, vals in zip(("point","lower","upper"), w["quantiles"]):
                            row.update({f"{metric}_{q}":v for q,v in zip((25,50,75),vals)})
                        flat.append(row)
    report = {"attempts": ledger, "fingerprint": fingerprint}
    for stage, groups_at_stage in groups.items():
        verdicts = {}
        report[stage] = {}
        for kind, by_seed in sorted(groups_at_stage.items()):
            compact = kind == "eden" or kind.startswith("idla/")
            result = classify(by_seed, compact, 4 if name == "controls" else 8)
            report[stage][kind] = result
            verdicts[kind] = result["verdict"]
        if name == "ants":
            report["family_"+stage] = next((p for p, alt in [("1","2"),("2","1")]
                                            if list(verdicts.values()).count(p) >= 4
                                            and alt not in verdicts.values()), "mixed or unresolved")
        else:
            report["pass_"+stage] = all(verdicts[k] == v for k,v in
                                        [("eden","2"), ("idla/boundary","2"), ("mf","1")])
        print(stage, verdicts, flush=True)
    base = RES / ("rev4_" + name)
    with base.with_suffix(".csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(flat[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(flat)
    save(base.with_suffix(".json"), report)
    save(RES / f"rev4_{name}_recipe.json", {
        "registration": REG, "code": subprocess.check_output(
            ["git","rev-parse","HEAD"], cwd=ROOT, text=True).strip(),
        "source_and_binary_sha256": source_hashes, "inputs": [r["spec"] for r in records],
        "result_hashes": {ext: digest(base.with_suffix(ext)) for ext in [".csv",".json"]},
        "command": ["uv","run","--frozen","python",Path(__file__).relative_to(ROOT).as_posix(),
                    name,"--binary",os.path.relpath(binary, ROOT)],
        "platform":platform.platform(), "python":sys.version, "rayon_threads":1, "workers":2,
        "rustc":subprocess.check_output(["rustc","--version"], text=True).strip(),
        "driver_flags":["K","GRID","--check","--exact","scratch histogram"]})
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=["controls","ants"])
    parser.add_argument("--binary", type=Path, required=True)
    args = parser.parse_args()
    binary = args.binary.resolve(strict=True)
    os.environ["RAYON_NUM_THREADS"] = "1"
    manifest = RES / "rev4_specs.txt"
    specs = manifest.read_text().splitlines()
    if specs != [f"{r}@{s}" for r in RULES for s in range(2026120501,2026120509)]:
        raise ValueError("Manifest mismatch")
    hashes = {path.name:digest(path) for path in (binary, Path(__file__),
              EXP/"scripts/time_weighted.py", manifest)}
    fingerprint = hashlib.sha256(json.dumps(hashes, sort_keys=True).encode()).hexdigest()
    SCRATCH.mkdir(parents=True, exist_ok=True)
    if args.stage == "controls":
        planted = synthetic()
        save(RES/"rev4_synthetic.json", planted)
        if not planted["pass"]:
            sys.exit("Synthetic gate failed")
        with tempfile.TemporaryDirectory(dir=SCRATCH) as folder:
            smoke = [binary,"14","512","--check","--exact",str(Path(folder)/"exact.csv")]
            subprocess.run(smoke, input=b"rw:7\nrotor:7\neden:7\nidla:7\nmf:7\n",
                           stdout=subprocess.DEVNULL, check=True)
            mutant = subprocess.run(smoke + ["--mutant"], input=b"rw:7\n", capture_output=True)
            if not mutant.returncode or b"failed: window k=9" not in mutant.stderr:
                raise RuntimeError("Boundary mutant failed to trigger the expected oracle")
        specs = [f"{w}:{s}" for w in ("eden","idla","mf") for s in range(2026120551,2026120555)]
    else:
        gate = json.loads((RES/"rev4_controls.json").read_bytes())
        if gate["fingerprint"] != fingerprint or not gate["pass_last"]:
            sys.exit("Calibration gate closed")
    with ThreadPoolExecutor(max_workers=2) as pool:
        records = list(pool.map(lambda s: trajectory(binary, fingerprint, s), specs))
    outputs(args.stage, records, fingerprint, binary, hashes)


if __name__ == "__main__":
    main()

