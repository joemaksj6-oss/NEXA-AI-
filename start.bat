@echo off
cd /d "%~dp0"
set PY=python
where py >nul 2>nul && set PY=py
start "" cmd /c "timeout /t 2 >nul & start http://localhost:8000/nexa.html"
%PY% -m http.server 8000 --bind 127.0.0.1
pause
