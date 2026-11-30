@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo ============================================
echo   贪吃蛇 Snake - 正在启动...
echo ============================================
echo.
echo   操作：方向键 或 W/A/S/D 控制方向
echo   重要：请先切换到【英文输入法】再按键！
echo         （中文输入法会拦截方向键，导致按键没反应）
echo   R 键重新开始，关闭窗口退出游戏
echo.
echo ============================================
echo.
"C:\Users\21259\.workbuddy\binaries\python\versions\3.13.12\python.exe" snake_game.py
if errorlevel 1 (
  echo.
  echo [错误] 游戏启动失败，请把上面的错误信息截图发给助手。
  pause
)
