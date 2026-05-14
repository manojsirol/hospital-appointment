@echo off
REM Hospital App - Quick Start Script
REM This script installs dependencies and starts the Flask app

echo.
echo ============================================================
echo  HOSPITAL APP - FLASK APPLICATION
echo ============================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ and add it to your PATH
    pause
    exit /b 1
)

REM Install dependencies
echo Installing dependencies...
python -m pip install -r requirements.txt --quiet

if %errorlevel% neq 0 (
    echo ERROR: Failed to install dependencies
    echo Please run manually: python -m pip install -r requirements.txt
    pause
    exit /b 1
)

echo ✓ Dependencies installed successfully

REM Verify setup
echo.
echo Running verification checks...
python verify_setup.py

if %errorlevel% neq 0 (
    echo ERROR: Verification failed
    pause
    exit /b 1
)

REM Start Flask app
echo.
echo ============================================================
echo  STARTING FLASK APPLICATION - Restructured Version
echo ============================================================
echo.
echo 🏥 HOSPITAL APPOINTMENT SYSTEM
echo.
echo Patient Portal: http://127.0.0.1:5000/patient
echo Staff Login:    http://127.0.0.1:5000/auth/login
echo.
echo Default Admin Credentials:
echo   Email: admin@hospital.com
echo   Password: admin123
echo.
echo Press Ctrl+C to stop the server
echo.

python app.py

pause
