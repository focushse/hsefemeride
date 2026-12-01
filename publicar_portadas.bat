@echo off
chcp 65001 >nul
setlocal
cd /d "C:\D DCT\programas\hsefemeride"

echo ========================================================================
echo   ARCHIVO HSE - PUBLICADOR RAPIDO DE PORTADAS EN GITHUB PAGES
echo ========================================================================
echo.

echo [1/4] Buscando cambios en assets\efemerides\ ...
git add assets/efemerides/

git diff --cached --quiet
if %errorlevel% equ 0 (
    echo.
    echo No se detectaron portadas nuevas ni modificadas para subir.
    echo (Recuerda guardar la imagen con el mismo nombre, ej. portada.png o portada.jpeg)
    echo.
    pause
    exit /b 0
)

echo.
echo Archivos detectados para publicar:
git diff --cached --name-status
echo.

for /f "tokens=1-3 delims=/ " %%a in ("%date%") do set FECHA=%%a-%%b-%%c
for /f "tokens=1-2 delims=:." %%a in ("%time%") do set HORA=%%a:%%b
set HORA=%HORA: =0%

echo [2/4] Creando commit...
git commit -m "assets: actualizar portadas (%FECHA% %HORA%)"
if %errorlevel% neq 0 (
    echo.
    echo [ERROR] No se pudo crear el commit. Revisa el mensaje de arriba.
    pause
    exit /b 1
)

echo.
echo [3/4] Subiendo a GitHub (origin main)...
git push origin main
if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Fallo el push a GitHub. Verifica tu conexion a internet.
    pause
    exit /b 1
)

echo.
echo [4/4] LISTO! Portadas publicadas en GitHub.
echo Espera 1 a 2 minutos a que GitHub Pages actualice y recarga con Ctrl + F5.
echo ========================================================================
echo.
pause
