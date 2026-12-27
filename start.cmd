@echo off
rem Claude session board: start the local server (no console window) and open the browser.
cd /d "%~dp0"
set "PY="
pythonw -c "import sys" >nul 2>&1 && set "PY=pythonw"
if not defined PY pyw -3 -c "import sys" >nul 2>&1 && set "PY=pyw -3"
if not defined PY (
  echo Python 3.8 or newer is required: https://www.python.org/downloads/
  echo Check "Add python.exe to PATH" during setup, then run start.cmd again.
  pause
  exit /b 1
)
start "" %PY% "%~dp0board.py"
ping -n 3 127.0.0.1 >nul
start "" http://localhost:8787/
