
@echo off
title University Website

echo ========================================
echo       University Website Launcher
echo ========================================
echo.

cd /d "%~dp0"

echo [1/4] Checking Python...
python --version
if errorlevel 1 (
    echo ERROR: Python is not installed or not added to PATH.
    pause
    exit /b 1
)

echo.
echo [2/4] Creating virtual environment if needed...
if not exist ".venv\Scripts\python.exe" (
    python -m venv .venv
    if errorlevel 1 (
        echo ERROR: Could not create virtual environment.
        pause
        exit /b 1
    )
)

echo.
echo [3/4] Installing dependencies...
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Dependency installation failed.
    pause
    exit /b 1
)

echo.
echo [4/4] Starting University Website...
echo.
".venv\Scripts\python.exe" app.py

echo.
echo Application stopped.
pause
