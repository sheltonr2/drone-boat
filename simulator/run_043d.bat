@echo off
REM Run 043d: what the science payload costs (docs/Science_Payload.md). Test designs only; Rev F unchanged.
REM 4 runs, about 3 hours: three payloads on the eastbound B90 plan, then the core payload Mindelo to the BVI.
cd /d "%~dp0"
echo ============================================================
echo  Run 043d: science payload in the simulator - 4 runs, about 3 hours
echo  core (+0.12 kg, +1.2 Wh/day), full (+0.30 kg, +1.6 Wh/day), limit (+0.5 kg, +5 Wh/day), core westbound
echo  Started %date% %time%. Logs: collab\run_log_043d_*.txt
echo ============================================================
call run_043d_core_east.bat
call run_043d_full_east.bat
call run_043d_limit_east.bat
call run_043d_core_ew.bat
echo.
echo ============================================================
echo  ALL DONE %date% %time%
echo ============================================================
