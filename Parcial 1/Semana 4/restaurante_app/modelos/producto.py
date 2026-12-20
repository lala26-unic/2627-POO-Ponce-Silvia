class Producto:
    def __init__(self, nombre, categoria, precio):
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    def __str__(self):
        # Muestro el precio en dólares con dos decimales.
        return f"{self.nombre:<28} {self.categoria:<15} ${self.precio:.2f}"
