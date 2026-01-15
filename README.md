# NetPocket E-Commerce - Sitio Web Moderno

Una página web profesional y moderna para NetPocket 5G, construida con Python Flask. Incluye un catálogo de productos interactivo y página de detalles con diseño similar a las grandes tiendas (Nike, Apple, etc.).

## 🚀 Características

- **Catálogo de Productos**: Galería moderna y responsiva
- **Página de Detalles**: Vista completa del producto con especificaciones técnicas
- **Diseño Profesional**: Interfaz inspirada en tiendas de lujo como Nike
- **Responsive**: Funciona perfectamente en desktop, tablet y móvil
- **Interactivo**: Selector de colores, cantidad, reviews y más
- **Backend Python**: Desarrollado con Flask

## 📋 Requisitos

- Python 3.7 o superior
- pip (gestor de paquetes de Python)

## 🔧 Instalación

1. **Clonar o descargar el proyecto:**
```bash
cd c:\Users\1234\Desktop\netpocket_web
```

2. **Crear entorno virtual (recomendado):**
```bash
python -m venv venv
```

3. **Activar el entorno virtual:**
   - **Windows (PowerShell):**
   ```bash
   .\venv\Scripts\Activate.ps1
   ```
   - **Windows (CMD):**
   ```bash
   venv\Scripts\activate
   ```

4. **Instalar dependencias:**
```bash
pip install -r requirements.txt
```

## ▶️ Ejecutar la Aplicación

1. **Asegúrate de estar en la carpeta del proyecto**
2. **Ejecuta el servidor:**
```bash
python main.py
```

3. **Abre tu navegador en:**
```
http://localhost:5000
```

## 📁 Estructura del Proyecto

```
netpocket_web/
├── main.py                 # Aplicación Flask principal
├── requirements.txt        # Dependencias del proyecto
├── templates/              # Plantillas HTML
│   ├── base.html          # Plantilla base con navbar y footer
│   ├── index.html         # Página principal/catálogo
│   ├── product.html       # Página de detalles del producto
│   └── 404.html           # Página de error
├── static/                # Archivos estáticos
│   ├── styles.css         # Estilos CSS
│   ├── NetPocketLogo.jpeg # Logo de la empresa
│   └── NetPocket5g.jpeg   # Imagen del producto
└── README.md              # Este archivo
```

## 🎨 Características de Diseño

- **Navbar sticky**: Navegación fija en la parte superior
- **Hero section**: Sección principal con imagen y call-to-action
- **Grid de productos**: Catálogo responsivo
- **Hover effects**: Transiciones suaves y efectos visuales
- **Página de detalles**: Información completa con:
  - Selector de colores
  - Control de cantidad
  - Especificaciones técnicas
  - Reviews de clientes
  - Call-to-action

## 🌐 Rutas Disponibles

- `/` - Página principal/catálogo
- `/product/netpocket-5g` - Página de detalles del producto

## 💡 Personalización

### Agregar más productos:
1. Edita `main.py`
2. Añade un nuevo diccionario en la sección de `productos_data`
3. Crea la ruta correspondiente

### Cambiar estilos:
- Edita `static/styles.css`
- Las variables CSS están al inicio del archivo (`:root`)

### Modificar contenido:
- Edita las plantillas en `templates/`
- Usa sintaxis Jinja2 para variables dinámicas

## 📱 Responsive

El sitio se adapta automáticamente a:
- Desktop (1400px+)
- Tablets (768px - 1399px)
- Móviles (< 768px)

## 🔐 Notas de Seguridad

- En producción, cambiar `debug=True` a `debug=False` en `main.py`
- Usar variables de entorno para configuraciones sensibles
- Implementar autenticación para compras reales

## 📞 Soporte

Para reportar problemas o sugerencias, contacta con el equipo de NetPocket.

---

**NetPocket - Be Free** 🚀
Conectividad sin límites. Libertad sin cables.
