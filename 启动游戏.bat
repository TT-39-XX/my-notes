@echo off
cd /d "%~dp0"
echo ============================================
echo   Snake Game - Starting...
echo ============================================
echo.
echo   Controls: Arrow keys or W/A/S/D
echo   IMPORTANT: Switch to ENGLISH input method first!
echo   (Chinese IME will block arrow keys)
echo   R = restart, close window = quit
echo.
echo ============================================
echo.
"C:\Users\21259\.workbuddy\binaries\python\versions\3.13.12\python.exe" snake_game.py
echo.
echo [Game closed] Press any key to exit this window...
pause >nul
