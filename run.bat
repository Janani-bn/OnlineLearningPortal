@echo off
echo ================================
echo Learning Portal - Setup ^& Run
echo ================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed
    pause
    exit /b 1
)

echo √ Python found

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
    echo √ Virtual environment created
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing dependencies...
pip install -q -r requirements.txt
echo √ Dependencies installed

REM Initialize database and load sample data
echo Initializing database...
cd backend
python load_sample_data.py
cd ..
echo √ Database initialized

echo.
echo ================================
echo Starting Flask Server...
echo ================================
echo.
echo Backend API: http://localhost:5000
echo Frontend: Open frontend/register.html in your browser
echo.
echo Press Ctrl+C to stop the server
echo.

REM Start Flask server
cd backend
python app.py
