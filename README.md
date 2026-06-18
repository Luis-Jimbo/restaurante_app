# Sistema de Gestión de Restaurante - Programación Orientada a Objetos

Este repositorio contiene la resolución de la actividad práctica de la semana 4, desarrollando un sistema modular para un restaurante.

## Información del Estudiante
* **Nombre Completo:** Luis Jimbo
* **Asignatura:** Programación Orientada a Objetos

---

## Estructura del Proyecto Realizada
* **`modelos/producto.py`**: Define la clase `Producto` con atributos de nombre, precio y categoría.
* **`modelos/cliente.py`**: Define la clase `Cliente`, maneja las mesas y gestiona la lista de pedidos de forma independiente.
* **`servicios/restaurante.py`**: Funciona como el cerebro controlador del menú y la asignación de mesas del establecimiento.
* **`main.py`**: Punto de arranque donde se instancian los objetos y se ejecuta la lógica del negocio.

---

## Conclusiones sobre la Modularidad
* **Separación de Responsabilidades:** Organizar el proyecto en paquetes (`modelos` y `servicios`) permite que cada clase se encargue exclusivamente de su lógica, facilitando la detección de errores.
* **Mantenimiento Limpio:** Gracias al uso correcto de las importaciones (`from ... import ...`), el archivo principal `main.py` se mantiene limpio, legible y enfocado únicamente en la ejecución del flujo principal.
