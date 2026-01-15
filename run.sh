#!/bin/bash
echo "============================================"
echo "NetPocket Web Application - Startup Script"
echo "============================================"
echo ""

# Verificar si Python está instalado
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 no está instalado"
    exit 1
fi

# Crear entorno virtual si no existe
if [ ! -d "venv" ]; then
    echo "Creando entorno virtual..."
    python3 -m venv venv
    echo "Entorno virtual creado."
fi

# Activar entorno virtual
echo "Activando entorno virtual..."
source venv/bin/activate

# Instalar dependencias
echo "Instalando dependencias..."
pip install -r requirements.txt

# Ejecutar la aplicación
echo ""
echo "============================================"
echo "Iniciando NetPocket Web Application"
echo "============================================"
echo ""
echo "Abre tu navegador en: http://localhost:5000"
echo "Presiona CTRL+C para detener el servidor"
echo ""

python main.py
