from typing import Dict, List
from producto import Producto

class Inventario:

    def __init__(self):
        self.productos: Dict[str, Producto] = {}
    def agregar_producto(self, producto: Producto) -> bool:
        if producto.id in self.productos:
            return False
        self.productos[producto.id] = producto
        return True
    def eliminar_producto(self, producto_id: str) -> bool:
        if producto_id not in self.productos:
            return False
        del self.productos[producto_id]
        return True
    def actualizar_cantidad(self, producto_id: str, nueva_cantidad: int) -> bool:
        if producto_id not in self.productos:
            return False
        self.productos[producto_id].set_cantidad(nueva_cantidad)
        return True
    def actualizar_precio(self, producto_id: str, nuevo_precio: float) -> bool:
        if producto_id not in self.productos:
            return False
        self.productos[producto_id].set_precio(nuevo_precio)
        return True
    def buscar_por_nombre(self, nombre: str) -> List[Producto]:
        nombre = nombre.strip().lower()
        return [p for p in self.productos.values() if p.nombre.strip().lower() == nombre]
    def listar_todos(self) -> List[Producto]:
        return list(self.productos.values())