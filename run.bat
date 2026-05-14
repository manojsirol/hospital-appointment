@echo off
REM Simple startup - uses venv Python directly
cd /d "%~dp0"
echo Starting Hospital App...
echo.
venv\Scripts\python.exe app.py
pause
