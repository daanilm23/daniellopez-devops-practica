from services.Tienda_service import TiendaService
from models.Producto import ProductoElectronico, ProductoRopa, Producto




def main():
    tienda = TiendaService()


    # Registrar usuarios
    c1 = tienda.registrar_cliente("Ana", "ana@example.com", "Calle 1")
    c2 = tienda.registrar_cliente("Luis", "luis@example.com", "Calle 2")
    c3 = tienda.registrar_cliente("Marta", "marta@example.com", "Calle 3")
    admin = tienda.registrar_administrador("Admin", "admin@tienda.com")


    print("Usuarios registrados:")
    for u in [c1, c2, c3, admin]:
        print(" -", u)


    # Crear productos
    p1 = ProductoElectronico("Auriculares inalámbricos", 59.99, 10, garantia_meses=24)
    p2 = ProductoRopa("Camiseta básica", 14.99, 30, talla='M', color='blanco')
    p3 = ProductoElectronico("Smartphone X", 699.0, 5, garantia_meses=12)
    p4 = ProductoRopa("Pantalones vaqueros", 49.5, 20, talla='L', color='azul')
    p5 = Producto("Libro", 29.9, 15)


    for p in [p1, p2, p3, p4, p5]:
        tienda.añadir_producto(p)


    print("\nInventario inicial:")
    for pr in tienda.listar_productos():
        print(" -", pr)


    # Simular pedidos
    pedido1 = tienda.realizar_pedido(c1.id, [(p1.id, 1), (p5.id, 2)])
    pedido2 = tienda.realizar_pedido(c2.id, [(p2.id, 3)])
    pedido3 = tienda.realizar_pedido(c3.id, [(p3.id, 1), (p4.id, 1)])


    print("\nPedidos realizados:")
    print(pedido1)
    print()
    print(pedido2)
    print()
    print(pedido3)


    # Histórico de un cliente
    print(f"\nHistórico de pedidos de {c1.nombre}:")
    for p in tienda.listar_pedidos_por_usuario(c1.id):
        print(p)


    # Inventario actualizado
    print("\nInventario actualizado:")
    for pr in tienda.listar_productos():
        print(" -", pr)




if __name__ == '__main__':
    main()