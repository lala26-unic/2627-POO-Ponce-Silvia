from mascota import Mascota

# Creo un objeto para cada uno de mis perros.
mila = Mascota("Mila María", "Perro", 1, "Shih Tzu", "Hembra")
milo = Mascota("Milo Mario", "Perro", 5, "Shih Tzu", "Macho")

print("=== MIS MASCOTAS ===")
mila.mostrar_informacion()
mila.hacer_sonido()

milo.mostrar_informacion()
milo.hacer_sonido()
