# 🚀 Guía de Despliegue en Render - NetPocket Web

## Paso 1: Preparar tu Repositorio Git

1. **Abre Git Bash o PowerShell en la carpeta del proyecto:**
```bash
cd c:\Users\1234\Desktop\netpocket_web
```

2. **Inicializa un repositorio Git:**
```bash
git init
git add .
git commit -m "NetPocket Web - Initial commit"
```

3. **Crear un repositorio en GitHub:**
   - Ve a: https://github.com/new
   - Crea un repositorio llamado: `netpocket-web`
   - Sigue las instrucciones para conectar tu repositorio local

```bash
git branch -M main
git remote add origin https://github.com/TU_USUARIO/netpocket-web.git
git push -u origin main
```

---

## Paso 2: Desplegar en Render

1. **Ve a Render:**
   - Abre: https://render.com
   - Haz clic en "Sign Up" (Registrarse)
   - Usa tu cuenta de GitHub para registrarte

2. **Crear un nuevo Web Service:**
   - En el Dashboard de Render
   - Haz clic en **"New +"**
   - Selecciona **"Web Service"**

3. **Conectar tu repositorio:**
   - Haz clic en **"Connect a repository"**
   - Selecciona `netpocket-web`
   - Haz clic en **"Connect"**

4. **Configurar la aplicación:**

   | Campo | Valor |
   |-------|-------|
   | Name | netpocket-web |
   | Environment | Python 3 |
   | Build Command | `pip install -r requirements.txt` |
   | Start Command | `gunicorn main:app` |
   | Plan | Free (Gratuito) |

5. **Deploy:**
   - Haz clic en **"Create Web Service"**
   - Espera a que se complete el despliegue (2-3 minutos)

---

## Paso 3: Tu URL Pública

Una vez desplegado, tu aplicación estará disponible en:
```
https://netpocket-web.onrender.com
```

(El nombre puede variar según tu configuración)

---

## 📝 Archivos Necesarios (Ya Incluidos):

✅ **Procfile** - Indica a Render cómo ejecutar la app
✅ **runtime.txt** - Especifica la versión de Python
✅ **requirements.txt** - Dependencias de Python
✅ **main.py** - Aplicación Flask
✅ **.gitignore** - Archivos a ignorar en Git

---

## 🔄 Actualizar la Aplicación

Si haces cambios en tu código:

```bash
git add .
git commit -m "Descripción del cambio"
git push origin main
```

Render detectará automáticamente los cambios y redesplegará la aplicación.

---

## ⚠️ Notas Importantes

- **Plan Gratuito de Render:**
  - La aplicación se detiene después de 15 min de inactividad
  - Se reinicia automáticamente cuando se accede
  - Limite de 750 horas/mes

- **Mejorar el Desempeño:**
  - Upgrade a plan pago si necesitas 24/7 uptime
  - Usa un CDN para imágenes

- **Variables de Entorno:**
  - Si necesitas agregar configuraciones, usa "Environment" en Render

---

## 🆘 Troubleshooting

**Error: "Build failed"**
- Verifica que `requirements.txt` existe y está correcto
- Comprueba que `Procfile` existe

**Error: "Application failed to start"**
- Revisa los logs en Render
- Verifica que `main.py` tiene `if __name__ == "__main__":` configurado correctamente

**URL no funciona**
- Espera 5 minutos después del despliegue
- Recarga la página (Ctrl+R)

---

## 📱 Compartir tu Aplicación

Tu URL pública será algo como:
```
https://netpocket-web.onrender.com
```

¡Puedes compartir este link con cualquiera! 🎉

---

**Necesitas ayuda?**
- Documentación de Render: https://render.com/docs
- Soporte: https://render.com/support

