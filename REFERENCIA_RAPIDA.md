# 🎯 REFERENCIA RÁPIDA - NetPocket Web

## 🚀 EMPEZAR EN 30 SEGUNDOS

```bash
cd c:\Users\1234\Desktop\netpocket_web
python main.py
```

Abre: `http://localhost:5000`

---

## 📍 UBICACIÓN DE ARCHIVOS IMPORTANTES

| Qué necesito | Dónde está | Qué hacer |
|---|---|---|
| Ejecutar servidor | `main.py` | `python main.py` |
| Editar página principal | `templates/index.html` | Editar HTML |
| Editar página producto | `templates/product.html` | Editar HTML |
| Cambiar estilos | `static/styles.css` | Editar CSS |
| Cambiar logo | `static/NetPocketLogo.jpeg` | Reemplazar imagen |
| Cambiar foto producto | `static/NetPocket5g.jpeg` | Reemplazar imagen |
| Leer instrucciones | `INSTALACION.md` | Leer con editor |

---

## 🎨 CAMBIOS RÁPIDOS

### Cambiar color primario
```css
/* En static/styles.css, busca: */
--primary-color: #000;
/* Cambia #000 por el color que quieras */
```

### Cambiar título de página
```html
<!-- En templates/base.html, busca: -->
<title>NetPocket | Be Free</title>
<!-- Cambia el texto -->
```

### Cambiar precio del producto
```python
# En main.py, busca:
'precio': '$299.99',
# Cambia el valor
```

---

## 🌐 RUTAS DISPONIBLES

| URL | Descripción |
|---|---|
| `http://localhost:5000` | Página principal |
| `http://localhost:5000/product/netpocket-5g` | Página de detalles |

---

## ❌ ERRORES COMUNES

**Error: "ModuleNotFoundError: No module named 'flask'"**
```bash
pip install -r requirements.txt
```

**Error: "Port 5000 already in use"**
- Edita `main.py` línea 56, cambia `port=5000` a `port=8000`

**Error: "Python no se encuentra"**
- Descarga e instala Python desde https://www.python.org
- Marca "Add Python to PATH"

---

## 📱 ESTRUCTURA RÁPIDA

```
netpocket_web/
├── main.py                    ← Servidor
├── templates/
│   ├── base.html             ← Layout
│   ├── index.html            ← Home
│   └── product.html          ← Detalles
├── static/
│   ├── styles.css            ← Estilos
│   └── *.jpeg                ← Imágenes
└── requirements.txt          ← Dependencias
```

---

## 🎯 CHECKLIST

- [ ] Python instalado (`python --version`)
- [ ] Carpeta abierta en terminal
- [ ] Ejecutado `python main.py`
- [ ] Navegador abierto en `http://localhost:5000`
- [ ] Sitio web visible
- [ ] Haz clic en producto para ver detalles
- [ ] Prueba selector de colores
- [ ] Prueba control de cantidad

---

## 📚 DOCUMENTACIÓN DISPONIBLE

1. **COMIENZA_AQUI.txt** - Guía de inicio (este)
2. **INSTALACION.md** - Instalación detallada
3. **QUICK_START.md** - Inicio rápido (5 min)
4. **README.md** - Guía completa
5. **INDEX.md** - Índice del proyecto

---

## 💾 RESPALDO DE ARCHIVOS IMPORTANTES

Antes de hacer cambios grandes, copia:
- `main.py`
- `templates/` (toda la carpeta)
- `static/styles.css`

---

**NetPocket - Be Free** ✨
