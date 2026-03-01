import json
from pathlib import Path
from inventario import Inventario
from producto import Producto
ARCHIVO = "inventario.json"
def guardar(inventario: Inventario) -> None:
    data = []
    for p in inventario.productos.values():
        data.append({
            "id": p.id,
            "nombre": p.nombre,
            "cantidad": p.cantidad,
            "precio": p.precio
        })
    Path(ARCHIVO).write_text(
        json.dumps(data, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )
def cargar() -> Inventario:
    inv = Inventario()
    path = Path(ARCHIVO)
    if not path.exists():
        return inv
    contenido = path.read_text(encoding="utf-8").strip()
    if not contenido:
        return inv
    data = json.loads(contenido)
    for item in data:
        p = Producto(
            id=str(item["id"]),
            nombre=item["nombre"],
            cantidad=int(item["cantidad"]),
            precio=float(item["precio"])
        )
        inv.agregar_producto(p)
    return inv