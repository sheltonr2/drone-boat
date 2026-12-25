@echo off
REM Run 047: the worst case. Written by collab/runs_047/make_runs.py (25 Dec 2026).
REM 1 Monte Carlo run of 1250 voyages, about 3 h. Finished runs are skipped, so it can be stopped and restarted.
setlocal EnableDelayedExpansion
cd /d "%~dp0"
set PYTHONIOENCODING=utf-8
set PYTHONUNBUFFERED=1
set LOG=..\collab\run_log_047.txt
echo ============================================================
echo  Run 047: the worst case - 1 Monte Carlo run, about 3 hours
echo  Log: collab\run_log_047.txt. Started %date% %time%
echo ============================================================
echo Run 047 started %date% %time% >> "%LOG%"
echo.
echo RUN 1 of 1: worst case, 2.25 W autopilot and no untested credits, 1250 voyages   (started !time!)
if exist ..\results\plan047_2021-2025_worst_B_v2.json (
  echo   already finished, skipping
) else (
  echo ==== RUN: worst case ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli mc --design ..\designs\revF_corrected_worst_design.json --scenario ..\collab\runs_046\plan_B_historical.json --runs 1250 --from 2023-05-01 --to 2023-05-20 --years 2021,2022,2023,2024,2025 --out ..\results\plan047_2021-2025_worst_B_v2.json >> "%LOG%" 2>&1
  if exist ..\results\plan047_2021-2025_worst_B_v2.json .venv\Scripts\python.exe ..\collab\summarize_mc.py ..\results\plan047_2021-2025_worst_B_v2.json >> "%LOG%" 2>&1
  if exist ..\results\plan047_2021-2025_worst_B_v2.json (echo   finished !time!) else (echo   FAILED: see collab\run_log_047.txt)
)
echo.
echo ============================================================
echo  ALL DONE %date% %time%
echo ============================================================
echo === DONE %date% %time% >> "%LOG%"
endlocal
