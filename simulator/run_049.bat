@echo off
REM Run 049: the mission manager keeping 6 km off land. Written by collab/runs_049/make_runs.py (26 Dec 2026).
REM A two-minute check of the Windows build, then 1 Monte Carlo run of 1250 voyages, about 2 h.
setlocal EnableDelayedExpansion
cd /d "%~dp0"
set PYTHONIOENCODING=utf-8
set PYTHONUNBUFFERED=1
set LOG=..\collab\run_log_049.txt
echo ============================================================
echo  Run 049: the mission manager keeping 6 km off land - a check, then 1 Monte Carlo run, about 2 hours
echo  Log: collab\run_log_049.txt. Started %date% %time%
echo ============================================================
echo Run 049 started %date% %time% >> "%LOG%"
echo.
echo STEP 1 of 2: checking the mission manager against the simulator's autopilot
.venv\Scripts\python.exe ..\collab\runs_047\match_test.py 0 >> "%LOG%" 2>&1
if errorlevel 1 goto :bad
.venv\Scripts\python.exe ..\collab\runs_049\check_margin.py >> "%LOG%" 2>&1
if errorlevel 1 goto :bad
echo   passed !time!
echo.
echo STEP 2 of 2: plan sailed by the mission manager, 1250 voyages   (started !time!)
if exist ..\results\plan049_2021-2025_mission6_wide_v2.json (
  echo   already finished, skipping
) else (
  .venv\Scripts\python.exe -m drone_sim.cli mc --design ..\designs\revF_corrected_mission6_design.json --scenario ..\collab\runs_046\plan_B_wide.json --runs 1250 --from 2023-05-01 --to 2023-05-20 --years 2021,2022,2023,2024,2025 --out ..\results\plan049_2021-2025_mission6_wide_v2.json >> "%LOG%" 2>&1
  if exist ..\results\plan049_2021-2025_mission6_wide_v2.json .venv\Scripts\python.exe ..\collab\summarize_mc.py ..\results\plan049_2021-2025_mission6_wide_v2.json >> "%LOG%" 2>&1
  if exist ..\results\plan049_2021-2025_mission6_wide_v2.json (echo   finished !time!) else (echo   FAILED: see collab\run_log_049.txt)
)
echo.
echo ============================================================
echo  ALL DONE %date% %time%
echo ============================================================
echo === DONE %date% %time% >> "%LOG%"
exit /b 0
:bad
echo   CHECK FAILED: the voyages were not started. See collab\run_log_049.txt
echo === CHECK FAILED %date% %time% >> "%LOG%"
exit /b 1
