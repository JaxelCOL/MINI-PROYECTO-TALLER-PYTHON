import productos
import pedidos
import historial

carrito = []

while True:
    print("\n--- TIENDA ---")
    print("1. Ver productos")
    print("2. Agregar producto al pedido")
    print("3. Ver mi pedido")
    print("4. Ver historial")
    print("5. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        productos.ver_productos()

    elif opcion == "2":
        nombre = input("Nombre del producto: ")
        cantidad = int(input("Cantidad: "))
        pedidos.agregar_pedido(carrito, nombre, cantidad)

    elif opcion == "3":
        pedidos.listar_pedido(carrito)

    elif opcion == "4":
        historial.ver_historial()

    elif opcion == "5":
        print("Gracias por usar la tienda")
        break