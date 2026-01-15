# 🚀 GUÍA RÁPIDA DE INICIO - NetPocket Web

## Opción 1: Ejecución Rápida (Recomendado)

### En Windows:
1. **Doble-clic en `run.bat`**
   - Se abrirá automáticamente en http://localhost:5000

### En macOS/Linux:
1. Abre Terminal en esta carpeta
2. Ejecuta: `bash run.sh`
3. Abre http://localhost:5000 en tu navegador

---

## Opción 2: Ejecución Manual

### Paso 1: Instalar Python (si no lo tienes)
- Descarga desde: https://www.python.org/downloads
- Selecciona "Add Python to PATH" durante la instalación

### Paso 2: Abrir Terminal/PowerShell
- **Windows**: Presiona `Win + R`, escribe `cmd` o `powershell`
- **macOS**: `Cmd + Space`, escribe `terminal`
- **Linux**: `Ctrl + Alt + T`

### Paso 3: Navegar a la carpeta del proyecto
```bash
cd c:\Users\1234\Desktop\netpocket_web
```

### Paso 4: Crear entorno virtual
```bash
python -m venv venv
```

### Paso 5: Activar entorno virtual

**Windows (PowerShell):**
```bash
.\venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

### Paso 6: Instalar dependencias
```bash
pip install -r requirements.txt
```

### Paso 7: Ejecutar la aplicación
```bash
python main.py
```

### Paso 8: Abrir en navegador
```
http://localhost:5000
```

---

## 🎯 URLs de la Aplicación

| URL | Descripción |
|-----|------------|
| http://localhost:5000 | Página principal con catálogo |
| http://localhost:5000/product/netpocket-5g | Página de detalles del producto |

---

## ❌ Solución de Problemas

### "Python no se encuentra"
- Verifica que Python está instalado: `python --version`
- Si no aparece, reinstala Python y selecciona "Add Python to PATH"

### "ModuleNotFoundError: No module named 'flask'"
- Asegúrate de haber ejecutado: `pip install -r requirements.txt`
- Verifica que el entorno virtual está activado

### "Port 5000 is already in use"
- La aplicación ya está ejecutándose en otro terminal
- Cierra el otro terminal o cambia el puerto en `main.py`

### "Las imágenes no se ven"
- Verifica que `NetPocket5g.jpeg` y `NetPocketLogo.jpeg` están en `static/`
- Recarga la página (F5 o Ctrl+R)

---

## 📝 Personalización

### Cambiar el puerto (si el 5000 está ocupado)
Edita `main.py`, línea final:
```python
app.run(debug=True, host='0.0.0.0', port=8000)  # Cambia 5000 por otro número
```

### Acceder desde otros dispositivos
- Encontrar tu IP local: En Windows `ipconfig`, en macOS/Linux `ifconfig`
- Acceder desde otro dispositivo: `http://TU_IP_LOCAL:5000`

---

## 🛑 Detener la Aplicación
- Presiona `CTRL + C` en el terminal

---

## 📞 Estructura Final del Proyecto

```
netpocket_web/
├── main.py ......................... Servidor Flask
├── requirements.txt ................. Dependencias
├── run.bat .......................... Script Windows
├── run.sh ........................... Script Unix
├── README.md ........................ Documentación completa
├── QUICK_START.md ................... Este archivo
├── templates/ ....................... Plantillas HTML
│   ├── base.html
│   ├── index.html
│   ├── product.html
│   └── 404.html
└── static/ .......................... Archivos estáticos
    ├── styles.css
    ├── NetPocketLogo.jpeg
    └── NetPocket5g.jpeg
```

---

¡Listo! Tu página web de NetPocket está completamente operativa. 🎉

**NetPocket - Be Free** ✨
