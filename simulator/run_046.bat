@echo off
REM Run 046: plan B with the corrected simulator. Written by collab/runs_046/make_runs.py (22 Dec 2026).
REM 5 Monte Carlo runs of 1250 voyages, about 3 h each. Finished runs are skipped, so it can be stopped and restarted.
setlocal EnableDelayedExpansion
cd /d "%~dp0"
set PYTHONIOENCODING=utf-8
set PYTHONUNBUFFERED=1
set LOG=..\collab\run_log_046.txt
echo ============================================================
echo  Run 046: plan B with the corrected simulator - 5 Monte Carlo runs, about 12 to 18 hours
echo  Log: collab\run_log_046.txt. Started %date% %time%
echo ============================================================
echo Run 046 started %date% %time% >> "%LOG%"
echo.
echo RUN 1 of 5: plan B corrected, 1250 voyages   (started !time!)
if exist ..\results\plan046_2021-2025_corrected_B_v2.json (
  echo   already finished, skipping
) else (
  echo ==== RUN: plan B corrected ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli mc --design ..\designs\revF_corrected_design.json --scenario ..\collab\runs_046\plan_B_corrected.json --runs 1250 --from 2023-05-01 --to 2023-05-20 --years 2021,2022,2023,2024,2025 --out ..\results\plan046_2021-2025_corrected_B_v2.json >> "%LOG%" 2>&1
  if exist ..\results\plan046_2021-2025_corrected_B_v2.json .venv\Scripts\python.exe ..\collab\summarize_mc.py ..\results\plan046_2021-2025_corrected_B_v2.json >> "%LOG%" 2>&1
  if exist ..\results\plan046_2021-2025_corrected_B_v2.json (echo   finished !time!) else (echo   FAILED: see collab\run_log_046.txt)
)
echo.
echo RUN 2 of 5: corrected, autopilot at 2.25 W, 1250 voyages   (started !time!)
if exist ..\results\plan046_2021-2025_ap225_B_v2.json (
  echo   already finished, skipping
) else (
  echo ==== RUN: corrected, autopilot at 2.25 W ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli mc --design ..\designs\revF_corrected_ap225_design.json --scenario ..\collab\runs_046\plan_B_corrected.json --runs 1250 --from 2023-05-01 --to 2023-05-20 --years 2021,2022,2023,2024,2025 --out ..\results\plan046_2021-2025_ap225_B_v2.json >> "%LOG%" 2>&1
  if exist ..\results\plan046_2021-2025_ap225_B_v2.json .venv\Scripts\python.exe ..\collab\summarize_mc.py ..\results\plan046_2021-2025_ap225_B_v2.json >> "%LOG%" 2>&1
  if exist ..\results\plan046_2021-2025_ap225_B_v2.json (echo   finished !time!) else (echo   FAILED: see collab\run_log_046.txt)
)
echo.
echo RUN 3 of 5: corrected, no untested credits, 1250 voyages   (started !time!)
if exist ..\results\plan046_2021-2025_nocredit_B_v2.json (
  echo   already finished, skipping
) else (
  echo ==== RUN: corrected, no untested credits ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli mc --design ..\designs\revF_corrected_nocredit_design.json --scenario ..\collab\runs_046\plan_B_historical.json --runs 1250 --from 2023-05-01 --to 2023-05-20 --years 2021,2022,2023,2024,2025 --out ..\results\plan046_2021-2025_nocredit_B_v2.json >> "%LOG%" 2>&1
  if exist ..\results\plan046_2021-2025_nocredit_B_v2.json .venv\Scripts\python.exe ..\collab\summarize_mc.py ..\results\plan046_2021-2025_nocredit_B_v2.json >> "%LOG%" 2>&1
  if exist ..\results\plan046_2021-2025_nocredit_B_v2.json (echo   finished !time!) else (echo   FAILED: see collab\run_log_046.txt)
)
echo.
echo RUN 4 of 5: corrected, wider pass south of Scilly, 1250 voyages   (started !time!)
if exist ..\results\plan046_2021-2025_wide_B_v2.json (
  echo   already finished, skipping
) else (
  echo ==== RUN: corrected, wider pass south of Scilly ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli mc --design ..\designs\revF_corrected_design.json --scenario ..\collab\runs_046\plan_B_wide.json --runs 1250 --from 2023-05-01 --to 2023-05-20 --years 2021,2022,2023,2024,2025 --out ..\results\plan046_2021-2025_wide_B_v2.json >> "%LOG%" 2>&1
  if exist ..\results\plan046_2021-2025_wide_B_v2.json .venv\Scripts\python.exe ..\collab\summarize_mc.py ..\results\plan046_2021-2025_wide_B_v2.json >> "%LOG%" 2>&1
  if exist ..\results\plan046_2021-2025_wide_B_v2.json (echo   finished !time!) else (echo   FAILED: see collab\run_log_046.txt)
)
echo.
echo RUN 5 of 5: corrected, 12 hour land look-ahead, 1250 voyages   (started !time!)
if exist ..\results\plan046_2021-2025_hours12_B_v2.json (
  echo   already finished, skipping
) else (
  echo ==== RUN: corrected, 12 hour land look-ahead ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli mc --design ..\designs\revF_corrected_hours12_design.json --scenario ..\collab\runs_046\plan_B_corrected.json --runs 1250 --from 2023-05-01 --to 2023-05-20 --years 2021,2022,2023,2024,2025 --out ..\results\plan046_2021-2025_hours12_B_v2.json >> "%LOG%" 2>&1
  if exist ..\results\plan046_2021-2025_hours12_B_v2.json .venv\Scripts\python.exe ..\collab\summarize_mc.py ..\results\plan046_2021-2025_hours12_B_v2.json >> "%LOG%" 2>&1
  if exist ..\results\plan046_2021-2025_hours12_B_v2.json (echo   finished !time!) else (echo   FAILED: see collab\run_log_046.txt)
)
echo.
echo ============================================================
echo  ALL DONE %date% %time%
echo ============================================================
echo === DONE %date% %time% >> "%LOG%"
endlocal
