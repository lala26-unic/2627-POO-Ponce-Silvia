class Mascota:
    # Cada mascota guarda sus propios datos.
    def __init__(self, nombre, especie, edad, raza, sexo):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad
        self.raza = raza
        self.sexo = sexo

    def mostrar_informacion(self):
        unidad = "año" if self.edad == 1 else "años"
        print(f"\n--- {self.nombre} ---")
        print(f"Especie: {self.especie}")
        print(f"Raza:    {self.raza}")
        print(f"Sexo:    {self.sexo}")
        print(f"Edad:    {self.edad} {unidad}")

    def hacer_sonido(self):
        # Cada mascota usa su especie para elegir el sonido.
        if self.especie.lower() == "perro":
            print("Sonido:  Guau")
        elif self.especie.lower() == "gato":
            print("Sonido:  Miau")
        else:
            print("Sonido:  Desconocido")
