"""Run 045 (30 Nov 2026, evening): the Scilly groundings of 17-19 August 2025 (run 044).

In run 044, boats launched 2-11 May 2025 reached the approach south of Scilly in mid-August, and on 17-19 August 2025
fourteen B90 boats and five B boats sailed north onto the Isles of Scilly, most with no failure. Likely cause: the
autopilot checks for land 15 km ahead along its heading, not along the track it makes good over the ground.
Randolph (30 Nov): "yes" to a diagnostic and a re-run.

Part 1, diagnostic (a few minutes): six of those voyages restarted 3-4 days before they grounded, from the position
and time in the 044 track, failures off, a track point every 30 minutes (heading, speed, wind, current; the track
over the ground comes from successive positions). Each runs twice: the 044 autopilot, and with the track land check
(autopilot key land_check_track, new, off by default: land is looked for along the heading turned by the angle the
boat was set off its heading on the last step).
Part 2, re-run (about 3.5 h): B and B90 on Rev F with the track land check, 2021-2025, 1,250 voyages each, the same
seeds and windows as 044, so each voyage pairs with its 044 twin.
Run from the repo root: python collab/runs_045/make_runs.py
"""
import copy, datetime, json, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SIM = os.path.join(ROOT, "simulator")
OUT = "collab/runs_045"
def jload(p): return json.load(open(os.path.join(ROOT, p)))
def jsave(o, p): json.dump(o, open(os.path.join(ROOT, p), "w"), indent=1); return p

# the test design: Rev F with the track land check (not adopted; for this run only)
d = jload("designs/revF_design.json")
d["name"] = d.get("name", "Rev F") + " - track land check (test, run 045)"
d["autopilot"]["land_check_track"] = True
TRK = jsave(d, "designs/revF_trackcheck_design.json")

PLAN = dict(B="collab/runs_043a/plan_B.json", B90="collab/runs_043b/plan_B90.json")
LAST_WP = dict(B=[[49.5, -6.4]], B90=[[49.1, -6.2]])
CASES = [("B90", 1174), ("B90", 1314), ("B90", 1694), ("B90", 2034), ("B", 1174), ("B", 1284)]
diag = []
for plan, seed in CASES:
    R = {r["seed"]: r for r in jload(f"results/2026-11-30_plan044_2021-2025_revF_{plan}_v2.json")["result"]["runs"]}
    r = R[seed]; gday = float(r["days"])
    lat, lon, day = [p for p in r["track"] if p[2] <= gday - 3.0][-1]
    t0 = datetime.datetime.fromisoformat(r["start_time"]) + datetime.timedelta(days=day)
    s = copy.deepcopy(jload(PLAN[plan]))
    s.update(name=f"Run 045 diagnostic: 044 {plan} seed {seed} from day {day:.1f} ({t0:%d %b %Y %H:%M}), grounded day {gday:.1f}",
             start={"lat": lat, "lon": lon}, start_time=t0.strftime("%Y-%m-%dT%H:%M:%S"), waypoints=LAST_WP[plan],
             max_days=10, failures_enabled=False, log_interval_min=30.0, seed=seed)
    tag = f"{plan}_{seed}"
    diag.append((tag, jsave(s, f"{OUT}/diag_{tag}.json")))

PY = r".venv\Scripts\python.exe"
bs = lambda p: p.replace("/", "\\")
log = r"..\collab\run_log_045.txt"
L = ["@echo off", "REM Run 045: the Scilly groundings of 17-19 Aug 2025. Written by collab/runs_045/make_runs.py (30 Nov 2026).",
     "REM Part 1 diagnostic (minutes), part 2 B and B90 with the track land check (about 3.5 h). Finished runs are skipped.",
     "setlocal EnableDelayedExpansion", 'cd /d "%~dp0"', "set PYTHONIOENCODING=utf-8", "set PYTHONUNBUFFERED=1", f"set LOG={log}",
     "echo ============================================================",
     "echo  Run 045: Scilly, August 2025 - 12 diagnostic voyages, then 2 Monte Carlo runs, about 3.5 hours",
     f"echo  Log: collab\\run_log_045.txt. Started %date% %time%",
     "echo ============================================================",
     'echo Run 045 started %date% %time% >> "%LOG%"']
i, N = 0, 2*len(diag) + 2
for tag, scen in diag:
    for mode, des in (("off", "designs/revF_design.json"), ("on", TRK)):
        i += 1; o = rf"..\results\diag045_{tag}_{mode}.json"
        lab = f"diagnostic {tag}, track check {mode}"
        L += ["echo.", f"echo RUN {i} of {N}: {lab}   (started !time!)", f"if exist {o} (",
              "  echo   already finished, skipping", ") else (",
              f'  echo ==== RUN: {lab} ==== >> "%LOG%"',
              f'  {PY} -m drone_sim.cli voyage --design ..\\{bs(des)} --scenario ..\\{bs(scen)} --out {o} >> "%LOG%" 2>&1',
              f"  if exist {o} (echo   finished !time!) else (echo   FAILED: see collab\\run_log_045.txt)", ")"]
for plan in ("B", "B90"):
    i += 1; o = rf"..\results\plan045_2021-2025_revF_trackcheck_{plan}_v2.json"
    lab = f"{plan} with the track land check, 1250 voyages"
    L += ["echo.", f"echo RUN {i} of {N}: {lab}   (started !time!)", f"if exist {o} (",
          "  echo   already finished, skipping", ") else (",
          f'  echo ==== RUN: {lab} ==== >> "%LOG%"',
          f'  {PY} -m drone_sim.cli mc --design ..\\{bs(TRK)} --scenario ..\\{bs(PLAN[plan])} --runs 1250 --from 2023-05-01 '
          f'--to 2023-05-20 --years 2021,2022,2023,2024,2025 --out {o} >> "%LOG%" 2>&1',
          f'  if exist {o} {PY} ..\\collab\\summarize_mc.py {o} >> "%LOG%" 2>&1',
          f"  if exist {o} (echo   finished !time!) else (echo   FAILED: see collab\\run_log_045.txt)", ")"]
L += ["echo.", "echo ============================================================", "echo  ALL DONE %date% %time%",
      "echo ============================================================", 'echo === DONE %date% %time% >> "%LOG%"', "endlocal"]
# the 044 lesson: no ( ) < > & | in the labels, which go into echo lines inside if ( ) blocks
for tag, _ in diag: assert not any(c in tag for c in "()<>&|^!%"), tag
open(os.path.join(SIM, "run_045.bat"), "w", newline="\r\n").write("\n".join(L) + "\n")
print(len(diag), "diagnostic scenarios;", N, "runs in run_045.bat")
