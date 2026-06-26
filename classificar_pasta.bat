@echo off
chcp 65001 >nul
setlocal

set MODEL=models
set INPUT=%~1

if "%INPUT%"=="" (
    echo.
    echo Uso: classificar_pasta.bat "caminho\da\pasta"
    echo.
    echo Classifica todas as imagens e PDFs da pasta.
    echo.
    pause
    exit /b 1
)

python scripts/infer.py --model %MODEL% --folder "%INPUT%"
pause
