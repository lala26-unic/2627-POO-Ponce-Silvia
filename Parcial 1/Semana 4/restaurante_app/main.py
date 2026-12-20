from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


restaurante = Restaurante("Sabores de Mi Tierra")

# Registro los productos con su categoría y precio en dólares.
restaurante.agregar_producto(Producto("Encebollado", "Plato fuerte", 4.00))
restaurante.agregar_producto(Producto("Bolón de verde", "Desayuno", 3.00))
restaurante.agregar_producto(Producto("Arroz con menestra y carne", "Plato fuerte", 5.00))
restaurante.agregar_producto(Producto("Jugo de mora", "Bebida", 1.50))
restaurante.agregar_producto(Producto("Flan de caramelo", "Postre", 2.00))

# Asigno un código y una mesa diferente a cada cliente.
restaurante.registrar_cliente(Cliente("C001", "Ana Torres", 1))
restaurante.registrar_cliente(Cliente("C002", "Luis Pérez", 2))
restaurante.registrar_cliente(Cliente("C003", "Sofía Vega", 3))

print("=" * 50)
print(restaurante.nombre.center(50))
print("=" * 50)
restaurante.mostrar_productos()
restaurante.mostrar_clientes()
