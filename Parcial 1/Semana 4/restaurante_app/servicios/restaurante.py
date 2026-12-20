class Restaurante:
    def __init__(self, nombre):
        self.nombre = nombre
        # Cada restaurante tiene sus propias listas de objetos.
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def registrar_cliente(self, cliente):
        self.clientes.append(cliente)

    def mostrar_productos(self):
        print("\nPRODUCTOS REGISTRADOS")
        print("-" * 50)
        print(f"{'Producto':<28} {'Categoría':<15} Precio")
        print("-" * 50)
        for producto in self.productos:
            # print usa el método __str__ del producto.
            print(producto)

    def mostrar_clientes(self):
        print("\nCLIENTES REGISTRADOS")
        print("-" * 50)
        print(f"{'Código':<10} {'Nombre':<25} Mesa")
        print("-" * 50)
        for cliente in self.clientes:
            print(cliente)
