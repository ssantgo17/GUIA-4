# crud.py - CRUD mínimo en español (almacenamiento en datos.json)
import json, os
from typing import List, Dict

ARCHIVO = "datos.json"

def _cargar() -> List[Dict]:
    if not os.path.exists(ARCHIVO):
        _guardar([])
        return []
    with open(ARCHIVO, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def _guardar(datos: List[Dict]):
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, indent=2)

def crear_producto(id_: int, nombre: str, descripcion: str, precio: float, cantidad: int) -> Dict:
    datos = _cargar()
    if any(p["id"] == id_ for p in datos):
        raise ValueError("ID duplicado")
    p = {"id": id_, "nombre": nombre, "descripcion": descripcion, "precio": precio, "cantidad": cantidad}
    datos.append(p)
    _guardar(datos)
    return p

def leer_producto(id_: int) -> Dict:
    datos = _cargar()
    for p in datos:
        if p["id"] == id_:
            return p
    raise ValueError("Producto no encontrado")

def actualizar_producto(id_: int, **campos) -> Dict:
    datos = _cargar()
    for p in datos:
        if p["id"] == id_:
            for k, v in campos.items():
                if k in p and k != "id":
                    p[k] = v
            _guardar(datos)
            return p
    raise ValueError("Producto no existente")

def eliminar_producto(id_: int) -> bool:
    datos = _cargar()
    for p in datos:
        if p["id"] == id_:
            datos.remove(p)
            _guardar(datos)
            return True
    raise ValueError("Producto no existente")

