def agregar_pedido(carrito, nombre, cantidad):
    carrito.append({"nombre": nombre, "cantidad": cantidad})
    print("Producto agregado")

def listar_pedido(carrito):
    if not carrito:
        print("Carrito vacío")
        return

    for item in carrito:
        print(item["nombre"], "x", item["cantidad"])