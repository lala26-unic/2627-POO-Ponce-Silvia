class Cliente:
    def __init__(self, codigo, nombre, numero_mesa):
        self.codigo = codigo
        self.nombre = nombre
        self.numero_mesa = numero_mesa

    # Organizo los datos del cliente para mostrarlos en consola.
    def __str__(self):
        return f"{self.codigo:<10} {self.nombre:<25} Mesa {self.numero_mesa}"
