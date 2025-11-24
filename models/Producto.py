from __future__ import annotations
from dataclasses import dataclass, field
from uuid import uuid4


@dataclass
class Producto:
    nombre: str
    precio: float
    stock: int
    id: str = field(default_factory=lambda: str(uuid4()))


    def has_stock(self, cantidad: int) -> bool:
        return self.stock >= cantidad


    def update_stock(self, delta: int) -> None:
        nuevo = self.stock + delta
        if nuevo < 0:
            raise ValueError(f"Operación inválida: stock resultante negativo (actual {self.stock}, delta {delta})")
        self.stock = nuevo


    def __str__(self) -> str:
        return f"[{self.id}] {self.nombre} — {self.precio:.2f}€ — stock: {self.stock}"




class ProductoElectronico(Producto):
    def __init__(self, nombre: str, precio: float, stock: int, garantia_meses: int):
        super().__init__(nombre, precio, stock)
        self.garantia_meses = garantia_meses


    def __str__(self) -> str:
        base = super().__str__()
        return f"{base} — garantía: {self.garantia_meses} meses"




class ProductoRopa(Producto):
    def __init__(self, nombre: str, precio: float, stock: int, talla: str, color: str):
        super().__init__(nombre, precio, stock)
        self.talla = talla
        self.color = color


def __str__(self) -> str:
    base = super().__str__()
    return f"{base} — talla: {self.talla} — color: {self.color}"