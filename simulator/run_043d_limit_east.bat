@echo off
REM Run 043d: Rev F + limit science payload, B90
REM Written by collab/runs_043a/make_runs.py (26 Nov 2026). A run whose result exists is skipped.
setlocal EnableDelayedExpansion
cd /d "%~dp0"
set PYTHONIOENCODING=utf-8
set PYTHONUNBUFFERED=1
set LOG=..\collab\run_log_043d_limit_east.txt
echo ------------------------------------------------------------
echo  Run 043d: Rev F + limit science payload, B90: 1 runs
echo ------------------------------------------------------------
echo Run 043d: Rev F + limit science payload, B90, started %date% %time% >> "%LOG%"
echo.
echo RUN 1 of 1: Rev F + limit payload: B90   (started !time!)
if exist ..\results\plan043d_2021-2024_revF_scilimit_B90_v2.json (
  echo   already finished, skipping
  echo ==== RUN: Rev F + limit payload: B90 already finished, skipped ==== >> "%LOG%"
) else (
  echo ==== RUN: Rev F + limit payload: B90 ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli mc --design ..\collab\runs_043d\revF_science_limit_design.json --scenario ..\collab\runs_043b\plan_B90.json --runs 1000 --from 2023-05-01 --to 2023-05-20 --years 2021,2022,2023,2024 --out ..\results\plan043d_2021-2024_revF_scilimit_B90_v2.json >> "%LOG%" 2>&1
  if exist ..\results\plan043d_2021-2024_revF_scilimit_B90_v2.json .venv\Scripts\python.exe ..\collab\summarize_mc.py ..\results\plan043d_2021-2024_revF_scilimit_B90_v2.json >> "%LOG%" 2>&1
  if exist ..\results\plan043d_2021-2024_revF_scilimit_B90_v2.json .venv\Scripts\python.exe -m drone_sim.cli stormcheck --mc ..\results\plan043d_2021-2024_revF_scilimit_B90_v2.json --out ..\results\plan043d_2021-2024_revF_scilimit_B90_v2_storms.json >> "%LOG%" 2>&1
  if exist ..\results\plan043d_2021-2024_revF_scilimit_B90_v2.json (echo   finished !time!) else (echo   FAILED: see ..\collab\run_log_043d_limit_east.txt)
)
echo === DONE %date% %time% >> "%LOG%"
endlocal
