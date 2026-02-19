@echo off
title Startup Intel OS
color 0A
echo.
echo  ============================================
echo    Startup Intel OS — Starting...
echo  ============================================
echo.

:: Move to the folder where this file lives
cd /d "%~dp0"

:: Try venv first
if exist "venv\Scripts\activate.bat" (
    echo  Activating venv...
    call venv\Scripts\activate.bat
    goto run
)
if exist ".venv\Scripts\activate.bat" (
    echo  Activating .venv...
    call .venv\Scripts\activate.bat
    goto run
)

:: No venv — use system Python
echo  No venv found. Using system Python...

:run
echo  Checking packages...
pip install streamlit groq pandas --quiet

echo.
echo  ============================================
echo    App running at: http://localhost:8501
echo    Keep this window open!
echo    Press Ctrl+C to stop.
echo  ============================================
echo.

streamlit run app.py --server.port 8501

pause
