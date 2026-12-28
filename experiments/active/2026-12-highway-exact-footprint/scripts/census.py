"""Paired highway certificates on the registered confirmed_v2 panel. See README."""
import argparse
import csv
import json
import subprocess
import sys
import tempfile
import time
import traceback
from concurrent.futures import ProcessPoolExecutor
from datetime import UTC, datetime
from hashlib import sha256
from pathlib import Path

import hwy
from anchor import DECIDE, load_decide
from check_exceptions import RULE, controls, sha
from colour_exceptions import generate

ROOT = Path(__file__).resolve().parents[4]
EXP = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "experiments/archive"
INPUT = ARCHIVE / "2026-10-census-sweeps/results/confirmed_v2.csv"
OLD = ARCHIVE / "2026-10-highway-decider/results/decide_all.csv"
DECIDER = load_decide()


def read_csv(path):
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write_csv(path, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def manifest(out):
    assert sha(INPUT) == "3e60c6bf241ea60a4bdbec8c2b4e49699bf4e79e2b133c9e62c032464c6724d8"
    assert sha(OLD) == "d8eff1e3c6a121441f6a64b46062673ca2ad4fa45f395a31e9160c3c9423ccb2"
    old = read_csv(OLD)
    at3 = {r["rule"]: r for r in old if r["K"] == "3"}
    first = {}
    for r in old:
        if r["K"].isdigit() and r["ok"] == "True":
            first[r["rule"]] = min(first.get(r["rule"], 300), int(r["K"]))
    specs, rows = [], []
    for r in read_csv(INPUT):
        rule = r["rule"]
        assert r["confirmed"] in ("true", "false")
        use = r["confirmed"] == "true"
        rows.append(dict(**r, decision="include" if use else "outside confirmed panel"))
        if use:
            p, dx, dy, onset = (int(r[key]) for key in ("period", "dx", "dy", "onset"))
            ref = at3[rule]
            assert (p, dx, dy, onset) == tuple(int(ref[key]) for key in ("P", "dx", "dy", "onset"))
            assert set(rule) <= set("LR") and p > 0 and (dx or dy)
            bound = 38 if rule == RULE else first[rule]
            assert 3 <= bound <= 100
            specs.append((rule, p, dx, dy, onset, bound, ref["clause"]))
    assert len(specs) == 571 and {s[0] for s in specs} == set(at3) == set(first)
    assert len(at3) == 571
    write_csv(out / "manifest.csv", rows)
    return specs


def scan(spec, binary, folder):
    rule, p, dx, dy, onset, upper, clause3 = spec
    v = (dx, dy)
    times = [onset + k*p for k in range(upper+1)]
    cmd = [binary, rule, ",".join(map(str, times)), str(p), "8192", folder]
    proc = subprocess.run(cmd, check=True, capture_output=True, text=True, timeout=180)
    if proc.stderr:
        raise RuntimeError(proc.stderr)
    steps, traces, certificates, method_b = [], [], [], []
    for k, t in enumerate(times):
        file = folder / f"dump_{t}.txt"
        d = DECIDER.load(file)
        assert (d["rule"], d["t"], d["p"]) == (rule, t, p)
        board, pose = d["cells"], d["ant"]
        if k:
            assert (board, pose) == (after, end)
        strip = DECIDER.decide(d, p, v)
        assert strip["oracle"]
        clause = strip.get("clause", "")
        assert strip["ok"] == (not clause)
        if k == 3:
            assert clause == clause3
        after, end, trace = hwy.run(rule, board, pose, p)
        traces.append(trace)
        closes = end == (pose[0]+dx, pose[1]+dy, pose[2])
        cert = None
        if closes:
            try:
                cert = generate(rule, board, pose, p)
            except ValueError:
                # Rejection must also follow from the independent replay below.
                pass
        certificates.append(cert)
        # For a refusal, test the local one-lap plan. Its own colours may
        # differ from the eventual word, but the turns must agree forever.
        test = None
        if clause and p <= 512:
            plan = hwy.plan_from_board(rule, board, pose, p)
            test = hwy.method_b(rule, board, plan) if plan["v"] == v else None
            assert test is not None or clause == "a"
        method_b.append(test)
        steps.append(dict(rule=rule, K=k, t=t, clause=clause or "pass",
                          oracle=1, method_b=int(test is not None), dump_sha256=sha(file)))
        if k >= 3 and strip["ok"]:
            break

    # An accepted rectangle fixes an infinite suffix. Compare every earlier
    # lap with that suffix, including the incoming heading at phase zero.
    assert steps[-1]["clause"] == "pass"
    first_strip = next(row["K"] for row in steps if row["clause"] == "pass")
    last = len(steps)-1
    stable = traces[last]
    word = [c for _, _, _, c in stable]
    positions = poses = True
    changes = []
    for k in range(last, -1, -1):
        row = steps[k]
        assert (row["clause"] == "pass") == (k >= first_strip)
        for i, ((x, y, h, c), (u, w, g, expected)) in enumerate(zip(traces[k], stable, strict=True)):
            positions &= (x+(last-k)*dx, y+(last-k)*dy) == (u, w)
            poses &= positions and h == g
            if c != expected:
                changes.append((k, i, c))
        cert = certificates[k]
        assert (cert is not None) == poses, (rule, k, "motion")
        if poses:
            assert cert["word"] == word
            assert cert["exceptions"] == [[j-k, i, c] for j, i, c in sorted(changes)]
        strict = poses and not changes
        if method_b[k] is not None:
            assert (method_b[k]["ok_position"], method_b[k]["ok_colour"]) == (poses, strict)
        row.update(positions=int(positions), pose=int(poses), strict=int(strict),
                   exceptions=len(changes) if poses else "", colours=len(set(word)), n=len(rule))
    pos, motion, exact = [next(r["K"] for r in steps if r[key]) for key in ("positions", "pose", "strict")]
    assert pos <= motion <= exact <= first_strip
    edits = [dict(rule=rule, K=k, phase=i, actual=c, stable=word[i])
             for k, i, c in sorted(changes) if k >= motion]
    if rule == RULE:
        assert first_strip == 38 and steps[3]["pose"] and word[94] == 0
        assert certificates[3]["exceptions"] == [[j, 94, 1] for j in (16, 21, 23, 24, 32, 33)]
    summary = dict(rule=rule, n=len(rule), colours=len(set(word)), period=p, dx=dx, dy=dy,
                   onset=onset, positions_K=pos, pose_K=motion, strict_K=exact, strip_K=first_strip,
                   pose_gain=first_strip-motion, strict_gain=first_strip-exact, exceptions=len(edits))
    return dict(summary=summary, steps=steps, edits=edits)


def worker(job):
    spec, binary, cache, deadline = job
    if time.monotonic() > deadline:
        raise TimeoutError("registered census budget")
    marker = cache / (spec[0] + ".done")
    if marker.is_file():
        return json.loads(marker.read_text())
    with tempfile.TemporaryDirectory(dir=cache) as folder:
        result = scan(spec, binary, Path(folder))
    if time.monotonic() > deadline:
        raise TimeoutError("registered census budget")
    tmp = marker.with_suffix(".tmp")
    tmp.write_text(json.dumps(result, sort_keys=False), encoding="utf-8")
    tmp.replace(marker)
    return result


def counts(rows):
    wins = [r for r in rows if r["pose_gain"]]
    return dict(rules=len(rows), earlier_pose=len(wins),
                strict_at_first=sum(r["exceptions"] == 0 for r in wins),
                exceptions_at_first=sum(r["exceptions"] > 0 for r in wins),
                earlier_strict=sum(r["strict_gain"] > 0 for r in rows),
                pose_periods=sum(r["pose_gain"] for r in rows),
                strict_periods=sum(r["strict_gain"] for r in rows))


def publish(results, out):
    rules = [r["summary"] for r in results]
    steps = [s for r in results for s in r["steps"]]
    edits = [e for r in results for e in r["edits"]]
    write_csv(out / "rules.csv", rules)
    write_csv(out / "steps.csv", steps)
    write_csv(out / "exceptions.csv", edits)
    strata = []
    for keys in (("colours",), ("n", "colours")):
        for key in sorted({tuple(r[x] for x in keys) for r in rules}):
            group = [r for r in rules if tuple(r[x] for x in keys) == key]
            strata.append(dict(n=key[0] if len(keys)==2 else "all", colours=key[-1], **counts(group)))
    write_csv(out / "strata.csv", strata)
    pairs = []
    for k in [0, 1, 2, 3, "all"]:
        for group in ["all", "full", "partial"]:
            selected = [s for s in steps if (k == "all" or s["K"] == k)
                        and (group == "all" or (s["n"] == s["colours"]) == (group == "full"))]
            refused = [s for s in selected if s["clause"] != "pass"]
            pairs.append(dict(K=k, alphabet=group, checked=len(selected), refused=len(refused),
                              strict=sum(s["strict"] for s in refused),
                              finite=sum(s["pose"]-s["strict"] for s in refused),
                              no_pose=sum(1-s["pose"] for s in refused),
                              positions_only=sum(s["positions"]-s["pose"] for s in refused)))
    write_csv(out / "paired.csv", pairs)
    test = counts([r for r in rules if r["rule"] != RULE])
    totals = dict(all=counts(rules), excluding_transfer=test, P1=test["earlier_pose"] > 0,
                  P2=(2*test["strict_at_first"] > test["earlier_pose"] if test["earlier_pose"] else None),
                  method_b=sum(s["method_b"] for s in steps), checked=len(steps))
    (out / "summary.json").write_text(json.dumps(totals, indent=2)+"\n", newline="\n")
    return totals


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("--workers", type=int, choices=range(1, 4), default=3)
    args = parser.parse_args()
    if not __debug__ or Path.cwd() != ROOT:
        parser.error("run from repository root with assertions enabled")
    binary = args.binary.resolve(strict=True)
    files = [INPUT, OLD, DECIDE, ROOT / "examples/highway_decider_dump.rs",
             *[EXP / "scripts" / (s+".py") for s in
               ("census", "anchor", "check_exceptions", "colour_exceptions", "hwy", "transfer")]]
    hashes = {p.relative_to(ROOT).as_posix(): sha(p) for p in files}
    hashes[binary.name] = sha(binary)
    key = sha256(json.dumps(hashes, sort_keys=True).encode()).hexdigest()
    cache = EXP / "scratch" / "census" / key
    cache.mkdir(parents=True, exist_ok=True)
    out = cache / "output"
    out.mkdir(exist_ok=True)
    deadline = time.monotonic() + 1800
    with (out / "provenance.txt").open("w", encoding="utf-8", newline="\n") as log:
        def record(*args):
            print(*args, file=log, flush=True)
            print(*args, flush=True)

        def capture(*args):
            return subprocess.check_output(args, text=True).rstrip()

        status = 1
        record("start_utc", datetime.now(UTC).isoformat())
        try:
            record("head", capture("git", "rev-parse", "HEAD"))
            record("python", sys.version, capture("uv", "--version"), capture("rustc", "--version"))
            record("uv run --frozen", "experiments/active/2026-12-highway-exact-footprint/scripts/census.py",
                   binary.name, "--workers", args.workers)
            record("cache", key, "existing markers", len(list(cache.glob("*.done"))))
            for path, digest in hashes.items():
                record(digest, path)
            record("git status --porcelain --untracked-files=all")
            record(capture("git", "status", "--porcelain", "--untracked-files=all"))
            specs = manifest(out)
            record("controls", controls())
            transfer = next(s for s in specs if s[0] == RULE)
            gate = worker((transfer, binary, cache, deadline))
            record("transfer passed", gate["summary"], datetime.now(UTC).isoformat())
            jobs = [(s, binary, cache, deadline) for s in specs]
            results = []
            with ProcessPoolExecutor(max_workers=args.workers) as pool:
                pending = [pool.submit(worker, job) for job in jobs]
                try:
                    for job, future in zip(jobs, pending, strict=True):
                        try:
                            results.append(future.result(timeout=max(0, deadline-time.monotonic())))
                        except Exception:
                            record("failed", job[0])
                            raise
                        if len(results) % 100 == 0:
                            record("completed", len(results), datetime.now(UTC).isoformat())
                finally:
                    for future in pending:
                        future.cancel()
            record("results", publish(results, out))
            for p in sorted(out.iterdir()):
                if p.suffix in (".csv", ".json"):
                    record(sha(p), p.name)
            status = 0
        except Exception:
            traceback.print_exc(file=log)
            raise
        finally:
            record("exit_status", status, datetime.now(UTC).isoformat())


if __name__ == "__main__":
    main()
