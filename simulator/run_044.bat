@echo off
REM Run 044: the five-year re-runs (2021-2025 weather), Rev F, v2 coastlines. Approved by Randolph 26 Nov 2026.
REM About 9 hours: part 1 eastbound (4 runs, about 5 h), part 2 east-west (8 runs, about 4 h). Finished runs are skipped.
cd /d "%~dp0"
echo ============================================================
echo  Run 044: five-year re-runs, Rev F - 12 runs, about 9 hours
echo  Part 1 eastbound (about 5 h), then part 2 Mindelo and the BVI (about 4 h). Started %date% %time%
echo  Logs: collab\run_log_044a_east.txt and collab\run_log_044b_ew.txt
echo ============================================================
call run_044a_east.bat
call run_044b_ew.bat
echo.
echo ============================================================
echo  ALL DONE %date% %time%
echo ============================================================
