"""Fresh single-thread replay of one start of every walker; compare output bytes."""
import csv
import datetime
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

EXP = Path(__file__).resolve().parents[1]
ROOT = Path(__file__).resolve().parents[4]
RES = EXP / "results"

def main():
    log = RES / "replay.log"
    if log.exists():
        raise RuntimeError("replay log already exists")
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    env = dict(os.environ, RAYON_NUM_THREADS="1")
    binary = Path(env.get("CARGO_TARGET_DIR", str(ROOT / "target"))) / "release/examples/2027-01-rllrrlllllll-fast-front"
    code = 0
    with log.open("w") as f:
        f.write(f"start_utc {datetime.datetime.now(datetime.timezone.utc).isoformat()}\n")
        f.write(f"head {head}\nRAYON_NUM_THREADS=1\n")
        f.write("command uv run --frozen --offline experiments/active/2027-01-rllrrlllllll-fast-front/scripts/replay.py\n")
        f.write("script sha256 " + hashlib.sha256(Path(__file__).read_bytes()).hexdigest() + "\n")
        f.write("git status --porcelain --untracked-files=all:\n" +
                subprocess.check_output(["git", "status", "--porcelain", "--untracked-files=all"], cwd=ROOT, text=True))
        try:
            scratch = EXP / "scratch"
            scratch.mkdir(exist_ok=True)
            with tempfile.TemporaryDirectory(dir=scratch) as tmp:
                tmp = Path(tmp)
                specs = list(csv.DictReader((EXP / "specs.csv").open()))
                chosen, seen = [], set()
                for r in specs:
                    # For the target, replay a start that has both intervention branches.
                    if r["walker"] == "RLLRRLLLLLLL" and r["seed"] != "20270101214":
                        continue
                    if r["walker"] not in seen:
                        chosen.append(r)
                        seen.add(r["walker"])
                with (tmp / "specs.csv").open("w") as out:
                    w = csv.DictWriter(out, fieldnames=["stage", "walker", "seed"], lineterminator="\n")
                    w.writeheader()
                    w.writerows(chosen)
                (tmp / "results").mkdir()
                shutil.copy(RES / "calibration_gate.txt", tmp / "results/calibration_gate.txt")
                for stage in ["calibration", "target"]:
                    subprocess.run([str(binary), str(tmp), stage], cwd=ROOT, env=env, check=True,
                                   stdout=subprocess.PIPE, stderr=subprocess.PIPE)
                for r in chosen:
                    name = f'{r["walker"].replace(":", "-")}_{r["seed"]}.csv'
                    a = (tmp / "results" / r["stage"] / name).read_bytes()
                    b = (RES / r["stage"] / name).read_bytes()
                    assert a == b, name
                    f.write(f"identical {r['stage']}/{name} sha256 {hashlib.sha256(a).hexdigest()}\n")
        except Exception as e:
            code = 1
            f.write(f"error {type(e).__name__}: {e}\n")
        f.write(f"end_utc {datetime.datetime.now(datetime.timezone.utc).isoformat()}\nexit_status {code}\n")
    print(log.read_text())
    return code

if __name__ == "__main__":
    sys.exit(main())
