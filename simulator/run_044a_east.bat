@echo off
REM Run 044 part 1: eastbound plans and the Cornwall hold, five years, Rev F
REM Written by collab/runs_043a/make_runs.py (26 Nov 2026). A run whose result exists is skipped.
setlocal EnableDelayedExpansion
cd /d "%~dp0"
set PYTHONIOENCODING=utf-8
set PYTHONUNBUFFERED=1
set LOG=..\collab\run_log_044a_east.txt
echo ------------------------------------------------------------
echo  Run 044 part 1: eastbound plans and the Cornwall hold, five years, Rev F: 4 runs
echo ------------------------------------------------------------
echo Run 044 part 1: eastbound plans and the Cornwall hold, five years, Rev F, started %date% %time% >> "%LOG%"
echo.
echo RUN 1 of 4: B (the plan)   (started !time!)
if exist ..\results\plan044_2021-2025_revF_B_v2.json (
  echo   already finished, skipping
  echo ==== RUN: B (the plan) already finished, skipped ==== >> "%LOG%"
) else (
  echo ==== RUN: B (the plan) ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli mc --design ..\designs\revF_design.json --scenario ..\collab\runs_043a\plan_B.json --runs 1250 --from 2023-05-01 --to 2023-05-20 --years 2021,2022,2023,2024,2025 --out ..\results\plan044_2021-2025_revF_B_v2.json >> "%LOG%" 2>&1
  if exist ..\results\plan044_2021-2025_revF_B_v2.json .venv\Scripts\python.exe ..\collab\summarize_mc.py ..\results\plan044_2021-2025_revF_B_v2.json >> "%LOG%" 2>&1
  if exist ..\results\plan044_2021-2025_revF_B_v2.json .venv\Scripts\python.exe -m drone_sim.cli stormcheck --mc ..\results\plan044_2021-2025_revF_B_v2.json --out ..\results\plan044_2021-2025_revF_B_v2_storms.json >> "%LOG%" 2>&1
  if exist ..\results\plan044_2021-2025_revF_B_v2.json (echo   finished !time!) else (echo   FAILED: see ..\collab\run_log_044a_east.txt)
)
echo.
echo RUN 2 of 4: B90 (recommended)   (started !time!)
if exist ..\results\plan044_2021-2025_revF_B90_v2.json (
  echo   already finished, skipping
  echo ==== RUN: B90 (recommended) already finished, skipped ==== >> "%LOG%"
) else (
  echo ==== RUN: B90 (recommended) ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli mc --design ..\designs\revF_design.json --scenario ..\collab\runs_043b\plan_B90.json --runs 1250 --from 2023-05-01 --to 2023-05-20 --years 2021,2022,2023,2024,2025 --out ..\results\plan044_2021-2025_revF_B90_v2.json >> "%LOG%" 2>&1
  if exist ..\results\plan044_2021-2025_revF_B90_v2.json .venv\Scripts\python.exe ..\collab\summarize_mc.py ..\results\plan044_2021-2025_revF_B90_v2.json >> "%LOG%" 2>&1
  if exist ..\results\plan044_2021-2025_revF_B90_v2.json .venv\Scripts\python.exe -m drone_sim.cli stormcheck --mc ..\results\plan044_2021-2025_revF_B90_v2.json --out ..\results\plan044_2021-2025_revF_B90_v2_storms.json >> "%LOG%" 2>&1
  if exist ..\results\plan044_2021-2025_revF_B90_v2.json (echo   finished !time!) else (echo   FAILED: see ..\collab\run_log_044a_east.txt)
)
echo.
echo RUN 3 of 4: B90 launched 21 May-15 Jun   (started !time!)
if exist ..\results\plan044_2021-2025_revF_B90_latemay_v2.json (
  echo   already finished, skipping
  echo ==== RUN: B90 launched 21 May-15 Jun already finished, skipped ==== >> "%LOG%"
) else (
  echo ==== RUN: B90 launched 21 May-15 Jun ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli mc --design ..\designs\revF_design.json --scenario ..\collab\runs_043b\plan_B90.json --runs 1250 --from 2023-05-21 --to 2023-06-15 --years 2021,2022,2023,2024,2025 --out ..\results\plan044_2021-2025_revF_B90_latemay_v2.json >> "%LOG%" 2>&1
  if exist ..\results\plan044_2021-2025_revF_B90_latemay_v2.json .venv\Scripts\python.exe ..\collab\summarize_mc.py ..\results\plan044_2021-2025_revF_B90_latemay_v2.json >> "%LOG%" 2>&1
  if exist ..\results\plan044_2021-2025_revF_B90_latemay_v2.json .venv\Scripts\python.exe -m drone_sim.cli stormcheck --mc ..\results\plan044_2021-2025_revF_B90_latemay_v2.json --out ..\results\plan044_2021-2025_revF_B90_latemay_v2_storms.json >> "%LOG%" 2>&1
  if exist ..\results\plan044_2021-2025_revF_B90_latemay_v2.json (echo   finished !time!) else (echo   FAILED: see ..\collab\run_log_044a_east.txt)
)
echo.
echo RUN 4 of 4: Cornwall hold on the point   (started !time!)
if exist ..\results\hold044_2021-2025_revF_station_lizard_deep_v2.json (
  echo   already finished, skipping
  echo ==== RUN: Cornwall hold on the point already finished, skipped ==== >> "%LOG%"
) else (
  echo ==== RUN: Cornwall hold on the point ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli mc --design ..\designs\revF_design.json --scenario ..\collab\runs_043a\hold_station_lizard_deep.json --runs 625 --from 2023-08-15 --to 2023-10-15 --years 2021,2022,2023,2024,2025 --out ..\results\hold044_2021-2025_revF_station_lizard_deep_v2.json >> "%LOG%" 2>&1
  if exist ..\results\hold044_2021-2025_revF_station_lizard_deep_v2.json .venv\Scripts\python.exe ..\collab\summarize_mc.py ..\results\hold044_2021-2025_revF_station_lizard_deep_v2.json >> "%LOG%" 2>&1
  if exist ..\results\hold044_2021-2025_revF_station_lizard_deep_v2.json (echo   finished !time!) else (echo   FAILED: see ..\collab\run_log_044a_east.txt)
)
echo === DONE %date% %time% >> "%LOG%"
endlocal
