@echo off
echo ============================================================
echo BizForge - Automatic Setup and Run
echo ============================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH!
    echo.
    echo Please install Python from:
    echo 1. Microsoft Store - Search "Python 3.12"
    echo 2. OR https://www.python.org/downloads/
    echo.
    echo Make sure to check "Add Python to PATH" during installation!
    echo.
    pause
    exit /b 1
)

echo [1/4] Python found! Version:
python --version
echo.

echo [2/4] Installing dependencies...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo.
    echo ERROR: Failed to install dependencies!
    pause
    exit /b 1
)
echo.

echo [3/4] Checking for .env file...
if not exist .env (
    echo .env file not found! Creating from .env.example...
    copy .env.example .env
    echo.
    echo ============================================================
    echo IMPORTANT: You need to add your API keys to .env file!
    echo ============================================================
    echo.
    echo 1. Get Groq API key from: https://console.groq.com
    echo 2. Get Hugging Face token from: https://huggingface.co/settings/tokens
    echo 3. Edit .env file and add your keys
    echo.
    echo Press any key to open .env file in Notepad...
    pause >nul
    notepad .env
    echo.
    echo After adding your API keys, press any key to continue...
    pause >nul
)
echo.

echo [4/4] Starting BizForge server...
echo.
echo ============================================================
echo Server will start at: http://localhost:8000
echo API Documentation: http://localhost:8000/docs
echo.
echo Press Ctrl+C to stop the server
echo ============================================================
echo.

python start.py
