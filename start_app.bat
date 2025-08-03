@echo off
REM PlayWise Streamlit Application Launcher (Windows Batch)
REM ====================================================
REM
REM This script automatically sets up the environment and launches
REM the PlayWise Streamlit web application on Windows.
REM
REM Usage: Double-click this file or run from command prompt

echo.
echo ==========================================
echo  PlayWise Music Engine - Streamlit App
echo ==========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %ERRORLEVEL% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from https://python.org
    pause
    exit /b 1
)

echo [1/4] Python version check...
python --version

echo.
echo [2/4] Installing required packages...
pip install -r requirements.txt

if %ERRORLEVEL% neq 0 (
    echo.
    echo ERROR: Failed to install dependencies
    echo Please check your internet connection and try again
    pause
    exit /b 1
)

echo.
echo [3/4] Checking PlayWise engine modules...
if not exist "playwise_engine.py" (
    echo ERROR: PlayWise engine modules not found
    echo Make sure all .py files are in the same directory
    pause
    exit /b 1
)

echo All modules found!

echo.
echo [4/4] Starting PlayWise Streamlit application...
echo.
echo The application will open in your default web browser
echo URL: http://localhost:8501
echo.
echo Press Ctrl+C to stop the application
echo ==========================================

REM Launch Streamlit
streamlit run app.py

echo.
echo Application stopped.
pause
