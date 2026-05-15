@echo off
setlocal enabledelayedexpansion

echo ==========================================
echo Koperasi Simpan Pinjam - Setup Script
echo ==========================================
echo.

REM Check Python installation
echo Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH!
    echo Please install Python 3.8 or higher from https://www.python.org
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)

for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo Python version: %PYTHON_VERSION%
echo.

REM Create virtual environment
echo Creating virtual environment...
python -m venv venv

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

echo.
echo Installing dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt

echo.
echo ==========================================
echo Setup completed successfully!
echo ==========================================
echo.
echo To start the application, run:
echo.
echo   venv\Scripts\activate
echo   python app.py
echo.
echo Then open your browser to: http://localhost:5000
echo.
pause
