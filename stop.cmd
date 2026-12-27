@echo off
rem Stop the board server listening on port 8787.
for /f "tokens=5" %%p in ('netstat -ano ^| findstr /c:"127.0.0.1:8787 " ^| findstr LISTENING') do taskkill /PID %%p /F
ping -n 3 127.0.0.1 >nul
