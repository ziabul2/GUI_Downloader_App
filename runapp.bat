@echo off
cd /d "%~dp0"

if not exist ".venv" (
    echo Virtual environment not found. Please run 'setup_files.bat' first.
    pause
    exit /b
)

call .venv\Scripts\activate
echo Starting ZIM Downloader...
start "ZIM Downloader" pythonw pyApp\gui_downloader.py
exit
