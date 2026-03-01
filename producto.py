from dataclasses import dataclass

@dataclass
class Producto:
    id: str
    nombre: str
    cantidad: int
    precio: float
    def get_id(self) -> str:
        return self.id
    def get_nombre(self) -> str:
        return self.nombre
    def get_cantidad(self) -> int:
        return self.cantidad
    def get_precio(self) -> float:
        return self.precio
    def set_nombre(self, nuevo_nombre: str) -> None:
        self.nombre = nuevo_nombre
    def set_cantidad(self, nueva_cantidad: int) -> None:
        if nueva_cantidad < 0:
            raise ValueError("La cantidad no puede ser negativa")
        self.cantidad = nueva_cantidad
    def set_precio(self, nuevo_precio: float) -> None:
        if nuevo_precio < 0:
            raise ValueError("El precio no puede ser negativo")
        self.precio = nuevo_precio