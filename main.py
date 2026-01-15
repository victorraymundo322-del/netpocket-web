from flask import Flask, render_template
import os

app = Flask(__name__, 
            template_folder=os.path.join(os.path.dirname(__file__), 'templates'),
            static_folder=os.path.join(os.path.dirname(__file__), 'static'))

@app.route("/")
def home():
    """Página principal con catálogo de productos"""
    productos = {
        'netpocket_5g': {
            'nombre': 'NetPocket 5G',
            'descripcion': 'Internet portátil de alto rendimiento',
            'precio': '$2,499 MXN',
            'imagen': 'NetPocket5g.jpeg',
            'slug': 'netpocket-5g'
        }
    }
    return render_template("index.html", productos=productos)

@app.route("/product/<producto_slug>")
def product_detail(producto_slug):
    """Página de detalles del producto"""
    productos_data = {
        'netpocket-5g': {
            'nombre': 'NetPocket 5G',
            'precio': '$2,499 MXN',
            'imagen': 'NetPocket5g.jpeg',
            'descripcion': '''NetPocket nace con una misión clara: devolverle la libertad al internet. 

En un mundo donde la conectividad define lo que podemos hacer, crear y lograr, creemos que nadie debería estar atado a cables, instalaciones complicadas o redes inestables. 

Por eso desarrollamos una solución portátil, poderosa y diseñada para acompañarte a donde vayas. 

Nuestro primer producto, NetPocket 5G, es un módem compacto de alto rendimiento que concentra la potencia de una red 5G en un dispositivo elegante, ligero y fácil de usar. Diseñado para caber en la palma de tu mano, NetPocket te permite crear tu propia red privada de alta velocidad en segundos, sin importar si estás en casa, en la oficina, viajando o trabajando en exteriores.

A pesar de su tamaño reducido, NetPocket está construido para ofrecer un rendimiento superior: conexión estable, baja latencia y capacidad para conectar múltiples dispositivos al mismo tiempo. Sus antenas integradas y su sistema inteligente de señal garantizan una cobertura sólida y una experiencia de navegación fluida incluso en movimiento.

NetPocket no es solo un módem: es una nueva forma de vivir la conectividad. Es independencia, movilidad y poder digital en un solo dispositivo.

NetPocket - Be Free.''',
            'caracteristicas': [
                'Conectividad 5G de ultra alta velocidad',
                'Diseño compacto que cabe en la palma de tu mano',
                'Batería de larga duración',
                'Conexión de múltiples dispositivos simultáneamente',
                'Antenas integradas inteligentes',
                'Baja latencia para streaming y gaming',
                'Sistema de señal adaptativo',
                'Fácil de usar - setup en segundos'
            ]
        }
    }
    
    if producto_slug not in productos_data:
        return "Producto no encontrado", 404
    
    producto = productos_data[producto_slug]
    return render_template("product.html", producto=producto)

@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404

if __name__ == "__main__":
    import os
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)


