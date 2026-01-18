@echo off
setlocal
cd /d "%~dp0"

echo ==========================================
echo      ZIM Downloader Setup Script
echo ==========================================

:: Check if Python is installed
python --version >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo Error: Python is not installed or not in your PATH.
    echo Please install Python 3.10+ and try again.
    pause
    exit /b 1
)

echo [1/4] Creating Virtual Environment (.venv)...
if not exist ".venv" (
    python -m venv .venv
) else (
    echo Virtual environment already exists.
)

echo [2/4] Activating Virtual Environment...
call .venv\Scripts\activate
if %ERRORLEVEL% NEQ 0 (
    echo Error: Failed to activate virtual environment.
    pause
    exit /b 1
)

echo [3/4] Installing Requirements from requirements.txt...
python -m pip install --upgrade pip
pip install -r requirements.txt
if %ERRORLEVEL% NEQ 0 (
    echo Error: Failed to install requirements.
    pause
    exit /b 1
)

echo [4/4] Checking and Downloading FFmpeg...
cd pyApp
if exist "ffmpeg.exe" (
    echo FFmpeg found.
) else (
    echo FFmpeg not found. Launching downloader...
    python download_ffmpeg.py
)
if exist "ffprobe.exe" (
    echo FFprobe found.
)
cd ..

echo.
echo ==========================================
echo      Setup Completed Successfully!
echo ==========================================
echo.
echo You can now run the application using 'runapp.bat'
echo.
pause
