# Semana 2 · Clases y objetos en Python

## Préstamo de libros en una biblioteca

En esta actividad representé dos libros de una biblioteca, *El principito* y *Matilda*. El programa muestra los datos de cada libro y permite ver cuál sigue disponible después de realizar un préstamo.

## Objetivo

Comprender cómo puedo crear dos objetos a partir de una misma clase y cambiar el estado de uno sin afectar al otro.

## Conceptos aplicados

| Concepto | Aplicación en mi programa |
| --- | --- |
| Clase | Definí `Libro` para representar los libros de la biblioteca. |
| Atributos | Usé `titulo`, `autor`, `paginas` y `disponible` para guardar los datos de cada libro. |
| Métodos | Con `mostrar_informacion()` presento los datos y con `prestar()` registro el préstamo si el libro está disponible. |
| Objetos | Creé `el_principito` y `matilda` a partir de la clase `Libro`. |

## Funcionamiento

1. Al crear cada libro, el constructor `__init__` guarda sus datos y asigna el valor `True` a `disponible`. Por eso los dos aparecen disponibles al inicio.
2. Al ejecutar `el_principito.prestar()`, el valor de `disponible` cambia a `False` solo para *El principito*.
3. Al mostrar otra vez los dos libros, puedo comprobar que *El principito* figura como prestado y *Matilda* sigue disponible.

## Código

[Ver el programa en libro.py](libro.py)
