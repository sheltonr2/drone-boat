"""Run 046: plan B with the simulator corrected after the review of 21 Dec 2026. Writes the designs, scenarios and run_046.bat.
None of these designs is adopted: designs/revF_design.json is still the boat."""
import json, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
jload = lambda p: json.load(open(os.path.join(ROOT, p), encoding="utf-8"))
def jsave(o, p): json.dump(o, open(os.path.join(ROOT, p), "w", encoding="utf-8"), indent=1); return p
cp = lambda o: json.loads(json.dumps(o))
SHADE = [[3, 0.0], [10, 0.056], [20, 0.103], [30, 0.123], [40, 0.133], [50, 0.131], [60, 0.115], [70, 0.093], [80, 0.054]]

c = jload("designs/revF_design.json")
c["name"] = "Rev F - corrected simulator (run 046, not a build revision)"
c["model_options"] = dict(foil_fouling=True, near_land_inclusive=True)
c["power"].update(nav_light_w=0.3, limp_standby_w=0.042, panel_shading=dict(table=SHADE, factor=2.0))   # factor 2: assumed, to be measured
c["autopilot"].update(land_check_step_km=0.5, land_check_track=True, storm_land_check=True)
DES = dict(corr=jsave(c, "designs/revF_corrected_design.json"))
d = cp(c); d["name"] += " - autopilot 2.25 W"; d["power"]["autopilot_w"] = 2.25
DES["ap225"] = jsave(d, "designs/revF_corrected_ap225_design.json")
d = cp(c); d["name"] += " - 12 h land look-ahead"; d["autopilot"]["land_check_hours"] = 12.0
DES["hours12"] = jsave(d, "designs/revF_corrected_hours12_design.json")
d = cp(c); d["name"] += " - no untested credits"
d["electronics_protection"] = {}; d["rudder"]["servo_rate_factor"] = 1.0
d["wing"].update(tail_servo_rate_factor=1.0, tail_fail_free_share=0.5); d["structure"]["wing_shape_factor"] = 1.0
d["keel"].update(weed_catch_factor=1.0, weed_clear_per_day=0.15)
DES["nocredit"] = jsave(d, "designs/revF_corrected_nocredit_design.json")

b = jload("collab/runs_043a/plan_B.json"); b["name"] = "Plan B, corrected radio rate (run 046)"
b["failures"] = dict(comms_silent=dict(per_day=0.0022))         # Rev C removed the backup D-cell this credit was for
SC = dict(B=jsave(b, "collab/runs_046/plan_B_corrected.json"))
s = cp(b); s["name"] = "Plan B corrected, approach 60-70 km south of Scilly (run 046)"
s["waypoints"][2] = [49.20, -7.20]; s["waypoints"][3] = [49.30, -6.30]
SC["wide"] = jsave(s, "collab/runs_046/plan_B_wide.json")
h = cp(b); h["name"] = "Plan B corrected, historical failure rates (run 046)"; h["failure_rate_set"] = "historical"
SC["hist"] = jsave(h, "collab/runs_046/plan_B_historical.json")

RUNS = [("corrected", "corr", "B", "plan B corrected"),
        ("ap225", "ap225", "B", "corrected, autopilot at 2.25 W"),
        ("nocredit", "nocredit", "hist", "corrected, no untested credits"),
        ("wide", "corr", "wide", "corrected, wider pass south of Scilly"),
        ("hours12", "hours12", "B", "corrected, 12 hour land look-ahead")]
PY = r".venv\Scripts\python.exe"; bs = lambda p: p.replace("/", "\\"); log = r"..\collab\run_log_046.txt"; N = len(RUNS)
L = ["@echo off", "REM Run 046: plan B with the corrected simulator. Written by collab/runs_046/make_runs.py (22 Dec 2026).",
     "REM 5 Monte Carlo runs of 1250 voyages, about 3 h each. Finished runs are skipped, so it can be stopped and restarted.",
     "setlocal EnableDelayedExpansion", 'cd /d "%~dp0"', "set PYTHONIOENCODING=utf-8", "set PYTHONUNBUFFERED=1", f"set LOG={log}",
     "echo ============================================================",
     f"echo  Run 046: plan B with the corrected simulator - {N} Monte Carlo runs, about 12 to 18 hours",
     "echo  Log: collab\\run_log_046.txt. Started %date% %time%",
     "echo ============================================================", 'echo Run 046 started %date% %time% >> "%LOG%"']
for i, (tag, des, sc, lab) in enumerate(RUNS, 1):
    assert not any(ch in lab for ch in "()<>&|^!%"), lab       # the 044 lesson
    o = rf"..\results\plan046_2021-2025_{tag}_B_v2.json"
    L += ["echo.", f"echo RUN {i} of {N}: {lab}, 1250 voyages   (started !time!)", f"if exist {o} (", "  echo   already finished, skipping", ") else (",
          f'  echo ==== RUN: {lab} ==== >> "%LOG%"',
          f'  {PY} -m drone_sim.cli mc --design ..\\{bs(DES[des])} --scenario ..\\{bs(SC[sc])} --runs 1250 --from 2023-05-01 '
          f'--to 2023-05-20 --years 2021,2022,2023,2024,2025 --out {o} >> "%LOG%" 2>&1',
          f'  if exist {o} {PY} ..\\collab\\summarize_mc.py {o} >> "%LOG%" 2>&1',
          f"  if exist {o} (echo   finished !time!) else (echo   FAILED: see collab\\run_log_046.txt)", ")"]
L += ["echo.", "echo ============================================================", "echo  ALL DONE %date% %time%",
      "echo ============================================================", 'echo === DONE %date% %time% >> "%LOG%"', "endlocal"]
open(os.path.join(ROOT, "simulator", "run_046.bat"), "w", newline="\r\n").write("\n".join(L) + "\n")
print(N, "runs in run_046.bat")
