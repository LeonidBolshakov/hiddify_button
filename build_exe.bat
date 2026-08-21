@echo off
cd /d "%~dp0"

echo Building hiddify_press_button.exe...
echo.

".venv\Scripts\python.exe" -m PyInstaller --noconfirm --clean --onefile --noconsole --uac-admin --name hiddify_press_button --paths "src" "src\hiddify\hiddify_press_button.py"

if errorlevel 1 (
    echo.
    echo BUILD FAILED
    pause
    exit /b 1
)

echo.
echo Build completed:
echo %~dp0dist\hiddify_press_button.exe
echo.
pause
