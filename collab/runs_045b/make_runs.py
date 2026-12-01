"""Run 045b (30 Nov 2026, late evening): the Scilly groundings again, with a finer land check.

Run 045's diagnostic reproduced all five August 2025 groundings it restarted, with or without the track land check.
The 30-minute tracks show why the track check alone did not help: in a steady easterly (10 m/s, Hs 1.5-2.5 m) the
boat beats at 0.3-0.45 m/s through the water while tidal streams of 0.3-0.6 m/s and leeway carry it north, and the
look-ahead line is sampled at only 4 points over 15 km (3.75 km apart), which step over the Western Rocks and the
small islands. Checked on the v2 coastline: from 49.81N 6.40W the line due north is clear at 4 points and blocked
at 60.

New simulator option (autopilot key land_check_step_km, off by default): sample the look-ahead line every this many km.
Part 1, diagnostic (minutes): the same six restarts as 045 with (a) the fine check alone (0.5 km) and (b) the fine
check plus the track check.
Part 2 (about 3.5 h): B and B90 on Rev F with both checks, 2021-2025, 1,250 voyages each, paired with 044 and 045.
Randolph (30 Nov): "yes" to the diagnostic and re-run; this replaces 045's re-run, which used the coarse check.
Run from the repo root: python collab/runs_045b/make_runs.py
"""
import json, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SIM = os.path.join(ROOT, "simulator")
def jload(p): return json.load(open(os.path.join(ROOT, p)))
def jsave(o, p): json.dump(o, open(os.path.join(ROOT, p), "w"), indent=1); return p

base = jload("designs/revF_design.json")
DES = {}
for tag, extra, label in (("fine", dict(land_check_step_km=0.5), "fine land check"),
                          ("finetrack", dict(land_check_step_km=0.5, land_check_track=True), "fine and track land checks")):
    d = json.loads(json.dumps(base)); d["name"] = d.get("name", "Rev F") + f" - {label} (test, run 045b)"
    d["autopilot"].update(extra)
    DES[tag] = jsave(d, f"designs/revF_{tag}check_design.json")

CASES = ["B90_1174", "B90_1314", "B90_1694", "B90_2034", "B_1174", "B_1284"]
PLAN = dict(B="collab/runs_043a/plan_B.json", B90="collab/runs_043b/plan_B90.json")
PY = r".venv\Scripts\python.exe"
bs = lambda p: p.replace("/", "\\")
log = r"..\collab\run_log_045b.txt"
N = 2*len(CASES) + 2
L = ["@echo off", "REM Run 045b: Scilly, August 2025, with a finer land check. Written by collab/runs_045b/make_runs.py (30 Nov 2026).",
     "REM Part 1 diagnostic (minutes), part 2 B and B90 with the fine and track land checks (about 3.5 h). Finished runs are skipped.",
     "setlocal EnableDelayedExpansion", 'cd /d "%~dp0"', "set PYTHONIOENCODING=utf-8", "set PYTHONUNBUFFERED=1", f"set LOG={log}",
     "echo ============================================================",
     f"echo  Run 045b: Scilly with a finer land check - {2*len(CASES)} diagnostic voyages, then 2 Monte Carlo runs, about 3.5 hours",
     "echo  Log: collab\\run_log_045b.txt. Started %date% %time%",
     "echo ============================================================",
     'echo Run 045b started %date% %time% >> "%LOG%"']
i = 0
for case in CASES:
    for tag in ("fine", "finetrack"):
        i += 1; o = rf"..\results\diag045b_{case}_{tag}.json"; lab = f"diagnostic {case}, {tag} check"
        L += ["echo.", f"echo RUN {i} of {N}: {lab}   (started !time!)", f"if exist {o} (", "  echo   already finished, skipping", ") else (",
              f'  echo ==== RUN: {lab} ==== >> "%LOG%"',
              f'  {PY} -m drone_sim.cli voyage --design ..\\{bs(DES[tag])} --scenario ..\\collab\\runs_045\\diag_{case}.json --out {o} >> "%LOG%" 2>&1',
              f"  if exist {o} (echo   finished !time!) else (echo   FAILED: see collab\\run_log_045b.txt)", ")"]
for plan in ("B", "B90"):
    i += 1; o = rf"..\results\plan045b_2021-2025_revF_finetrack_{plan}_v2.json"; lab = f"{plan} with the fine and track land checks, 1250 voyages"
    L += ["echo.", f"echo RUN {i} of {N}: {lab}   (started !time!)", f"if exist {o} (", "  echo   already finished, skipping", ") else (",
          f'  echo ==== RUN: {lab} ==== >> "%LOG%"',
          f'  {PY} -m drone_sim.cli mc --design ..\\{bs(DES["finetrack"])} --scenario ..\\{bs(PLAN[plan])} --runs 1250 --from 2023-05-01 '
          f'--to 2023-05-20 --years 2021,2022,2023,2024,2025 --out {o} >> "%LOG%" 2>&1',
          f'  if exist {o} {PY} ..\\collab\\summarize_mc.py {o} >> "%LOG%" 2>&1',
          f"  if exist {o} (echo   finished !time!) else (echo   FAILED: see collab\\run_log_045b.txt)", ")"]
L += ["echo.", "echo ============================================================", "echo  ALL DONE %date% %time%",
      "echo ============================================================", 'echo === DONE %date% %time% >> "%LOG%"', "endlocal"]
for c in CASES: assert not any(ch in c for ch in "()<>&|^!%"), c   # the 044 lesson
open(os.path.join(SIM, "run_045b.bat"), "w", newline="\r\n").write("\n".join(L) + "\n")
print(N, "runs in run_045b.bat")
