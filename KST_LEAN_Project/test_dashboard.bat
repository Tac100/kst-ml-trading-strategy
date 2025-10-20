@echo off
REM Quick test script for dashboard

echo.
echo ================================================================
echo   TESTING OPTUNA DASHBOARD
echo ================================================================
echo.

if not exist "optuna_study.db" (
    echo Creating test database...
    python -c "import optuna; optuna.create_study(study_name='test', storage='sqlite:///optuna_study.db', direction='maximize')"
    echo Test database created!
    echo.
)

echo Starting dashboard server...
echo.
echo Dashboard URL: http://localhost:8080
echo.
echo Press Ctrl+C to stop the server
echo.
echo ================================================================
echo.

optuna-dashboard sqlite:///optuna_study.db

pause
