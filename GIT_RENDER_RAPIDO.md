# 🚀 COMANDO RÁPIDO PARA GIT Y RENDER

## Paso 1: Inicializar Git en tu carpeta

```powershell
cd c:\Users\1234\Desktop\netpocket_web

# Inicializar repositorio
git init
git add .
git commit -m "NetPocket Web - Aplicación E-Commerce"
```

## Paso 2: Crear repositorio en GitHub

1. Ve a: https://github.com/new
2. Nombre: `netpocket-web`
3. Descripción: "NetPocket 5G E-Commerce Web"
4. Haz público
5. Clic en "Create repository"

## Paso 3: Conectar con GitHub

```powershell
# Reemplaza TU_USUARIO con tu usuario de GitHub
git branch -M main
git remote add origin https://github.com/TU_USUARIO/netpocket-web.git
git push -u origin main
```

## Paso 4: Desplegar en Render

1. Ve a: https://render.com/dashboard
2. Clic en "New +"
3. Selecciona "Web Service"
4. Conecta tu repositorio `netpocket-web`
5. Configura:
   - **Name:** netpocket-web
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn main:app`
6. Clic en "Create Web Service"

## ✅ ¡Listo!

Tu app estará en: `https://netpocket-web.onrender.com`

---

## 📝 Futuras Actualizaciones

Para subir cambios:

```powershell
git add .
git commit -m "Describe tu cambio aquí"
git push origin main
```

Render se actualizará automáticamente 🚀

