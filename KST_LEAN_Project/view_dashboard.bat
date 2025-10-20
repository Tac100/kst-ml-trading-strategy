@echo off
REM ============================================================================
REM VIEW OPTUNA DASHBOARD - Real-time optimization visualization
REM ============================================================================

echo.
echo ================================================================================
echo          OPTUNA DASHBOARD - Real-time Optimization Viewer
echo ================================================================================
echo.

REM Find Python executable
set PYTHON_PATH=
if exist "..\..\..\.venv\Scripts\python.exe" (
    set PYTHON_PATH=..\..\..\.venv\Scripts\python.exe
    echo [+] Found Python in venv
) else (
    where python >nul 2>&1
    if %errorlevel% equ 0 (
        set PYTHON_PATH=python
        echo [+] Using system Python
    ) else (
        echo [ERROR] Python not found! Please install Python.
        pause
        exit /b 1
    )
)

REM Check if database exists
if not exist "optuna_study.db" (
    echo.
    echo [WARNING] No optimization database found!
    echo.
    echo The file 'optuna_study.db' does not exist yet.
    echo You need to run RUN.bat and start an optimization first.
    echo.
    pause
    exit /b 1
)

echo.
echo [+] Starting Optuna Dashboard...
echo.
echo ================================================================================
echo DASHBOARD INFORMATION:
echo ================================================================================
echo.
echo URL:        http://localhost:8080
echo Database:   optuna_study.db
echo.
echo The dashboard will open in your browser automatically.
echo You can view optimization progress in real-time!
echo.
echo Press Ctrl+C to stop the dashboard server.
echo.
echo ================================================================================
echo.

REM Start dashboard (opens browser automatically)
optuna-dashboard sqlite:///optuna_study.db

pause
