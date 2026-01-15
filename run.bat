@echo off
echo ============================================
echo NetPocket Web Application - Startup Script
echo ============================================
echo.

REM Verificar si Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python no está instalado o no está en el PATH
    echo Por favor, instala Python desde https://www.python.org
    pause
    exit /b 1
)

REM Crear entorno virtual si no existe
if not exist "venv" (
    echo Creando entorno virtual...
    python -m venv venv
    echo Entorno virtual creado.
)

REM Activar entorno virtual
echo Activando entorno virtual...
call venv\Scripts\activate.bat

REM Instalar dependencias
echo Instalando dependencias...
pip install -r requirements.txt

REM Ejecutar la aplicación
echo.
echo ============================================
echo Iniciando NetPocket Web Application
echo ============================================
echo.
echo Abre tu navegador en: http://localhost:5000
echo Presiona CTRL+C para detener el servidor
echo.

python main.py
pause
