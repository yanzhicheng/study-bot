@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo ============================================
echo   注册 Windows 定时任务（每天 7:30 推送）
echo ============================================
echo.
echo 这会创建一个每天 7:30 自动执行 push.py 的任务
echo 需要当前用户已登录（或设置无论是否登录都运行）
echo.
pause

set TASK_NAME=DailyStudyPush
set PYTHON_EXE=%~dp0..\.venv\Scripts\python.exe
if not exist "%PYTHON_EXE%" set PYTHON_EXE=python

schtasks /Create /TN "%TASK_NAME%" /TR "\"%PYTHON_EXE%\" \"%~dp0push.py\"" /SC DAILY /ST 07:30 /F

if %errorlevel%==0 (
  echo.
  echo [成功] 定时任务已注册！每天 7:30 自动推送
  echo.
  echo 常用命令：
  echo   查看任务:  schtasks /Query /TN "%TASK_NAME%"
  echo   立即测试:  schtasks /Run /TN "%TASK_NAME%"
  echo   删除任务:  schtasks /Delete /TN "%TASK_NAME%" /F
) else (
  echo [失败] 注册失败，请右键本文件"以管理员身份运行"
)
echo.
pause
