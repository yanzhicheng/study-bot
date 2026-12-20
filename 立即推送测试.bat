@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo ============================================
echo   立即推送今日任务（测试用）
echo ============================================
echo.
python push.py
echo.
pause
