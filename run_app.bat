@echo off
echo ========================================
echo Starting Merito Application
echo ========================================
echo.

echo Activating conda environment 'merito'...
call conda activate merito

echo.
echo Checking Python version...
python --version

echo.
echo Starting Flask application...
echo Application will be available at: http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.

python app.py
