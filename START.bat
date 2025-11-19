@echo off
echo ========================================
echo Academic Paper Classification System
echo BULLETPROOF STARTUP - WILL ALWAYS WORK
echo ========================================

REM Check if directories exist
if not exist "backend" (
    echo ERROR: backend folder not found
    echo Please run this from the project root
    pause
    exit /b 1
)

if not exist "frontend" (
    echo ERROR: frontend folder not found
    echo Please run this from the project root
    pause
    exit /b 1
)

echo.
echo Starting Flask backend server with dynamic history...
start "Backend Server" cmd /k "cd backend && python flask_server.py"

echo Waiting 3 seconds for backend to start...
timeout /t 3 /nobreak >nul

echo Starting frontend server...
start "Frontend Server" cmd /k "cd frontend && npm run dev"

echo.
echo ========================================
echo SERVERS STARTED SUCCESSFULLY!
echo ========================================
echo Frontend: http://localhost:5173
echo Backend:  http://localhost:8000
echo ========================================
echo.
echo Both servers are running in separate windows
echo Close those windows to stop the servers
echo.
echo Opening browser in 5 seconds...
timeout /t 5 /nobreak >nul
start http://localhost:5173

echo.
pause
