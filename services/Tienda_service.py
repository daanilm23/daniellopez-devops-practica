from typing import Dict, List, Tuple
from datetime import datetime
from collections import defaultdict


from models.Producto import Producto
from models.Usuario import Usuario, Cliente, Administrador
from models.Pedido import Pedido


class TiendaService:
    def __init__(self):
        self._productos: Dict[str, Producto] = {}
        self._usuarios: Dict[str, Usuario] = {}
        self._pedidos: Dict[str, Pedido] = {}


    # Usuarios
    def registrar_cliente(self, nombre: str, email: str, direccion: str) -> Cliente:
        cliente = Cliente(nombre=nombre, email=email, direccion=direccion)
        self._usuarios[cliente.id] = cliente
        return cliente


    def registrar_administrador(self, nombre: str, email: str) -> Administrador:
        admin = Administrador(nombre=nombre, email=email)
        self._usuarios[admin.id] = admin
        return admin


    def get_usuario(self, uid: str) -> Usuario:
        return self._usuarios.get(uid)


    # Productos
    def añadir_producto(self, producto: Producto) -> None:
        self._productos[producto.id] = producto


    def eliminar_producto(self, pid: str) -> bool:
        return self._productos.pop(pid, None) is not None


    def listar_productos(self) -> List[Producto]:
        return list(self._productos.values())


    def obtener_producto(self, pid: str) -> Producto:
        return self._productos.get(pid)


    # Pedidos
    def realizar_pedido(self, cliente_id: str, items: List[Tuple[str, int]]) -> Pedido:
        usuario = self.get_usuario(cliente_id)
        if usuario is None:
            raise ValueError("Usuario no encontrado")
        if not isinstance(usuario, Cliente):
            raise ValueError("Solo los clientes pueden realizar pedidos")


        productos_para_pedido: List[Tuple[Producto, int]] = []
        # Comprobar stock
        for pid, qty in items:
            prod = self.obtener_producto(pid)
            if prod is None:
                raise ValueError(f"Producto {pid} no encontrado")
            if qty <= 0:
                raise ValueError("La cantidad debe ser > 0")
            if not prod.has_stock(qty):
                raise ValueError(f"Stock insuficiente para {prod.nombre} (pedido {qty}, disponible {prod.stock})")
            productos_para_pedido.append((prod, qty))


        # Descontar stock
        for prod, qty in productos_para_pedido:
            prod.update_stock(-qty)


        pedido = Pedido(cliente=usuario, items=productos_para_pedido)
        self._pedidos[pedido.id] = pedido
        return pedido


    def listar_pedidos_por_usuario(self, usuario_id: str) -> List[Pedido]:
        return sorted([p for p in self._pedidos.values() if p.cliente.id == usuario_id], key=lambda x: x.fecha)