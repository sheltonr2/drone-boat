@echo off
REM Proves the silent check still starts jobs. Writes one line and ends.
cd /d "%~dp0"
echo ============================================================
echo  Run queue test: this window closes by itself
echo ============================================================
echo TEST JOB RAN %date% %time% >> queue\quiet_setup_log.txt
exit /b 0
