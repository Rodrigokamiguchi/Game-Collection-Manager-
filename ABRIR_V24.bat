@echo off
cd /d "%~dp0"
if not exist .venv\Scripts\python.exe py -3 -m venv .venv
if errorlevel 1 goto erro
.venv\Scripts\python.exe -c "import PySide6" 2>nul
if errorlevel 1 .venv\Scripts\python.exe -m pip install PySide6
if errorlevel 1 goto erro
.venv\Scripts\python.exe main.py
if errorlevel 1 goto erro
exit /b
:erro
pause
