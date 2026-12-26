@echo off
chcp 65001 >nul
title Gemini Neko Cursors - 恢复默认指针
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0Restore_Default_Cursors.ps1"
echo.
pause
