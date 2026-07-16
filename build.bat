@echo off
chcp 65001 >nul
title Today CLI Builder

echo === Today CLI Build Script ===
echo.

python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Python not found. Please install Python 3.8+.
    pause
    exit /b 1
)

python build.py
if %errorlevel% neq 0 (
    echo.
    echo Build failed.
    pause
    exit /b 1
)

echo.
echo Exe: build\Today.exe
echo.
pause
