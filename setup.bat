@echo off
REM GeeksforGeeks Campus Club Portal - Setup Script for Windows

echo.
echo ====================================================
echo  GFG Campus Club Portal - Setup
echo ====================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org
    pause
    exit /b 1
)

echo [1/5] Python found. Creating virtual environment...
python -m venv venv
if errorlevel 1 (
    echo ERROR: Failed to create virtual environment
    pause
    exit /b 1
)

echo [2/5] Activating virtual environment...
call venv\Scripts\activate.bat

echo [3/5] Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

echo [4/5] Setup complete!
echo.
echo ====================================================
echo  NEXT STEPS:
echo ====================================================
echo.
echo 1. Create MySQL database:
echo    mysql -u root -p
echo    CREATE DATABASE gfg_portal;
echo.
echo 2. Update database credentials in config.py or create .env file
echo.
echo 3. Run the application:
echo    python app.py
echo.
echo 4. Open browser and go to: http://localhost:5000
echo.
echo ====================================================
echo.

pause
