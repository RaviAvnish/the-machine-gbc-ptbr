@echo off
chcp 65001 >nul
cd /d "%~dp0"
python "%~dp0aplicar_traducao.py" "%~1"
echo.
pause
