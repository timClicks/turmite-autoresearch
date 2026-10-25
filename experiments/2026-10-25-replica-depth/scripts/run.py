"""Provenance, validation and resumable cohort launcher. Run under uv run --frozen."""
import csv
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import time
from common import ROOT,EXP,RES,sha,save

TARGET=EXP/"scratch"/"build_v1"
BIN=TARGET/"release"/"examples"/"replica_depth_sampler"
OLD=TARGET/"release"/"examples"/"boundary_return_map_sampler"
RADII="0,1,2,4,8,16,32,64,128,256"

def stamp():return subprocess.check_output(["date","--iso-8601=seconds"],text=True).strip()
def head():return subprocess.check_output(["git","rev-parse","HEAD"],cwd=ROOT,text=True).strip()
def note(tag,text):
    with (EXP/"NOTEBOOK.md").open("a") as f:f.write(f"\n### {stamp()} · {head()} · {tag}\n\n{text}\n")

def command(args,label,stdin=None,env=None,timeout=None):
    path=RES/f"{label}.log"
    serial=1
    while path.exists():
        serial+=1
        path=RES/f"{label}_{serial}.log"
    with path.open("x") as f:
        f.write(json.dumps({"timestamp":stamp(),"revision":head(),"argv":list(map(str,args)),"stdin":stdin})+"\n");f.flush()
        started=time.monotonic()
        try:
            r=subprocess.run(list(map(str,args)),cwd=ROOT,input=stdin,text=True,stdout=f,stderr=subprocess.STDOUT,env=env,timeout=timeout)
            code=r.returncode
        except subprocess.TimeoutExpired:code=124
        f.write(f"\nexit_code={code} elapsed_seconds={time.monotonic()-started:.3f}\n")
    note("observation",f"Ran {label}: `{subprocess.list2cmdline(list(map(str,args)))}`; exit {code}. Log results/{path.name}. No conclusion beyond this run.")
    print(label,code,flush=True)
    if code:raise SystemExit(code)

def validate():
    if TARGET.exists():raise FileExistsError("Fresh build required; inspect prior log before selecting new target")
    env=dict(os.environ,CARGO_TARGET_DIR=str(TARGET),CARGO_BUILD_JOBS="2",RAYON_NUM_THREADS="2")
    command(["cargo","test","--release","--locked"],"release_tests",env=env)
    command(["cargo","test","--release","--locked","--example","replica_depth_sampler"],"example_tests",env=env)
    command(["cargo","build","--release","--locked","--example","replica_depth_sampler","--example","boundary_return_map_sampler"],"build",env=env)
    specs="RL@301\nrw:301\n"
    dirs=[EXP/"scratch"/x for x in ["pilot_old","pilot_new1","pilot_new2"]]
    for exe,out,threads,label in [(OLD,dirs[0],1,"pilot_old"),(BIN,dirs[1],1,"pilot_new1"),(BIN,dirs[2],2,"pilot_new2")]:
        command([exe,out,1024,256,4,64,8,RADII,"128,256",head(),threads],label,stdin=specs)
    checks={}
    for name in ["RL_301","rw_301"]:
        for kind in ["dep","hist"]:
            a=dirs[0]/f"{name}.{kind}.csv"; b=dirs[1]/a.name
            subprocess.run(["cmp",str(a),str(b)],check=True);checks[a.name]=sha(a)
        a=dirs[0]/f"{name}.rep.csv";b=dirs[1]/a.name
        lines=a.read_bytes().splitlines(keepends=True)
        wanted=lines[:1]+[line for line in lines[1:] if int(line.split(b",")[3]) in [0,8,32]]
        projected=EXP/"scratch"/f"{name}.projected.rep.csv";projected.write_bytes(b"".join(wanted))
        subprocess.run(["cmp",str(projected),str(b)],check=True);checks[a.name]=sha(b)
        for kind in ["dep","hist","rep","metrics"]:
            a=dirs[1]/f"{name}.{kind}.csv";b=dirs[2]/a.name
            subprocess.run(["cmp",str(a),str(b)],check=True)
    note("observation","Pilot cmp passed for all legacy columns at registered radii and all new CSVs at one/two threads. Excluded pilot only; no development run.")
    save("validation.json",{"legacy_cmp":checks,"thread_cmp":True,"binary_sha256":sha(BIN),"old_binary_sha256":sha(OLD),"full_release_suite":True})

def cohort():
    assert json.loads((RES/"calibration.json").read_text())["pass"]
    validation=json.loads((RES/"validation.json").read_text());assert validation["binary_sha256"]==sha(BIN)
    previous=ROOT/"experiments/2026-10-24-excursion-transit/results/dev_inputs.json"
    oldraw=ROOT/"experiments/2026-10-21-boundary-return-map/scratch/confirm"
    for name,digest in json.loads(previous.read_text())["inputs_sha256"].items():
        assert sha(oldraw/name)==digest,(name,"old input changed")
    specs=(RES/"dev_specs.txt").read_text()
    assert len(specs.splitlines())==72
    for spec in specs.splitlines():
        marker=(oldraw/(spec.replace("@","_")+".done")).read_text()
        assert "cap=1048576 board=4096 k=16 gap=64 reps=8" in marker
    note("decision","Calibration and validation gates passed; all prior raw hashes and actual markers verified. Launch registered72 development specs, no exclusions, no new seeds. Two threads,2h cap.")
    command([BIN,EXP/"scratch/cohort",1048576,4096,16,64,8,RADII,"32768,131072",validation["provenance"]["revision"],2],"cohort",stdin=specs,timeout=7200)
    note("observation","Cohort command completed; full legacy comparison and analysis still pending.")

if __name__=="__main__":
    mode=sys.argv[1]
    if mode=="calibrate":
        command([sys.executable,EXP/"scripts/calibrate.py"],"calibration")
    elif mode=="analysis_test":
        command([sys.executable,EXP/"scripts/test_analysis.py"],"analysis_test")
    elif mode in ["build_results","analyze","build_notebook"]:
        command([sys.executable,EXP/f"scripts/{mode}.py"],mode)
    else:{"validate":validate,"cohort":cohort}[mode]()
