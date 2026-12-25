"""Run 048: the adopted plan sailed by the boat's own mission manager (software/boat/lib/mission_core) in place of the simulator's
autopilot. Same boat, route, weather and seeds as run 046 "wide", so the two pair voyage by voyage. Step 1 checks the Windows build."""
import json, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
d = json.load(open(os.path.join(ROOT, "designs/revF_corrected_design.json"), encoding="utf-8"))
d["name"] += " - sailed by the mission manager"; d["autopilot"]["mission_core"] = "boat"
json.dump(d, open(os.path.join(ROOT, "designs/revF_corrected_mission_design.json"), "w", encoding="utf-8"), indent=1)
PY = r".venv\Scripts\python.exe"; o = r"..\results\plan048_2021-2025_mission_wide_v2.json"
L = r"""@echo off
REM Run 048: the plan sailed by the boat's own mission manager. Written by collab/runs_048/make_runs.py (25 Dec 2026).
REM A two-minute check of the Windows build, then 1 Monte Carlo run of 1250 voyages, about 3 to 4 h.
setlocal EnableDelayedExpansion
cd /d "%~dp0"
set PYTHONIOENCODING=utf-8
set PYTHONUNBUFFERED=1
set LOG=..\collab\run_log_048.txt
echo ============================================================
echo  Run 048: the boat's own mission manager - a check, then 1 Monte Carlo run, about 3 to 4 hours
echo  Log: collab\run_log_048.txt. Started %date% %time%
echo ============================================================
echo Run 048 started %date% %time% >> "%LOG%"
echo.
echo STEP 1 of 2: checking the mission manager against the simulator's autopilot
@PY@ ..\collab\runs_047\match_test.py 0 >> "%LOG%" 2>&1
if errorlevel 1 goto :bad
echo   passed !time!
echo.
echo STEP 2 of 2: plan sailed by the mission manager, 1250 voyages   (started !time!)
if exist @O@ (
  echo   already finished, skipping
) else (
  @PY@ -m drone_sim.cli mc --design ..\designs\revF_corrected_mission_design.json --scenario ..\collab\runs_046\plan_B_wide.json --runs 1250 --from 2023-05-01 --to 2023-05-20 --years 2021,2022,2023,2024,2025 --out @O@ >> "%LOG%" 2>&1
  if exist @O@ @PY@ ..\collab\summarize_mc.py @O@ >> "%LOG%" 2>&1
  if exist @O@ (echo   finished !time!) else (echo   FAILED: see collab\run_log_048.txt)
)
echo.
echo ============================================================
echo  ALL DONE %date% %time%
echo ============================================================
echo === DONE %date% %time% >> "%LOG%"
exit /b 0
:bad
echo   CHECK FAILED: the voyages were not started. See collab\run_log_048.txt
echo === CHECK FAILED %date% %time% >> "%LOG%"
exit /b 1
""".replace("@PY@", PY).replace("@O@", o)
open(os.path.join(ROOT, "simulator", "run_048.bat"), "w", newline="\r\n").write(L)
