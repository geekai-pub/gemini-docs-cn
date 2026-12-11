@echo off
rem Windows 计划任务入口：同步上游文档并追加日志
cd /d "%~dp0.."
if not exist upstream mkdir upstream
python scripts\sync_upstream.py >> upstream\sync.log 2>&1
exit /b %errorlevel%
