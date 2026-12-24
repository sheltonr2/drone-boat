@echo off
REM Makes the run queue's 5-minute check silent (24 Dec 2026): the scheduled task "DroneBoatRunQueue" starts
REM run_queue_quiet.vbs, which has no window, instead of run_queue.bat. Nothing else about the task changes.
REM Safe to run more than once. What it did is written to queue\quiet_setup_log.txt.
cd /d "%~dp0"
set "QLOG=queue\quiet_setup_log.txt"
echo ============================================================
echo  Drone boat run queue: stop the window that pops up
echo ============================================================
echo ==== %date% %time% >> "%QLOG%"
cscript //nologo run_queue_quiet.vbs check 2>&1 | findstr /x "READY" >nul
if errorlevel 1 goto :novbs
powershell -NoProfile -Command "$ErrorActionPreference='Stop'; $n='DroneBoatRunQueue'; $q=[char]34; $v=Join-Path (Get-Location).Path 'run_queue_quiet.vbs'; $o=(Get-ScheduledTask -TaskName $n).Actions[0]; 'before: '+$o.Execute+' '+$o.Arguments; $a=New-ScheduledTaskAction -Execute (Join-Path $env:SystemRoot 'System32\wscript.exe') -Argument ('//B //Nologo '+$q+$v+$q); Set-ScheduledTask -TaskName $n -Action $a | Out-Null; $t=Get-ScheduledTask -TaskName $n; 'after:  '+$t.Actions[0].Execute+' '+$t.Actions[0].Arguments; 'every:  '+$t.Triggers[0].Repetition.Interval+'  on battery stops: '+$t.Settings.StopIfGoingOnBatteries" >> "%QLOG%" 2>&1
if errorlevel 1 goto :failed
echo OK >> "%QLOG%"
echo Done. The check no longer opens a window. A window still opens when a job starts.
exit /b 0
:novbs
echo NOT CHANGED: Windows Script Host is off on this PC >> "%QLOG%"
echo Not changed: Windows Script Host is off on this PC. Tell Claude.
exit /b 1
:failed
echo FAILED: see above >> "%QLOG%"
echo Windows refused the change. Tell Claude; the details are in queue\quiet_setup_log.txt
exit /b 1
