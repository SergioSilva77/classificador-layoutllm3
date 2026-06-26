@echo off
chcp 65001 >nul
setlocal

set MODEL=models
set INPUT=%~1

if "%INPUT%"=="" (
    echo.
    echo Uso: classificar_imagem.bat "caminho\da\imagem.png"
    echo.
    echo Aceita: .png .jpg .jpeg .pdf
    echo.
    pause
    exit /b 1
)

python scripts/infer.py --model %MODEL% --image "%INPUT%"
pause
