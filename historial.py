def ver_historial():
    try:
        archivo = open("historial.txt", "r")
        print(archivo.read())
        archivo.close()
    except:
        print("No hay historial")