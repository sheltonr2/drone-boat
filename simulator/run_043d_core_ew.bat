@echo off
REM Run 043d: Rev F + core science payload, Mindelo to Norman ESE20
REM Written by collab/runs_043a/make_runs.py (26 Nov 2026). A run whose result exists is skipped.
setlocal EnableDelayedExpansion
cd /d "%~dp0"
set PYTHONIOENCODING=utf-8
set PYTHONUNBUFFERED=1
set LOG=..\collab\run_log_043d_core_ew.txt
set DRONE_SIM_HOME=%~dp0workspace_ew
if not exist workspace_ew\cache mkdir workspace_ew\cache
for %%f in (workspace\cache\*.*) do if not exist "workspace_ew\cache\%%~nxf" copy /y "%%f" "workspace_ew\cache\" >nul
echo ------------------------------------------------------------
echo  Run 043d: Rev F + core science payload, Mindelo to Norman ESE20: 1 runs
echo ------------------------------------------------------------
echo Run 043d: Rev F + core science payload, Mindelo to Norman ESE20, started %date% %time% >> "%LOG%"
echo.
echo RUN 1 of 1: Rev F + core payload: Mindelo 15 Nov-10 Dec -> norman_offing_ESE20   (started !time!)
if exist ..\results\ew043d_2021-2024_revF_scicore_mindelo_nov__norman_offing_ESE20_v2.json (
  echo   already finished, skipping
  echo ==== RUN: Rev F + core payload: Mindelo 15 Nov-10 Dec -> norman_offing_ESE20 already finished, skipped ==== >> "%LOG%"
) else (
  echo ==== RUN: Rev F + core payload: Mindelo 15 Nov-10 Dec -> norman_offing_ESE20 ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli mc --design ..\collab\runs_043d\revF_science_core_design.json --scenario ..\collab\runs_043c\ew_mindelo__norman_offing_ESE20.json --runs 1000 --from 2021-11-15 --to 2021-12-10 --years 2021,2022,2023,2024 --out ..\results\ew043d_2021-2024_revF_scicore_mindelo_nov__norman_offing_ESE20_v2.json >> "%LOG%" 2>&1
  if exist ..\results\ew043d_2021-2024_revF_scicore_mindelo_nov__norman_offing_ESE20_v2.json .venv\Scripts\python.exe ..\collab\summarize_mc.py ..\results\ew043d_2021-2024_revF_scicore_mindelo_nov__norman_offing_ESE20_v2.json >> "%LOG%" 2>&1
  if exist ..\results\ew043d_2021-2024_revF_scicore_mindelo_nov__norman_offing_ESE20_v2.json .venv\Scripts\python.exe -m drone_sim.cli stormcheck --mc ..\results\ew043d_2021-2024_revF_scicore_mindelo_nov__norman_offing_ESE20_v2.json --storm-csv ..\docs\data\hurdat2_atlantic_1981-2025_tropics.csv --out ..\results\ew043d_2021-2024_revF_scicore_mindelo_nov__norman_offing_ESE20_v2_storms.json >> "%LOG%" 2>&1
  if exist ..\results\ew043d_2021-2024_revF_scicore_mindelo_nov__norman_offing_ESE20_v2.json (echo   finished !time!) else (echo   FAILED: see ..\collab\run_log_043d_core_ew.txt)
)
echo === DONE %date% %time% >> "%LOG%"
endlocal
