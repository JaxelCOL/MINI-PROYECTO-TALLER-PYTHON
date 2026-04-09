def ver_productos():
    lista = [
        {"nombre": "Camiseta", "precio": 50000},
        {"nombre": "Pantalon", "precio": 80000},
        {"nombre": "Gorra", "precio": 30000}
    ]

    for p in lista:
        print(p["nombre"], "-", p["precio"])