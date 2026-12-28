"""Registered colour certificate checks. Run from the repository root, see README."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from datetime import UTC, datetime

import hwy
from anchor import KE_SEED, load_decide, phi
from colour_exceptions import generate, verify
from transfer import P, RULE, T3, T100, V

ROOT = Path(__file__).resolve().parents[4]
EXP = Path(__file__).resolve().parents[1]
HASHES = {38953574: "ad39b3b99c552250dc76b21e546ce4786dc1388e45ec49758d1609bcd768f885",
          38965020: "4213ce00e7538887b6ece986d2f7be6ff9ddae3cc682f35b1726051caa6ae47e"}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def replay(rule, board, pose, period, drift, cert, laps):
    """Plain stepper oracle for all early reads and the join to a strict tail."""
    assert verify(rule, board, pose, period, drift, cert)
    after, end, trace = hwy.run(rule, board, pose, period * laps)
    edits = []
    for t, (x, y, h, c) in enumerate(trace):
        k, i = divmod(t, period)
        u, w, heading, _ = trace[i]
        assert (x, y, h) == (u + k * drift[0], w + k * drift[1], heading)
        if c != cert["word"][i]:
            edits.append([k, i, c])
    assert edits == cert["exceptions"]
    assert end == (pose[0] + laps * drift[0], pose[1] + laps * drift[1], pose[2])
    tail = hwy.plan_from_board(rule, after, end, period)
    assert tail["w"] == cert["word"] and tail["v"] == drift
    assert hwy.method_b(rule, after, tail)["ok_colour"]
    return after, end


def controls():
    board, pose, _ = hwy.run("RL", {phi(p): 1 for p in KE_SEED}, (0, 0, 1), 182)
    plan = hwy.plan_from_board("RL", board, pose, 104)
    drift = plan["v"]
    strict = generate("RL", board, pose, 104)
    assert strict == dict(word=plan["w"], exceptions=[])
    replay("RL", board, pose, 104, drift, strict, 32)
    base = generate("RLRL", board, pose, 104)
    replay("RLRL", board, pose, 104, drift, base, 32)
    wrong = dict(board)
    wrong[pose[:2]] = 1 - board.get(pose[:2], 0)
    assert not verify("RLRL", wrong, pose, 104, drift, base)

    def edit(z):
        return {**board, z: board.get(z, 0) + 2}

    multiple = 0
    sites = sorted({(pose[0] + x, pose[1] + y) for x, y in plan["r"]})
    for z in sites:
        changed = edit(z)
        cert = generate("RLRL", changed, pose, 104)
        assert cert["word"] == base["word"]
        replay("RLRL", changed, pose, 104, drift, cert, 32)
        multiple += len(hwy.on_footprint(z, plan)) > 1
    assert multiple > 0

    far = 10**12
    z = (pose[0] + far * drift[0], pose[1] + far * drift[1])
    hits = hwy.on_footprint(z, plan)
    assert (far, 0) in hits
    extras = [[k, i, (base["word"][i] + 2) % 4] for k, i in hits]
    distant = generate("RLRL", edit(z), pose, 104)
    assert distant == dict(word=base["word"], exceptions=sorted(base["exceptions"] + extras))
    assert verify("RLRL", edit(z), pose, 104, drift, distant)
    return dict(rl_exceptions=0, lift_exceptions=len(base["exceptions"]), parity_rejected=True,
                edited_sites=len(sites), multiply_read_sites=multiple, replay_periods=32,
                distant_extra_reads=sorted(extras))


def transfer(folder):
    decide = load_decide()

    def snapshot(t):
        path = folder / f"dump_{t}.txt"
        assert sha(path) == HASHES[t]
        d = decide.load(path)
        assert (d["rule"], d["t"], d["p"]) == (RULE, t, P)
        return d["cells"], d["ant"]

    board, pose = snapshot(T3)
    cert = generate(RULE, board, pose, P)
    assert cert["exceptions"] == [[k, 94, 1] for k in (16, 21, 23, 24, 32, 33)]
    assert cert["word"][94] == 0
    assert replay(RULE, board, pose, P, V, cert, 97) == snapshot(T100)

    edits = cert["exceptions"]
    bad = [dict(cert, exceptions=edits[:j] + edits[j+1:]) for j in range(len(edits))]
    bad.extend([dict(cert, exceptions=[[16, 94, 0], *edits[1:]]),
                dict(cert, exceptions=[[0, 94, 1], *edits]),
                dict(cert, exceptions=[edits[0], *edits]),
                dict(cert, word=cert["word"][:94] + [1] + cert["word"][95:])])
    for forged in bad:
        assert not verify(RULE, board, pose, P, V, forged)
    k, i, _ = edits[-1]
    return dict(rule=RULE, time=T3, pose=pose, period=P, drift=V, certificate=cert,
                strict_from_offset=k * P + i + 1, rejected=len(bad), replay_periods=97)


def main():
    if not __debug__:
        raise RuntimeError("checks require assertions")
    if Path.cwd() != ROOT:
        raise RuntimeError("run from repository root")
    out = EXP / "scratch" / "exceptions"
    out.mkdir(parents=True, exist_ok=True)
    binary = Path(sys.argv[1]).resolve(strict=True)
    with (out / "provenance.txt").open("w", encoding="utf-8", newline="\n") as log:
        def record(*args):
            print(*args, file=log, flush=True)

        def capture(*args):
            return subprocess.check_output(args, text=True).strip()

        record("start_utc", datetime.now(UTC).isoformat())
        status = 1
        try:
            record("head", capture("git", "rev-parse", "HEAD"))
            record("python", sys.version, capture("uv", "--version"), capture("rustc", "--version"))
            for name in ("check_exceptions", "colour_exceptions", "hwy", "anchor", "transfer"):
                path = EXP / "scripts" / (name + ".py")
                record(sha(path), path.relative_to(ROOT).as_posix())
            for source in ("examples/highway_decider_dump.rs",
                           "experiments/archive/2026-10-highway-decider/scripts/decide.py"):
                record(sha(Path(source)), source)
            record(sha(binary), binary.name)
            record("git status --porcelain --untracked-files=all")
            record(subprocess.check_output(["git", "status", "--porcelain", "--untracked-files=all"],
                                           text=True).rstrip())
            gate = controls()
            record("gate passed", gate)
            with tempfile.TemporaryDirectory(dir=out) as folder:
                args = [RULE, f"{T3},{T100}", str(P), "8192"]
                record(binary.name, *args, "SCRATCH")
                run = subprocess.run([binary, *args, folder], timeout=900, check=False)
                record("dump_exit", run.returncode)
                run.check_returncode()
                for t in HASHES:
                    record(sha(Path(folder) / f"dump_{t}.txt"), f"dump_{t}.txt")
                result = dict(controls=gate, transfer=transfer(Path(folder)))
            path = out / "certificate.json"
            path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n")
            record(sha(path), path.name)
            status = 0
        finally:
            record("exit_status", status)
            record("end_utc", datetime.now(UTC).isoformat())


if __name__ == "__main__":
    main()
