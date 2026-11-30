@echo off
REM Run queue: started every 5 minutes by the Windows scheduled task "DroneBoatRunQueue" (see setup_run_queue.bat),
REM and every minute by run_queue_window.bat while that window is open.
REM It looks in the queue folder for a request file (*.run) whose one line names a batch file in THIS folder,
REM and runs it. Only names of the form run_<letters, digits, _ or ->.bat are accepted: no paths, no other commands.
REM One run at a time. Everything it does is written to queue\queue_log.txt.
REM
REM Locking (fixed 29 Nov 2026: two copies could start the same request and one deleted the other's lock):
REM   - the lock is a folder, queue\running.lock.d. Making a folder either works or fails in one step, so only one
REM     copy can hold it. The holder writes its own id into it, and removes it only if the id is still its own.
REM   - while the window runs a job, a hidden helper keeps queue\window.lock fresh, so the scheduled task stands aside.
REM   - a lock left by a crash or a power cut: put a file named unlock.run in the queue folder, or it clears itself
REM     after 5 days (longer than any run).
setlocal EnableExtensions EnableDelayedExpansion
cd /d "%~dp0"
if not exist queue mkdir queue
if not exist queue\done mkdir queue\done
if not exist queue\rejected mkdir queue\rejected
if exist queue\running.lock del queue\running.lock 2>nul
if exist queue\unlock.run (
  rmdir /s /q queue\running.lock.d 2>nul
  del queue\unlock.run
  echo %date% %time% UNLOCKED by unlock.run>> queue\queue_log.txt
)
if exist queue\running.lock.d (
  powershell -NoProfile -Command "exit [int](((Get-Date)-(Get-Item 'queue\running.lock.d').CreationTime).TotalDays -gt 5)" >nul 2>&1
  if not errorlevel 1 exit /b 0
  rmdir /s /q queue\running.lock.d 2>nul
  echo %date% %time% CLEARED a lock over 5 days old>> queue\queue_log.txt
)
REM If run_queue_window.bat is open (it touches queue\window.lock every minute), leave the work to it so the run shows in
REM its window; the scheduled task runs hidden on some PCs. A stale window.lock (over 3 minutes old) is ignored.
if "%~1"=="window" goto :lock
if exist queue\window.lock (
  powershell -NoProfile -Command "exit [int](((Get-Date)-(Get-Item 'queue\window.lock').LastWriteTime).TotalMinutes -lt 3)" >nul 2>&1
  if errorlevel 1 exit /b 0
)
:lock
set "REQ="
for %%F in (queue\*.run) do if not defined REQ set "REQ=%%~nxF"
if not defined REQ exit /b 0
mkdir queue\running.lock.d 2>nul || exit /b 0
set "ME=%COMPUTERNAME%-%RANDOM%%RANDOM%-%TIME::=%"
set "ME=!ME: =0!"
echo !ME!> queue\running.lock.d\owner
REM another copy may have taken the request between the look and the lock: look again now that we hold the lock
set "REQ="
for %%F in (queue\*.run) do if not defined REQ set "REQ=%%~nxF"
if not defined REQ goto :release
set "TARGET="
set /p TARGET=<"queue\!REQ!"
if not defined TARGET goto :reject
echo(!TARGET!| findstr /r /x "run_[A-Za-z0-9_-]*\.bat" >nul
if errorlevel 1 goto :reject
if not exist "!TARGET!" goto :reject
move /y "queue\!REQ!" "queue\done\!REQ!" >nul 2>&1
if errorlevel 1 goto :release
echo !TARGET!> queue\running.lock.d\target
echo ============================================================
echo  Run queue: starting !TARGET!
echo  (requested by queue\!REQ!, %date% %time%)
echo  You can keep using the PC. Closing this window stops the run.
echo ============================================================
echo %date% %time% STARTED !TARGET! (request !REQ!)>> queue\queue_log.txt
if "%~1"=="window" (
  start "" /b powershell -NoProfile -WindowStyle Hidden -Command "while ((Test-Path 'queue\running.lock.d\owner') -and ((Get-Content 'queue\running.lock.d\owner' -First 1).Trim() -eq '!ME!')) { (Get-Item 'queue\window.lock').LastWriteTime = Get-Date; Start-Sleep -Seconds 60 }"
)
call "!TARGET!" < nul
cd /d "%~dp0"
echo %date% %time% FINISHED !TARGET!>> queue\queue_log.txt
goto :release
:reject
echo %date% %time% REJECTED request !REQ! (not a run_*.bat file in this folder)>> queue\queue_log.txt
move /y "queue\!REQ!" "queue\rejected\!REQ!" >nul
:release
REM remove the lock only if it is still ours
set "OWNER="
if exist queue\running.lock.d\owner set /p OWNER=<queue\running.lock.d\owner
if "!OWNER!"=="!ME!" rmdir /s /q queue\running.lock.d 2>nul
exit /b 0
