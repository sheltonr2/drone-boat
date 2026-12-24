' Quiet check for the run queue (24 Dec 2026). The scheduled task "DroneBoatRunQueue" starts this every 5 minutes with
' wscript.exe, which has no window. If no request is waiting it ends, so nothing appears on screen. If one is waiting it
' starts run_queue.bat in a normal window, so runs still show their banner and progress. run_queue.bat still decides what
' may run: only run_*.bat files in this folder.
Option Explicit
Dim fso, sh, here, q, f, waiting, unlock
If WScript.Arguments.Count > 0 Then
  WScript.Echo "READY"
  WScript.Quit 0
End If
Set fso = CreateObject("Scripting.FileSystemObject")
Set sh = CreateObject("WScript.Shell")
here = fso.GetParentFolderName(WScript.ScriptFullName)
q = here & "\queue"
If Not fso.FolderExists(q) Then WScript.Quit 0
waiting = False
unlock = False
For Each f In fso.GetFolder(q).Files
  If LCase(fso.GetExtensionName(f.Name)) = "run" Then waiting = True
  If LCase(f.Name) = "unlock.run" Then unlock = True
Next
If Not waiting Then WScript.Quit 0
' run_queue_window.bat is open: it does the work
If fso.FileExists(q & "\window.lock") Then
  If (Now - fso.GetFile(q & "\window.lock").DateLastModified) * 1440 < 3 Then WScript.Quit 0
End If
' a job is running: wait for the next check (a lock over 5 days old is cleared by run_queue.bat)
If fso.FolderExists(q & "\running.lock.d") And Not unlock Then
  If Now - fso.GetFolder(q & "\running.lock.d").DateCreated <= 5 Then WScript.Quit 0
End If
sh.CurrentDirectory = here
' 4 = show the window without taking the keyboard; True = wait, so the task counts as running until the job ends
sh.Run "cmd.exe /c .\run_queue.bat", 4, True
