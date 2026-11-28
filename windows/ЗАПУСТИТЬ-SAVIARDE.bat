@echo off
chcp 65001 >nul
rem Запуск SAVIARDE: склейка образа, установка VirtualBox на этот диск, создание и запуск виртуального компьютера
net session >nul 2>&1
if %errorlevel% neq 0 (
  powershell -NoProfile -Command "Start-Process -FilePath '%~f0' -Verb RunAs"
  exit /b
)
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0start-saviarde.ps1"
pause
