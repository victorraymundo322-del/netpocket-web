# ⚡ INSTALACIÓN Y EJECUCIÓN RÁPIDA

## 🎯 INSTALACIÓN EN 3 PASOS

### PASO 1️⃣: Descargar e Instalar Python
1. Visita: https://www.python.org/downloads/
2. Descarga la versión más reciente (3.10+)
3. **IMPORTANTE**: Marca la opción **"Add Python to PATH"**
4. Haz clic en "Install Now"

### PASO 2️⃣: Abrir Terminal en la Carpeta del Proyecto
1. En Windows: 
   - Abre PowerShell o CMD
   - Escribe: `cd c:\Users\1234\Desktop\netpocket_web`

### PASO 3️⃣: Instalar Dependencias
Copia y pega este comando en el terminal:
```bash
python -m venv venv && (venv\Scripts\activate && pip install -r requirements.txt) || (source venv/bin/activate && pip install -r requirements.txt)
```

**O si el anterior no funciona:**
```bash
python -m venv venv
```

Luego:
- **Windows**: `venv\Scripts\activate`
- **macOS/Linux**: `source venv/bin/activate`

Finalmente:
```bash
pip install -r requirements.txt
```

### PASO 4️⃣: Ejecutar la Aplicación
```bash
python main.py
```

¡Abre el navegador en: **http://localhost:5000** 🎉

---

## 🪟 EJECUTAR CON SCRIPT (WINDOWS)

Simplemente **haz doble-clic en `run.bat`** y listo.

---

## ❌ SI ALGO FALLA

### Error: "Python no se encuentra"
- Verifica que Python está en PATH
- Reinicia PowerShell/CMD
- Si todo falla, reinstala Python marcando "Add to PATH"

### Error: "pip: No such file or directory"
- Windows: Usa `py` en lugar de `python`
- O instala pip manualmente

### Error: "ModuleNotFoundError: No module named 'flask'"
- Verifica que el entorno virtual está activado
- Vuelve a ejecutar: `pip install -r requirements.txt`

### Error: "Port 5000 already in use"
- Edita `main.py` línea 56, cambia puerto 5000 a 8000
- O cierra otras aplicaciones usando ese puerto

---

## ✅ VERIFICACIÓN

Si ves esto en el terminal, ¡está funcionando!

```
WARNING in app.run()
Running on http://127.0.0.1:5000
```

---

## 📊 CONTENIDO DE `requirements.txt`

```
Flask==2.3.2
Werkzeug==2.3.6
```

Estas son las únicas dependencias necesarias. 🚀

---

## 🌐 ACCESO DESDE OTROS DISPOSITIVOS

Para acceder desde tu móvil o computadora en la red:

1. Encuentra tu IP local en Windows:
   ```bash
   ipconfig
   ```
   Busca algo como: `192.168.x.x`

2. En otro dispositivo, accede a:
   ```
   http://192.168.x.x:5000
   ```

---

## 🎨 PERSONALIZACIONES RÁPIDAS

### Cambiar el título
- Edita `templates/base.html`
- Busca: `<title>`
- Cambia: `NetPocket | Be Free`

### Cambiar el puerto
- Edita `main.py` línea final
- Busca: `port=5000`
- Cambia a: `port=8000` (o el que quieras)

### Cambiar colores
- Edita `static/styles.css`
- Busca: `:root {`
- Modifica los valores hex

---

## 🚀 SIGUIENTE PASO

Una vez funcionando, puedes:
1. Agregar más productos editando `main.py`
2. Cambiar estilos en `static/styles.css`
3. Modificar contenido en las plantillas HTML
4. Implementar carrito de compras
5. Conectar con base de datos
6. Desplegar en Internet

---

**¿Necesitas ayuda?** Lee `README.md` o `QUICK_START.md`

**NetPocket - Be Free** ✨
