@echo off
echo ================================================
echo   Hacking AI Assistant - Setup
echo ================================================
echo.

:: Check Python installation
echo [1/5] Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH!
    echo Please install Python from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation.
    pause
    exit /b 1
)
python --version
echo.

:: Check Ollama installation
echo [2/5] Checking Ollama installation...
ollama --version >nul 2>&1
if errorlevel 1 (
    echo WARNING: Ollama not found!
    echo Please install Ollama from https://ollama.ai
    echo Then run: ollama pull llama3
    echo.
    pause
) else (
    ollama --version
)
echo.

:: Create virtual environment
echo [3/5] Creating virtual environment...
if exist "venv" (
    echo Virtual environment already exists. Skipping...
) else (
    python -m venv venv
    echo Virtual environment created.
)
echo.

:: Activate virtual environment and install dependencies
echo [4/5] Installing dependencies...
call venv\Scripts\activate.bat
pip install --upgrade pip
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies!
    pause
    exit /b 1
)
echo.

:: Setup configuration
echo [5/5] Setting up configuration...
if exist "config\config.yaml" (
    echo Configuration already exists. Skipping...
) else (
    copy config\config.yaml.example config\config.yaml
    echo.
    echo Configuration file created: config\config.yaml
    echo IMPORTANT: Edit this file and add your Discord bot token!
    echo.
)
echo.

echo ================================================
echo   Setup Complete!
echo ================================================
echo.
echo Next steps:
echo 1. Edit config\config.yaml and add your Discord bot token
echo 2. Ensure Ollama is running: ollama serve
echo 3. Run the bot: python run_discord_bot.py
echo    OR run the web interface: python run_web_interface.py
echo.
echo You can also use the convenience scripts:
echo - start_discord_bot.bat
echo - start_web_interface.bat
echo.
pause
