@echo off
chcp 65001 >nul
title Gemini Neko Cursors - 一键安装
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0Install_Gemini_Cursors.ps1"
echo.
pause
