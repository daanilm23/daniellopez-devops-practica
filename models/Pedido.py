from dataclasses import dataclass, field
from typing import List, Tuple
from uuid import uuid4
from datetime import datetime
from .Usuario import Cliente
from .Producto import Producto


@dataclass
class Pedido:
    cliente: Cliente
    items: List[Tuple[Producto, int]]
    fecha: datetime = field(default_factory=datetime.now)
    id: str = field(default_factory=lambda: str(uuid4()))


    def total(self) -> float:
        return sum(prod.precio * qty for prod, qty in self.items)


    def __str__(self) -> str:
        lineas = [f"Pedido {self.id} — Cliente: {self.cliente.nombre} — Fecha: {self.fecha.isoformat()}"]
        for prod, qty in self.items:
            lineas.append(f" - {prod.nombre} x{qty} @ {prod.precio:.2f}€ = {prod.precio * qty:.2f}€")
        lineas.append(f"Total: {self.total():.2f}€")
        return "\n".join(lineas)