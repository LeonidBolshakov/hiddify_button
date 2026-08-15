@echo off
chcp 65001 > nul

cd /d "%~dp0"

echo —ÓÁ‰‡ÌËÂ hiddify_press_button.exe...
echo.

".venv\Scripts\python.exe" -m PyInstaller ^
    --noconfirm ^
    --clean ^
    --onefile ^
    --noconsole ^
    --uac-admin ^
    --name hiddify_press_button ^
    hiddify_press_button.py

if errorlevel 1 (
    echo.
    echo –û–®–ò–ë–ö–ò –°–ë–û–†–ö–òŒÿ»¡ ¿ —¡Œ– »
    pause
    exit /b 1
)

echo.
echo –ì–æ—Ç–æ–≤–æ:
echo %~dp0dist\hiddify_press_button.exe
echo.
pause