@echo off
echo ========================================
echo Community Issue Reporter - Startup
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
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

echo [1/4] Starting Backend Server...
echo.
cd backend
start cmd /k "python -m uvicorn main-minimal:app --host 0.0.0.0 --port 8001 --reload"
cd ..

echo Waiting for backend to start...
timeout /t 5 /nobreak >nul

echo.
echo [2/4] Starting Frontend Development Server...
echo.
cd frontend
start cmd /k "npm run dev"
cd ..

echo.
echo [3/4] Servers Starting...
echo.
echo ========================================
echo SERVERS RUNNING:
echo ========================================
echo Backend:  http://localhost:8001
echo Frontend: http://localhost:5173
echo ========================================
echo.
echo [4/4] Opening browser...
timeout /t 3 /nobreak >nul
start http://localhost:5173

echo.
echo ========================================
echo READY! Your application is running.
echo ========================================
echo.
echo Press any key to stop all servers...
pause >nul

echo.
echo Stopping servers...
taskkill /FI "WINDOWTITLE eq *uvicorn*" /F >nul 2>&1
taskkill /FI "WINDOWTITLE eq *npm*" /F >nul 2>&1
echo Servers stopped.
