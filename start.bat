@echo off
echo Installing YouTube Downloader...
echo.

REM Check if pip is installed
python -m pip --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/
    pause
    exit /b 1
)

REM Install dependencies
echo [1/3] Installing Python packages...
pip install -r requirements.txt

REM Check if installation was successful
if errorlevel 1 (
    echo Error: Failed to install packages
    pause
    exit /b 1
)

echo [2/3] Checking FFmpeg...
ffmpeg -version >nul 2>&1
if errorlevel 1 (
    echo.
    echo Warning: FFmpeg is not installed
    echo For MP3 support, install FFmpeg from: https://ffmpeg.org/download.html
    echo You can still download videos without FFmpeg
    echo.
)

REM Start the app
echo [3/3] Starting YouTube Downloader...
echo.
echo Opening in your browser...
timeout /t 2 >nul
streamlit run app.py

pause
