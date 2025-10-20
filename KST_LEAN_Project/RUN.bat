@echo off
cd /d "%~dp0"

echo.
echo ================================================================
echo   CHECKING SETUP...
echo ================================================================
echo.

docker ps >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Docker is not running!
    echo Please start Docker Desktop.
    pause
    exit /b 1
)
echo [OK] Docker is running
echo.

set PYTHON_PATH=..\..\.venv\Scripts\python.exe
if exist "%PYTHON_PATH%" (
    set PYTHON_EXE=%PYTHON_PATH%
) else (
    set PYTHON_EXE=python
)

echo ================================================================
echo   OPTIMIZATION MENU
echo ================================================================
echo.
echo   1 - Quick Test (run unit tests)
echo   2 - Smart Optimization (50 trials, pauseable)
echo   3 - Resume Optimization
echo   4 - View Dashboard
echo   5 - Exhaustive Search
echo   0 - Exit
echo.
set /p choice="Choose (0-5): "

if "%choice%"=="1" "%PYTHON_EXE%" test_kst.py & pause & exit /b 0
if "%choice%"=="2" goto smart
if "%choice%"=="3" goto resume
if "%choice%"=="4" goto dash
if "%choice%"=="5" "%PYTHON_EXE%" grid_search.py & pause & exit /b 0
if "%choice%"=="0" exit /b 0
echo Invalid choice & pause & exit /b 1

:smart
echo Starting optimization...
pause
"%PYTHON_EXE%" optimize.py --trials 50
pause
exit /b 0

:resume
if not exist "optuna_study.db" (
    echo No database found! Run option 2 first.
    pause
    exit /b 1
)
set /p trials="Enter total trials (e.g., 100): "
if "%trials%"=="" set trials=100
"%PYTHON_EXE%" optimize.py --trials %trials%
pause
exit /b 0

:dash
if not exist "optuna_study.db" (
    echo No database found! Run option 2 first.
    pause
    exit /b 1
)
echo Opening dashboard at http://localhost:8080
echo Press Ctrl+C to stop the server
echo.
optuna-dashboard sqlite:///optuna_study.db
pause
exit /b 0
