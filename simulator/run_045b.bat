@echo off
REM Run 045b: Scilly, August 2025, with a finer land check. Written by collab/runs_045b/make_runs.py (30 Nov 2026).
REM Part 1 diagnostic (minutes), part 2 B and B90 with the fine and track land checks (about 3.5 h). Finished runs are skipped.
setlocal EnableDelayedExpansion
cd /d "%~dp0"
set PYTHONIOENCODING=utf-8
set PYTHONUNBUFFERED=1
set LOG=..\collab\run_log_045b.txt
echo ============================================================
echo  Run 045b: Scilly with a finer land check - 12 diagnostic voyages, then 2 Monte Carlo runs, about 3.5 hours
echo  Log: collab\run_log_045b.txt. Started %date% %time%
echo ============================================================
echo Run 045b started %date% %time% >> "%LOG%"
echo.
echo RUN 1 of 14: diagnostic B90_1174, fine check   (started !time!)
if exist ..\results\diag045b_B90_1174_fine.json (
  echo   already finished, skipping
) else (
  echo ==== RUN: diagnostic B90_1174, fine check ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli voyage --design ..\designs\revF_finecheck_design.json --scenario ..\collab\runs_045\diag_B90_1174.json --out ..\results\diag045b_B90_1174_fine.json >> "%LOG%" 2>&1
  if exist ..\results\diag045b_B90_1174_fine.json (echo   finished !time!) else (echo   FAILED: see collab\run_log_045b.txt)
)
echo.
echo RUN 2 of 14: diagnostic B90_1174, finetrack check   (started !time!)
if exist ..\results\diag045b_B90_1174_finetrack.json (
  echo   already finished, skipping
) else (
  echo ==== RUN: diagnostic B90_1174, finetrack check ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli voyage --design ..\designs\revF_finetrackcheck_design.json --scenario ..\collab\runs_045\diag_B90_1174.json --out ..\results\diag045b_B90_1174_finetrack.json >> "%LOG%" 2>&1
  if exist ..\results\diag045b_B90_1174_finetrack.json (echo   finished !time!) else (echo   FAILED: see collab\run_log_045b.txt)
)
echo.
echo RUN 3 of 14: diagnostic B90_1314, fine check   (started !time!)
if exist ..\results\diag045b_B90_1314_fine.json (
  echo   already finished, skipping
) else (
  echo ==== RUN: diagnostic B90_1314, fine check ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli voyage --design ..\designs\revF_finecheck_design.json --scenario ..\collab\runs_045\diag_B90_1314.json --out ..\results\diag045b_B90_1314_fine.json >> "%LOG%" 2>&1
  if exist ..\results\diag045b_B90_1314_fine.json (echo   finished !time!) else (echo   FAILED: see collab\run_log_045b.txt)
)
echo.
echo RUN 4 of 14: diagnostic B90_1314, finetrack check   (started !time!)
if exist ..\results\diag045b_B90_1314_finetrack.json (
  echo   already finished, skipping
) else (
  echo ==== RUN: diagnostic B90_1314, finetrack check ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli voyage --design ..\designs\revF_finetrackcheck_design.json --scenario ..\collab\runs_045\diag_B90_1314.json --out ..\results\diag045b_B90_1314_finetrack.json >> "%LOG%" 2>&1
  if exist ..\results\diag045b_B90_1314_finetrack.json (echo   finished !time!) else (echo   FAILED: see collab\run_log_045b.txt)
)
echo.
echo RUN 5 of 14: diagnostic B90_1694, fine check   (started !time!)
if exist ..\results\diag045b_B90_1694_fine.json (
  echo   already finished, skipping
) else (
  echo ==== RUN: diagnostic B90_1694, fine check ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli voyage --design ..\designs\revF_finecheck_design.json --scenario ..\collab\runs_045\diag_B90_1694.json --out ..\results\diag045b_B90_1694_fine.json >> "%LOG%" 2>&1
  if exist ..\results\diag045b_B90_1694_fine.json (echo   finished !time!) else (echo   FAILED: see collab\run_log_045b.txt)
)
echo.
echo RUN 6 of 14: diagnostic B90_1694, finetrack check   (started !time!)
if exist ..\results\diag045b_B90_1694_finetrack.json (
  echo   already finished, skipping
) else (
  echo ==== RUN: diagnostic B90_1694, finetrack check ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli voyage --design ..\designs\revF_finetrackcheck_design.json --scenario ..\collab\runs_045\diag_B90_1694.json --out ..\results\diag045b_B90_1694_finetrack.json >> "%LOG%" 2>&1
  if exist ..\results\diag045b_B90_1694_finetrack.json (echo   finished !time!) else (echo   FAILED: see collab\run_log_045b.txt)
)
echo.
echo RUN 7 of 14: diagnostic B90_2034, fine check   (started !time!)
if exist ..\results\diag045b_B90_2034_fine.json (
  echo   already finished, skipping
) else (
  echo ==== RUN: diagnostic B90_2034, fine check ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli voyage --design ..\designs\revF_finecheck_design.json --scenario ..\collab\runs_045\diag_B90_2034.json --out ..\results\diag045b_B90_2034_fine.json >> "%LOG%" 2>&1
  if exist ..\results\diag045b_B90_2034_fine.json (echo   finished !time!) else (echo   FAILED: see collab\run_log_045b.txt)
)
echo.
echo RUN 8 of 14: diagnostic B90_2034, finetrack check   (started !time!)
if exist ..\results\diag045b_B90_2034_finetrack.json (
  echo   already finished, skipping
) else (
  echo ==== RUN: diagnostic B90_2034, finetrack check ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli voyage --design ..\designs\revF_finetrackcheck_design.json --scenario ..\collab\runs_045\diag_B90_2034.json --out ..\results\diag045b_B90_2034_finetrack.json >> "%LOG%" 2>&1
  if exist ..\results\diag045b_B90_2034_finetrack.json (echo   finished !time!) else (echo   FAILED: see collab\run_log_045b.txt)
)
echo.
echo RUN 9 of 14: diagnostic B_1174, fine check   (started !time!)
if exist ..\results\diag045b_B_1174_fine.json (
  echo   already finished, skipping
) else (
  echo ==== RUN: diagnostic B_1174, fine check ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli voyage --design ..\designs\revF_finecheck_design.json --scenario ..\collab\runs_045\diag_B_1174.json --out ..\results\diag045b_B_1174_fine.json >> "%LOG%" 2>&1
  if exist ..\results\diag045b_B_1174_fine.json (echo   finished !time!) else (echo   FAILED: see collab\run_log_045b.txt)
)
echo.
echo RUN 10 of 14: diagnostic B_1174, finetrack check   (started !time!)
if exist ..\results\diag045b_B_1174_finetrack.json (
  echo   already finished, skipping
) else (
  echo ==== RUN: diagnostic B_1174, finetrack check ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli voyage --design ..\designs\revF_finetrackcheck_design.json --scenario ..\collab\runs_045\diag_B_1174.json --out ..\results\diag045b_B_1174_finetrack.json >> "%LOG%" 2>&1
  if exist ..\results\diag045b_B_1174_finetrack.json (echo   finished !time!) else (echo   FAILED: see collab\run_log_045b.txt)
)
echo.
echo RUN 11 of 14: diagnostic B_1284, fine check   (started !time!)
if exist ..\results\diag045b_B_1284_fine.json (
  echo   already finished, skipping
) else (
  echo ==== RUN: diagnostic B_1284, fine check ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli voyage --design ..\designs\revF_finecheck_design.json --scenario ..\collab\runs_045\diag_B_1284.json --out ..\results\diag045b_B_1284_fine.json >> "%LOG%" 2>&1
  if exist ..\results\diag045b_B_1284_fine.json (echo   finished !time!) else (echo   FAILED: see collab\run_log_045b.txt)
)
echo.
echo RUN 12 of 14: diagnostic B_1284, finetrack check   (started !time!)
if exist ..\results\diag045b_B_1284_finetrack.json (
  echo   already finished, skipping
) else (
  echo ==== RUN: diagnostic B_1284, finetrack check ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli voyage --design ..\designs\revF_finetrackcheck_design.json --scenario ..\collab\runs_045\diag_B_1284.json --out ..\results\diag045b_B_1284_finetrack.json >> "%LOG%" 2>&1
  if exist ..\results\diag045b_B_1284_finetrack.json (echo   finished !time!) else (echo   FAILED: see collab\run_log_045b.txt)
)
echo.
echo RUN 13 of 14: B with the fine and track land checks, 1250 voyages   (started !time!)
if exist ..\results\plan045b_2021-2025_revF_finetrack_B_v2.json (
  echo   already finished, skipping
) else (
  echo ==== RUN: B with the fine and track land checks, 1250 voyages ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli mc --design ..\designs\revF_finetrackcheck_design.json --scenario ..\collab\runs_043a\plan_B.json --runs 1250 --from 2023-05-01 --to 2023-05-20 --years 2021,2022,2023,2024,2025 --out ..\results\plan045b_2021-2025_revF_finetrack_B_v2.json >> "%LOG%" 2>&1
  if exist ..\results\plan045b_2021-2025_revF_finetrack_B_v2.json .venv\Scripts\python.exe ..\collab\summarize_mc.py ..\results\plan045b_2021-2025_revF_finetrack_B_v2.json >> "%LOG%" 2>&1
  if exist ..\results\plan045b_2021-2025_revF_finetrack_B_v2.json (echo   finished !time!) else (echo   FAILED: see collab\run_log_045b.txt)
)
echo.
echo RUN 14 of 14: B90 with the fine and track land checks, 1250 voyages   (started !time!)
if exist ..\results\plan045b_2021-2025_revF_finetrack_B90_v2.json (
  echo   already finished, skipping
) else (
  echo ==== RUN: B90 with the fine and track land checks, 1250 voyages ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli mc --design ..\designs\revF_finetrackcheck_design.json --scenario ..\collab\runs_043b\plan_B90.json --runs 1250 --from 2023-05-01 --to 2023-05-20 --years 2021,2022,2023,2024,2025 --out ..\results\plan045b_2021-2025_revF_finetrack_B90_v2.json >> "%LOG%" 2>&1
  if exist ..\results\plan045b_2021-2025_revF_finetrack_B90_v2.json .venv\Scripts\python.exe ..\collab\summarize_mc.py ..\results\plan045b_2021-2025_revF_finetrack_B90_v2.json >> "%LOG%" 2>&1
  if exist ..\results\plan045b_2021-2025_revF_finetrack_B90_v2.json (echo   finished !time!) else (echo   FAILED: see collab\run_log_045b.txt)
)
echo.
echo ============================================================
echo  ALL DONE %date% %time%
echo ============================================================
echo === DONE %date% %time% >> "%LOG%"
endlocal
