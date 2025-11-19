@echo off
echo ========================================
echo Academic Paper Classification System
echo AUTOMATIC SETUP FOR NEW SYSTEMS
echo ========================================

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://python.org/
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)

REM Check if Node.js is installed
node --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Node.js is not installed or not in PATH
    echo Please install Node.js from https://nodejs.org/
    pause
    exit /b 1
)

echo Prerequisites check passed!
echo.

echo Setting up backend dependencies...
cd backend

REM Install Python dependencies
echo Installing Python packages...
pip install flask flask-cors PyPDF2 requests numpy scikit-learn pandas
if errorlevel 1 (
    echo ERROR: Failed to install Python dependencies
    echo Trying with --user flag...
    pip install --user flask flask-cors PyPDF2 requests numpy scikit-learn pandas
    if errorlevel 1 (
        echo ERROR: Still failed. Please run as administrator or check your Python installation
        pause
        exit /b 1
    )
)

echo Python dependencies installed successfully!
cd ..

echo.
echo Setting up frontend dependencies...
cd frontend

REM Install Node.js dependencies
echo Installing Node.js packages...
npm install
if errorlevel 1 (
    echo ERROR: Failed to install Node.js dependencies
    echo Please check your Node.js installation
    pause
    exit /b 1
)

echo Frontend dependencies installed successfully!
cd ..

echo.
echo ========================================
echo SETUP COMPLETE!
echo ========================================
echo.
echo Your system is now ready to run!
echo.
echo To start the application:
echo 1. Double-click START.bat
echo 2. Or run: python START.py
echo.
echo The application will open at: http://localhost:5173
echo.
pause
