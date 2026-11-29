@echo off
REM Run 044 part 2: Mindelo windows and BVI holds, five winters, Rev F
REM Written by collab/runs_043a/make_runs.py (26 Nov 2026). A run whose result exists is skipped.
setlocal EnableDelayedExpansion
cd /d "%~dp0"
set PYTHONIOENCODING=utf-8
set PYTHONUNBUFFERED=1
set LOG=..\collab\run_log_044b_ew.txt
set DRONE_SIM_HOME=%~dp0workspace_ew
if not exist workspace_ew\cache mkdir workspace_ew\cache
for %%f in (workspace\cache\*.*) do if not exist "workspace_ew\cache\%%~nxf" copy /y "%%f" "workspace_ew\cache\" >nul
echo ------------------------------------------------------------
echo  Run 044 part 2: Mindelo windows and BVI holds, five winters, Rev F: 8 runs
echo ------------------------------------------------------------
echo Run 044 part 2: Mindelo windows and BVI holds, five winters, Rev F, started %date% %time% >> "%LOG%"
echo.
echo RUN 1 of 8: Mindelo 15 Nov-10 Dec -> Norman ESE30   (started !time!)
if exist ..\results\ew044_2021-2025_revF_mindelo_nov__norman_offing_ESE30_v2.json (
  echo   already finished, skipping
  echo ==== RUN: Mindelo 15 Nov-10 Dec -> Norman ESE30 already finished, skipped ==== >> "%LOG%"
) else (
  echo ==== RUN: Mindelo 15 Nov-10 Dec -> Norman ESE30 ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli mc --design ..\designs\revF_design.json --scenario ..\collab\runs_044\ew_mindelo__norman_offing_ESE30.json --runs 1250 --from 2021-11-15 --to 2021-12-10 --years 2021,2022,2023,2024,2025 --out ..\results\ew044_2021-2025_revF_mindelo_nov__norman_offing_ESE30_v2.json >> "%LOG%" 2>&1
  if exist ..\results\ew044_2021-2025_revF_mindelo_nov__norman_offing_ESE30_v2.json .venv\Scripts\python.exe ..\collab\summarize_mc.py ..\results\ew044_2021-2025_revF_mindelo_nov__norman_offing_ESE30_v2.json >> "%LOG%" 2>&1
  if exist ..\results\ew044_2021-2025_revF_mindelo_nov__norman_offing_ESE30_v2.json .venv\Scripts\python.exe -m drone_sim.cli stormcheck --mc ..\results\ew044_2021-2025_revF_mindelo_nov__norman_offing_ESE30_v2.json --storm-csv ..\docs\data\hurdat2_atlantic_1981-2025_tropics.csv --out ..\results\ew044_2021-2025_revF_mindelo_nov__norman_offing_ESE30_v2_storms.json >> "%LOG%" 2>&1
  if exist ..\results\ew044_2021-2025_revF_mindelo_nov__norman_offing_ESE30_v2.json (echo   finished !time!) else (echo   FAILED: see ..\collab\run_log_044b_ew.txt)
)
echo.
echo RUN 2 of 8: Mindelo 11 Dec-10 Jan -> Norman ESE30   (started !time!)
if exist ..\results\ew044_2021-2025_revF_mindelo_dec__norman_offing_ESE30_v2.json (
  echo   already finished, skipping
  echo ==== RUN: Mindelo 11 Dec-10 Jan -> Norman ESE30 already finished, skipped ==== >> "%LOG%"
) else (
  echo ==== RUN: Mindelo 11 Dec-10 Jan -> Norman ESE30 ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli mc --design ..\designs\revF_design.json --scenario ..\collab\runs_044\ew_mindelo__norman_offing_ESE30.json --runs 1250 --from 2021-12-11 --to 2022-01-10 --years 2021,2022,2023,2024,2025 --out ..\results\ew044_2021-2025_revF_mindelo_dec__norman_offing_ESE30_v2.json >> "%LOG%" 2>&1
  if exist ..\results\ew044_2021-2025_revF_mindelo_dec__norman_offing_ESE30_v2.json .venv\Scripts\python.exe ..\collab\summarize_mc.py ..\results\ew044_2021-2025_revF_mindelo_dec__norman_offing_ESE30_v2.json >> "%LOG%" 2>&1
  if exist ..\results\ew044_2021-2025_revF_mindelo_dec__norman_offing_ESE30_v2.json .venv\Scripts\python.exe -m drone_sim.cli stormcheck --mc ..\results\ew044_2021-2025_revF_mindelo_dec__norman_offing_ESE30_v2.json --storm-csv ..\docs\data\hurdat2_atlantic_1981-2025_tropics.csv --out ..\results\ew044_2021-2025_revF_mindelo_dec__norman_offing_ESE30_v2_storms.json >> "%LOG%" 2>&1
  if exist ..\results\ew044_2021-2025_revF_mindelo_dec__norman_offing_ESE30_v2.json (echo   finished !time!) else (echo   FAILED: see ..\collab\run_log_044b_ew.txt)
)
echo.
echo RUN 3 of 8: Mindelo 11 Jan-5 Feb -> Norman ESE30 (119-day cap)   (started !time!)
if exist ..\results\ew044_2022-2026_revF_mindelo_jan__norman_offing_ESE30_cap119_v2.json (
  echo   already finished, skipping
  echo ==== RUN: Mindelo 11 Jan-5 Feb -> Norman ESE30 (119-day cap) already finished, skipped ==== >> "%LOG%"
) else (
  echo ==== RUN: Mindelo 11 Jan-5 Feb -> Norman ESE30 (119-day cap) ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli mc --design ..\designs\revF_design.json --scenario ..\collab\runs_044\ew_mindelo__norman_offing_ESE30_cap119.json --runs 1250 --from 2022-01-11 --to 2022-02-05 --years 2022,2023,2024,2025,2026 --out ..\results\ew044_2022-2026_revF_mindelo_jan__norman_offing_ESE30_cap119_v2.json >> "%LOG%" 2>&1
  if exist ..\results\ew044_2022-2026_revF_mindelo_jan__norman_offing_ESE30_cap119_v2.json .venv\Scripts\python.exe ..\collab\summarize_mc.py ..\results\ew044_2022-2026_revF_mindelo_jan__norman_offing_ESE30_cap119_v2.json >> "%LOG%" 2>&1
  if exist ..\results\ew044_2022-2026_revF_mindelo_jan__norman_offing_ESE30_cap119_v2.json .venv\Scripts\python.exe -m drone_sim.cli stormcheck --mc ..\results\ew044_2022-2026_revF_mindelo_jan__norman_offing_ESE30_cap119_v2.json --storm-csv ..\docs\data\hurdat2_atlantic_1981-2025_tropics.csv --out ..\results\ew044_2022-2026_revF_mindelo_jan__norman_offing_ESE30_cap119_v2_storms.json >> "%LOG%" 2>&1
  if exist ..\results\ew044_2022-2026_revF_mindelo_jan__norman_offing_ESE30_cap119_v2.json (echo   finished !time!) else (echo   FAILED: see ..\collab\run_log_044b_ew.txt)
)
echo.
echo RUN 4 of 8: Mindelo 15 Nov-10 Dec -> Anegada N45   (started !time!)
if exist ..\results\ew044_2021-2025_revF_mindelo_nov__anegada_west_N45_v2.json (
  echo   already finished, skipping
  echo ==== RUN: Mindelo 15 Nov-10 Dec -> Anegada N45 already finished, skipped ==== >> "%LOG%"
) else (
  echo ==== RUN: Mindelo 15 Nov-10 Dec -> Anegada N45 ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli mc --design ..\designs\revF_design.json --scenario ..\collab\runs_044\ew_mindelo__anegada_west_N45.json --runs 1250 --from 2021-11-15 --to 2021-12-10 --years 2021,2022,2023,2024,2025 --out ..\results\ew044_2021-2025_revF_mindelo_nov__anegada_west_N45_v2.json >> "%LOG%" 2>&1
  if exist ..\results\ew044_2021-2025_revF_mindelo_nov__anegada_west_N45_v2.json .venv\Scripts\python.exe ..\collab\summarize_mc.py ..\results\ew044_2021-2025_revF_mindelo_nov__anegada_west_N45_v2.json >> "%LOG%" 2>&1
  if exist ..\results\ew044_2021-2025_revF_mindelo_nov__anegada_west_N45_v2.json .venv\Scripts\python.exe -m drone_sim.cli stormcheck --mc ..\results\ew044_2021-2025_revF_mindelo_nov__anegada_west_N45_v2.json --storm-csv ..\docs\data\hurdat2_atlantic_1981-2025_tropics.csv --out ..\results\ew044_2021-2025_revF_mindelo_nov__anegada_west_N45_v2_storms.json >> "%LOG%" 2>&1
  if exist ..\results\ew044_2021-2025_revF_mindelo_nov__anegada_west_N45_v2.json (echo   finished !time!) else (echo   FAILED: see ..\collab\run_log_044b_ew.txt)
)
echo.
echo RUN 5 of 8: BVI hold norman_offing   (started !time!)
if exist ..\results\hold044_2022-2026_revF_station_norman_offing_v2.json (
  echo   already finished, skipping
  echo ==== RUN: BVI hold norman_offing already finished, skipped ==== >> "%LOG%"
) else (
  echo ==== RUN: BVI hold norman_offing ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli mc --design ..\designs\revF_design.json --scenario ..\collab\runs_043a\hold_station_norman_offing.json --runs 625 --from 2022-02-01 --to 2022-04-30 --years 2022,2023,2024,2025,2026 --out ..\results\hold044_2022-2026_revF_station_norman_offing_v2.json >> "%LOG%" 2>&1
  if exist ..\results\hold044_2022-2026_revF_station_norman_offing_v2.json .venv\Scripts\python.exe ..\collab\summarize_mc.py ..\results\hold044_2022-2026_revF_station_norman_offing_v2.json >> "%LOG%" 2>&1
  if exist ..\results\hold044_2022-2026_revF_station_norman_offing_v2.json (echo   finished !time!) else (echo   FAILED: see ..\collab\run_log_044b_ew.txt)
)
echo.
echo RUN 6 of 8: BVI hold norman_offing_ESE30   (started !time!)
if exist ..\results\hold044_2022-2026_revF_station_norman_offing_ESE30_v2.json (
  echo   already finished, skipping
  echo ==== RUN: BVI hold norman_offing_ESE30 already finished, skipped ==== >> "%LOG%"
) else (
  echo ==== RUN: BVI hold norman_offing_ESE30 ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli mc --design ..\designs\revF_design.json --scenario ..\collab\runs_043c\hold_station_norman_offing_ESE30.json --runs 625 --from 2022-02-01 --to 2022-04-30 --years 2022,2023,2024,2025,2026 --out ..\results\hold044_2022-2026_revF_station_norman_offing_ESE30_v2.json >> "%LOG%" 2>&1
  if exist ..\results\hold044_2022-2026_revF_station_norman_offing_ESE30_v2.json .venv\Scripts\python.exe ..\collab\summarize_mc.py ..\results\hold044_2022-2026_revF_station_norman_offing_ESE30_v2.json >> "%LOG%" 2>&1
  if exist ..\results\hold044_2022-2026_revF_station_norman_offing_ESE30_v2.json (echo   finished !time!) else (echo   FAILED: see ..\collab\run_log_044b_ew.txt)
)
echo.
echo RUN 7 of 8: BVI hold anegada_west   (started !time!)
if exist ..\results\hold044_2022-2026_revF_station_anegada_west_v2.json (
  echo   already finished, skipping
  echo ==== RUN: BVI hold anegada_west already finished, skipped ==== >> "%LOG%"
) else (
  echo ==== RUN: BVI hold anegada_west ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli mc --design ..\designs\revF_design.json --scenario ..\collab\runs_043a\hold_station_anegada_west.json --runs 625 --from 2022-02-01 --to 2022-04-30 --years 2022,2023,2024,2025,2026 --out ..\results\hold044_2022-2026_revF_station_anegada_west_v2.json >> "%LOG%" 2>&1
  if exist ..\results\hold044_2022-2026_revF_station_anegada_west_v2.json .venv\Scripts\python.exe ..\collab\summarize_mc.py ..\results\hold044_2022-2026_revF_station_anegada_west_v2.json >> "%LOG%" 2>&1
  if exist ..\results\hold044_2022-2026_revF_station_anegada_west_v2.json (echo   finished !time!) else (echo   FAILED: see ..\collab\run_log_044b_ew.txt)
)
echo.
echo RUN 8 of 8: BVI hold anegada_west_N45   (started !time!)
if exist ..\results\hold044_2022-2026_revF_station_anegada_west_N45_v2.json (
  echo   already finished, skipping
  echo ==== RUN: BVI hold anegada_west_N45 already finished, skipped ==== >> "%LOG%"
) else (
  echo ==== RUN: BVI hold anegada_west_N45 ==== >> "%LOG%"
  .venv\Scripts\python.exe -m drone_sim.cli mc --design ..\designs\revF_design.json --scenario ..\collab\runs_043c\hold_station_anegada_west_N45.json --runs 625 --from 2022-02-01 --to 2022-04-30 --years 2022,2023,2024,2025,2026 --out ..\results\hold044_2022-2026_revF_station_anegada_west_N45_v2.json >> "%LOG%" 2>&1
  if exist ..\results\hold044_2022-2026_revF_station_anegada_west_N45_v2.json .venv\Scripts\python.exe ..\collab\summarize_mc.py ..\results\hold044_2022-2026_revF_station_anegada_west_N45_v2.json >> "%LOG%" 2>&1
  if exist ..\results\hold044_2022-2026_revF_station_anegada_west_N45_v2.json (echo   finished !time!) else (echo   FAILED: see ..\collab\run_log_044b_ew.txt)
)
echo === DONE %date% %time% >> "%LOG%"
endlocal
