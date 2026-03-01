Sistema Avanzado de Gestión de Inventario

1 Descripción
Este programa es un sistema de gestión de inventario desarrollado en Python.
Permite administrar los productos de una tienda mediante un menú interactivo en consola.

El sistema permite:
- Agregar productos
- Eliminar productos
- Actualizar cantidad y precio
- Buscar productos por nombre
- Mostrar todo el inventario
- Guardar y cargar los datos automáticamente

---

2 Programación Orientada a Objetos (POO)

Se implementaron dos clases principales:

3 Clase Producto
Representa un producto individual del inventario.

Atributos:
- id: identificador único del producto
- nombre: nombre del producto
- cantidad: stock disponible
- precio: valor del producto

Incluye métodos getters y setters para aplicar encapsulamiento y controlar modificaciones.

4 Clase Inventario
Administra todos los productos de la tienda.

Funciones principales:
- agregar_producto()
- eliminar_producto()
- actualizar_cantidad()
- actualizar_precio()
- buscar_por_nombre()
- listar_todos()

---

5 Uso de Colecciones

Se utilizó un **diccionario (dict)** para almacenar los productos:

id → objeto Producto

Esto permite:
- Búsqueda rápida por ID
- Eliminación eficiente
- Actualización directa

También se usan **listas (list)** para mostrar productos y realizar búsquedas por nombre.

---

6 Almacenamiento en Archivos (Persistencia)

Se implementó guardado y carga usando archivos JSON.

Archivo utilizado:
`inventario.json`

Funcionamiento:
- Al iniciar el programa se cargan los productos desde el archivo.
- Al salir del programa se guardan automáticamente.

Esto permite que los datos no se pierdan al cerrar la aplicación.

---

7 Ejecución del programa

Ejecutar:

python main.py

Luego utilizar el menú interactivo.

---

8 Opciones del menú

1. Añadir producto
2. Eliminar producto
3. Actualizar cantidad
4. Actualizar precio
5. Buscar por nombre
6. Mostrar todos los productos
7. Guardar inventario
0. Salir