@echo off
chcp 65001 >nul
setlocal

set MODEL=models
set INPUT=%~1

if "%INPUT%"=="" (
    echo.
    echo Uso: classificar.bat "caminho\do\arquivo.ou.pasta"
    echo.
    echo Exemplos:
    echo   classificar.bat "documento.png"
    echo   classificar.bat "documento.pdf"
    echo   classificar.bat "pasta\com\documentos"
    echo.
    pause
    exit /b 1
)

python scripts/infer.py --model %MODEL% --image "%INPUT%"
if errorlevel 1 (
    python scripts/infer.py --model %MODEL% --folder "%INPUT%"
)

pause
