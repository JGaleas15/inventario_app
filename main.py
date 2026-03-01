from producto import Producto
from storage import guardar, cargar

def mostrar_producto(p: Producto) -> None:
    print(f"ID: {p.id} | Nombre: {p.nombre} | Cantidad: {p.cantidad} | Precio: ${p.precio:.2f}")

def menu():
    inventario = cargar()  # carga al iniciar
    while True:
        print("\n===== SISTEMA DE INVENTARIO =====")
        print("1. Añadir producto")
        print("2. Eliminar producto")
        print("3. Actualizar cantidad")
        print("4. Actualizar precio")
        print("5. Buscar por nombre")
        print("6. Mostrar todos")
        print("7. Guardar")
        print("0. Salir")
        op = input("Seleccione: ").strip()
        if op == "1":
            pid = input("ID: ").strip()
            nombre = input("Nombre: ").strip()
            cantidad = int(input("Cantidad: "))
            precio = float(input("Precio: "))
            p = Producto(pid, nombre, cantidad, precio)
            if inventario.agregar_producto(p):
                print("Producto agregado.")
            else:
                print("Ese ID ya existe.")
        elif op == "2":
            pid = input("ID a eliminar: ").strip()
            if inventario.eliminar_producto(pid):
                print("Producto eliminado.")
            else:
                print("No existe ese ID.")
        elif op == "3":
            pid = input("ID: ").strip()
            cantidad = int(input("Nueva cantidad: "))
            if inventario.actualizar_cantidad(pid, cantidad):
                print("Cantidad actualizada.")
            else:
                print("No existe ese ID.")
        elif op == "4":
            pid = input("ID: ").strip()
            precio = float(input("Nuevo precio: "))
            if inventario.actualizar_precio(pid, precio):
                print("Precio actualizado.")
            else:
                print("No existe ese ID.")
        elif op == "5":
            nombre = input("Nombre a buscar: ").strip()
            encontrados = inventario.buscar_por_nombre(nombre)
            if not encontrados:
                print("No encontrado.")
            else:
                for p in encontrados:
                    mostrar_producto(p)
        elif op == "6":
            todos = inventario.listar_todos()
            if not todos:
                print("Inventario vacío.")
            else:
                for p in todos:
                    mostrar_producto(p)
        elif op == "7":
            guardar(inventario)
            print("Inventario guardado en inventario.json")
        elif op == "0":
            guardar(inventario)  # guardado automático
            print("guardado automático. Saliendo...")
            break
        else:
            print("Opción inválida.")
if __name__ == "__main__":
    menu()