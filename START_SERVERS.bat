@echo off
echo ========================================
echo   Starting Community Issue Reporter
echo ========================================
echo.

echo [1/2] Starting Backend Server...
start "Backend Server" cmd /k "cd backend && python -m uvicorn main-minimal:app --host 0.0.0.0 --port 8001 --reload"
timeout /t 3 /nobreak >nul

echo [2/2] Starting Frontend Server...
start "Frontend Server" cmd /k "cd frontend && npm run dev"
timeout /t 3 /nobreak >nul

echo.
echo ========================================
echo   SERVERS STARTED!
echo ========================================
echo.
echo Backend:  http://localhost:8001
echo Frontend: http://localhost:3000
echo.
echo Open your browser and go to:
echo http://localhost:3000
echo.
echo Admin Login:
echo   Email: admin@example.com
echo   Password: 123456
echo.
echo Press any key to open the website...
pause >nul
start http://localhost:3000
