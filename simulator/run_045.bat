@echo off
REM Run 045: the Scilly groundings of 17-19 Aug 2025. Written by collab/runs_045/make_runs.py (30 Nov 2026).
REM Part 1 diagnostic (minutes), part 2 B and B90 with the track land check (about 3.5 h). Finished runs are skipped.
setlocal EnableDelayedExpansion
cd /d "%~dp0"
set PYTHONIOENCODING=utf-8
set PYTHONUNBUFFERED=1
set LOG=..\collab\run_log_045.txt
echo ============================================================
echo  Run 045: Scilly, August 2025 - 12 diagnostic voyages, then 2 Monte Carlo runs, about 3.5 hours
echo  Log: collab\run_log_045.txt. Started %date% %time%
echo ============================================================
echo Run 045 started %date% %time% >> "%LOG%"
echo.
echo RUN 1 of 14: diagnostic B90_1174, track check off   (started !time!)
if exist ..\results\diag045_B90_1174_off.json (
  echo   already finished, skipping
) else (
  echo ==== RUN: diagnostic B90_1174, track check off ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli voyage --design ..\designs\revF_design.json --scenario ..\collab\runs_045\diag_B90_1174.json --out ..\results\diag045_B90_1174_off.json >> "%LOG%" 2>&1
  if exist ..\results\diag045_B90_1174_off.json (echo   finished !time!) else (echo   FAILED: see collab\run_log_045.txt)
)
echo.
echo RUN 2 of 14: diagnostic B90_1174, track check on   (started !time!)
if exist ..\results\diag045_B90_1174_on.json (
  echo   already finished, skipping
) else (
  echo ==== RUN: diagnostic B90_1174, track check on ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli voyage --design ..\designs\revF_trackcheck_design.json --scenario ..\collab\runs_045\diag_B90_1174.json --out ..\results\diag045_B90_1174_on.json >> "%LOG%" 2>&1
  if exist ..\results\diag045_B90_1174_on.json (echo   finished !time!) else (echo   FAILED: see collab\run_log_045.txt)
)
echo.
echo RUN 3 of 14: diagnostic B90_1314, track check off   (started !time!)
if exist ..\results\diag045_B90_1314_off.json (
  echo   already finished, skipping
) else (
  echo ==== RUN: diagnostic B90_1314, track check off ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli voyage --design ..\designs\revF_design.json --scenario ..\collab\runs_045\diag_B90_1314.json --out ..\results\diag045_B90_1314_off.json >> "%LOG%" 2>&1
  if exist ..\results\diag045_B90_1314_off.json (echo   finished !time!) else (echo   FAILED: see collab\run_log_045.txt)
)
echo.
echo RUN 4 of 14: diagnostic B90_1314, track check on   (started !time!)
if exist ..\results\diag045_B90_1314_on.json (
  echo   already finished, skipping
) else (
  echo ==== RUN: diagnostic B90_1314, track check on ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli voyage --design ..\designs\revF_trackcheck_design.json --scenario ..\collab\runs_045\diag_B90_1314.json --out ..\results\diag045_B90_1314_on.json >> "%LOG%" 2>&1
  if exist ..\results\diag045_B90_1314_on.json (echo   finished !time!) else (echo   FAILED: see collab\run_log_045.txt)
)
echo.
echo RUN 5 of 14: diagnostic B90_1694, track check off   (started !time!)
if exist ..\results\diag045_B90_1694_off.json (
  echo   already finished, skipping
) else (
  echo ==== RUN: diagnostic B90_1694, track check off ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli voyage --design ..\designs\revF_design.json --scenario ..\collab\runs_045\diag_B90_1694.json --out ..\results\diag045_B90_1694_off.json >> "%LOG%" 2>&1
  if exist ..\results\diag045_B90_1694_off.json (echo   finished !time!) else (echo   FAILED: see collab\run_log_045.txt)
)
echo.
echo RUN 6 of 14: diagnostic B90_1694, track check on   (started !time!)
if exist ..\results\diag045_B90_1694_on.json (
  echo   already finished, skipping
) else (
  echo ==== RUN: diagnostic B90_1694, track check on ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli voyage --design ..\designs\revF_trackcheck_design.json --scenario ..\collab\runs_045\diag_B90_1694.json --out ..\results\diag045_B90_1694_on.json >> "%LOG%" 2>&1
  if exist ..\results\diag045_B90_1694_on.json (echo   finished !time!) else (echo   FAILED: see collab\run_log_045.txt)
)
echo.
echo RUN 7 of 14: diagnostic B90_2034, track check off   (started !time!)
if exist ..\results\diag045_B90_2034_off.json (
  echo   already finished, skipping
) else (
  echo ==== RUN: diagnostic B90_2034, track check off ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli voyage --design ..\designs\revF_design.json --scenario ..\collab\runs_045\diag_B90_2034.json --out ..\results\diag045_B90_2034_off.json >> "%LOG%" 2>&1
  if exist ..\results\diag045_B90_2034_off.json (echo   finished !time!) else (echo   FAILED: see collab\run_log_045.txt)
)
echo.
echo RUN 8 of 14: diagnostic B90_2034, track check on   (started !time!)
if exist ..\results\diag045_B90_2034_on.json (
  echo   already finished, skipping
) else (
  echo ==== RUN: diagnostic B90_2034, track check on ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli voyage --design ..\designs\revF_trackcheck_design.json --scenario ..\collab\runs_045\diag_B90_2034.json --out ..\results\diag045_B90_2034_on.json >> "%LOG%" 2>&1
  if exist ..\results\diag045_B90_2034_on.json (echo   finished !time!) else (echo   FAILED: see collab\run_log_045.txt)
)
echo.
echo RUN 9 of 14: diagnostic B_1174, track check off   (started !time!)
if exist ..\results\diag045_B_1174_off.json (
  echo   already finished, skipping
) else (
  echo ==== RUN: diagnostic B_1174, track check off ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli voyage --design ..\designs\revF_design.json --scenario ..\collab\runs_045\diag_B_1174.json --out ..\results\diag045_B_1174_off.json >> "%LOG%" 2>&1
  if exist ..\results\diag045_B_1174_off.json (echo   finished !time!) else (echo   FAILED: see collab\run_log_045.txt)
)
echo.
echo RUN 10 of 14: diagnostic B_1174, track check on   (started !time!)
if exist ..\results\diag045_B_1174_on.json (
  echo   already finished, skipping
) else (
  echo ==== RUN: diagnostic B_1174, track check on ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli voyage --design ..\designs\revF_trackcheck_design.json --scenario ..\collab\runs_045\diag_B_1174.json --out ..\results\diag045_B_1174_on.json >> "%LOG%" 2>&1
  if exist ..\results\diag045_B_1174_on.json (echo   finished !time!) else (echo   FAILED: see collab\run_log_045.txt)
)
echo.
echo RUN 11 of 14: diagnostic B_1284, track check off   (started !time!)
if exist ..\results\diag045_B_1284_off.json (
  echo   already finished, skipping
) else (
  echo ==== RUN: diagnostic B_1284, track check off ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli voyage --design ..\designs\revF_design.json --scenario ..\collab\runs_045\diag_B_1284.json --out ..\results\diag045_B_1284_off.json >> "%LOG%" 2>&1
  if exist ..\results\diag045_B_1284_off.json (echo   finished !time!) else (echo   FAILED: see collab\run_log_045.txt)
)
echo.
echo RUN 12 of 14: diagnostic B_1284, track check on   (started !time!)
if exist ..\results\diag045_B_1284_on.json (
  echo   already finished, skipping
) else (
  echo ==== RUN: diagnostic B_1284, track check on ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli voyage --design ..\designs\revF_trackcheck_design.json --scenario ..\collab\runs_045\diag_B_1284.json --out ..\results\diag045_B_1284_on.json >> "%LOG%" 2>&1
  if exist ..\results\diag045_B_1284_on.json (echo   finished !time!) else (echo   FAILED: see collab\run_log_045.txt)
)
echo.
echo RUN 13 of 14: B with the track land check, 1250 voyages   (started !time!)
if exist ..\results\plan045_2021-2025_revF_trackcheck_B_v2.json (
  echo   already finished, skipping
) else (
  echo ==== RUN: B with the track land check, 1250 voyages ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli mc --design ..\designs\revF_trackcheck_design.json --scenario ..\collab\runs_043a\plan_B.json --runs 1250 --from 2023-05-01 --to 2023-05-20 --years 2021,2022,2023,2024,2025 --out ..\results\plan045_2021-2025_revF_trackcheck_B_v2.json >> "%LOG%" 2>&1
  if exist ..\results\plan045_2021-2025_revF_trackcheck_B_v2.json .venv\Scripts\python.exe ..\collab\summarize_mc.py ..\results\plan045_2021-2025_revF_trackcheck_B_v2.json >> "%LOG%" 2>&1
  if exist ..\results\plan045_2021-2025_revF_trackcheck_B_v2.json (echo   finished !time!) else (echo   FAILED: see collab\run_log_045.txt)
)
echo.
echo RUN 14 of 14: B90 with the track land check, 1250 voyages   (started !time!)
if exist ..\results\plan045_2021-2025_revF_trackcheck_B90_v2.json (
  echo   already finished, skipping
) else (
  echo ==== RUN: B90 with the track land check, 1250 voyages ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli mc --design ..\designs\revF_trackcheck_design.json --scenario ..\collab\runs_043b\plan_B90.json --runs 1250 --from 2023-05-01 --to 2023-05-20 --years 2021,2022,2023,2024,2025 --out ..\results\plan045_2021-2025_revF_trackcheck_B90_v2.json >> "%LOG%" 2>&1
  if exist ..\results\plan045_2021-2025_revF_trackcheck_B90_v2.json .venv\Scripts\python.exe ..\collab\summarize_mc.py ..\results\plan045_2021-2025_revF_trackcheck_B90_v2.json >> "%LOG%" 2>&1
  if exist ..\results\plan045_2021-2025_revF_trackcheck_B90_v2.json (echo   finished !time!) else (echo   FAILED: see collab\run_log_045.txt)
)
echo.
echo ============================================================
echo  ALL DONE %date% %time%
echo ============================================================
echo === DONE %date% %time% >> "%LOG%"
endlocal
