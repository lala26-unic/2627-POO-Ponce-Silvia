# Asignatura: Programación Orientada a Objetos (POO)
# Semana: 2
# Tema: Clases y objetos en Python – Préstamo de libros
# Estudiante: Silvia Ponce


class Libro:
    # Cada libro comienza disponible para préstamo.
    def __init__(self, titulo, autor, paginas):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas
        self.disponible = True

    def mostrar_informacion(self):
        print("Título:  ", self.titulo)
        print("Autor:   ", self.autor)
        print("Páginas: ", self.paginas)
        if self.disponible:
            print("Estado:   Disponible")
        else:
            print("Estado:   Prestado")
        print()

    def prestar(self):
        # Solo se puede prestar un libro disponible.
        if self.disponible:
            self.disponible = False
            print("Se prestó el libro:", self.titulo)
        else:
            print("El libro ya está prestado:", self.titulo)


# Creamos dos libros diferentes.
el_principito = Libro("El principito", "Antoine de Saint-Exupéry", 96)
matilda = Libro("Matilda", "Roald Dahl", 240)

print("=" * 40)
print("BIBLIOTECA | ANTES DEL PRÉSTAMO")
print("=" * 40)
print()
el_principito.mostrar_informacion()
matilda.mostrar_informacion()

# Prestamos únicamente El principito.
el_principito.prestar()

print()
print("=" * 40)
print("BIBLIOTECA | DESPUÉS DEL PRÉSTAMO")
print("=" * 40)
print()
el_principito.mostrar_informacion()
matilda.mostrar_informacion()
