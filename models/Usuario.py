from dataclasses import dataclass, field
from uuid import uuid4


@dataclass
class Usuario:
    nombre: str
    email: str
    id: str = field(default_factory=lambda: str(uuid4()))


    def is_admin(self) -> bool:
        return False


    def __str__(self) -> str:
        return f"[{self.id}] {self.nombre} <{self.email}>"




@dataclass
class Cliente(Usuario):
    direccion: str = ""


    def __str__(self) -> str:
        return f"Cliente: {super().__str__()} — dirección: {self.direccion}"




@dataclass
class Administrador(Usuario):
    def is_admin(self) -> bool:
        return True


    def __str__(self) -> str:
        return f"Administrador: {super().__str__()}"