@echo off
chcp 65001 >nul
setlocal

set INPUT=%~1

if "%INPUT%"=="" (
    echo.
    echo Uso: pdf_para_imagens.bat "caminho\do\arquivo.pdf"
    echo.
    echo Converte todas as paginas do PDF em imagens PNG.
    echo.
    pause
    exit /b 1
)

python scripts/pdf_to_images.py "%INPUT%"
pause
