@echo off
echo ================================================
echo   Hacking AI Assistant - Discord Bot
echo ================================================
echo.

:: Check if virtual environment exists
if exist "venv\Scripts\activate.bat" (
    echo Activating virtual environment...
    call venv\Scripts\activate.bat
) else (
    echo Virtual environment not found. Running without venv.
)

:: Check if Ollama is running
echo Checking Ollama connection...
curl -s http://localhost:11434/api/tags >nul 2>&1
if errorlevel 1 (
    echo.
    echo WARNING: Cannot connect to Ollama!
    echo Please ensure Ollama is running: ollama serve
    echo.
    pause
)

:: Run the bot
echo.
echo Starting Discord bot...
echo.
python run_discord_bot.py

if errorlevel 1 (
    echo.
    echo ERROR: Failed to start bot!
    echo.
    pause
)
