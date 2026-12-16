# Semana 3 · Sistema de gestión de mascotas

**Estudiante** Silvia Ponce

En esta tarea comparo dos formas de registrar los datos de una mascota y mostrar su ficha en consola con Python.

## Programación tradicional

En [tradicional.py](programacion_tradicional/tradicional.py) uso funciones para pedir por teclado el nombre, la especie, la raza, el sexo y la edad de una mascota. Si la edad es negativa o no es un número entero, el programa vuelve a pedirla. Al final muestra la ficha y el sonido según la especie.

## Programación orientada a objetos

En [mascota.py](programacion_poo/mascota.py) definí la clase `Mascota` con sus atributos y los métodos `mostrar_informacion()` y `hacer_sonido()`. En [main.py](programacion_poo/main.py) creé dos objetos con los datos de mis perros.

Apliqué la abstracción al elegir los datos y las acciones que necesito para representar a cada mascota. Por ejemplo, cuando llamo a `mila.hacer_sonido()`, la clase se encarga de elegir el sonido según la especie.

| Nombre | Especie | Raza | Sexo | Edad | Sonido |
| --- | --- | --- | --- | --- | --- |
| Mila María | Perro | Shih Tzu | Hembra | 1 año | Guau |
| Milo Mario | Perro | Shih Tzu | Macho | 5 años | Guau |

## Ejecución

Desde la carpeta `Semana 3`, ejecuta el comando del programa que quieras probar.

Para ingresar una mascota por teclado, usa `python programacion_tradicional/tradicional.py`.

Para ver las fichas de Mila y Milo, usa `python programacion_poo/main.py`.

## Reflexión personal

Usar a Mila y Milo como ejemplo me ayudó a entender la diferencia entre una clase y un objeto. Los dos son de la misma raza y ladran igual, pero cada uno tiene su nombre y su edad. En el programa tradicional tuve que pasar esos datos a la función que muestra la ficha. Con la clase `Mascota`, me bastó con escribir `mila.mostrar_informacion()` para ver los datos de Mila. Así entendí mejor para qué sirve `self` y cómo puedo usar el mismo método para mis dos perros.

Considero que la programación tradicional es más sencilla para realizar tareas pequeñas, mientras que la programación orientada a objetos permite mantener la información más organizada y facilita agregar nuevas mascotas sin tener que repetir todo el código.
