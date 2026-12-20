# Semana 4 · Organización modular de un proyecto Python con programación orientada a objetos

**Estudiante** Silvia Ponce

## Objetivo

Aplicar la programación orientada a objetos en Python y aprender a separar las responsabilidades de un programa en distintos módulos.

## Sabores de Mi Tierra

El sistema registra cinco productos de un restaurante de comida ecuatoriana y tres clientes ficticios. En la consola muestra dos tablas. La primera incluye el nombre, la categoría y el precio en dólares de cada producto. La segunda muestra el código, el nombre y la mesa de cada cliente.

## Estructura del proyecto

```text
Semana 4/
├── restaurante_app/
│   ├── modelos/
│   │   ├── producto.py
│   │   └── cliente.py
│   ├── servicios/
│   │   └── restaurante.py
│   └── main.py
└── README.md
```

## Responsabilidades de los archivos

| Archivo | Responsabilidad |
| --- | --- |
| [producto.py](restaurante_app/modelos/producto.py) | Define la clase `Producto`. Su método `__str__()` presenta los datos del producto con el precio a dos decimales. |
| [cliente.py](restaurante_app/modelos/cliente.py) | Define la clase `Cliente` y usa `__str__()` para presentar el código, el nombre y la mesa. |
| [restaurante.py](restaurante_app/servicios/restaurante.py) | Define la clase `Restaurante`. Guarda los productos y clientes en dos listas y permite registrar y mostrar sus datos. |
| [main.py](restaurante_app/main.py) | Importa las clases, crea el restaurante, registra los objetos y llama a los métodos que muestran las tablas. |
| `README.md` | Explica la organización del proyecto y cómo ejecutarlo. |

## Ejecución

Abre una terminal en la carpeta `Parcial 1/Semana 4` y ejecuta el siguiente comando con Python 3.

```bash
python restaurante_app/main.py
```

Los datos están definidos en `main.py`, así que las dos tablas aparecen sin tener que ingresar información por teclado.

## Reflexión personal

Al separar el programa en archivos me resultó más fácil saber dónde hacer cada cambio. Por ejemplo, para mostrar los precios con dos decimales solo tuve que revisar la clase `Producto`. Así entendí cómo dividir las responsabilidades me ayuda a leer y corregir el código.

También considero que esta forma de organizar un proyecto facilita su mantenimiento, ya que, si en algún momento quisiera agregar nuevas funcionalidades al sistema del restaurante, podría hacerlo sin tener que modificar todo el programa.
