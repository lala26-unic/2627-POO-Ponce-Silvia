def ingresar_datos():
    nombre = input("Nombre: ").strip()
    especie = input("Especie: ").strip()
    raza = input("Raza: ").strip()
    sexo = input("Sexo: ").strip()
    edad = input("Edad en años: ").strip()

    # Acepto también el cero para mascotas menores de un año.
    while not edad.isdecimal():
        edad = input("Ingresa un número entero desde 0: ").strip()
    return nombre, especie, int(edad), raza, sexo


def mostrar_informacion(nombre, especie, edad, raza, sexo):
    unidad = "año" if edad == 1 else "años"
    print(f"\n--- {nombre} ---")
    print(f"Especie: {especie}")
    print(f"Raza:    {raza}")
    print(f"Sexo:    {sexo}")
    print(f"Edad:    {edad} {unidad}")


def emitir_sonido(especie):
    # Convierto a minúsculas para reconocer tanto Perro como perro.
    if especie.lower() == "perro":
        print("Sonido:  Guau")
    elif especie.lower() == "gato":
        print("Sonido:  Miau")
    else:
        print("Sonido:  Desconocido")


# Guardo los datos en variables y los paso a las funciones que muestran la ficha y el sonido.
print("=== REGISTRO DE MASCOTA ===")
nombre, especie, edad, raza, sexo = ingresar_datos()
mostrar_informacion(nombre, especie, edad, raza, sexo)
emitir_sonido(especie)
