productos = []

while True:
    print("\n--- Sistema de Gestión de Productos ---")
    print("1. Agregar producto")
    print("2. Mostrar productos")
    print("3. Buscar producto")
    print("4. Eliminar producto")
    print("5. Salir")

    opcion = input("Ingrese una opción: ")

    # Opción 1: Agregar producto
    if opcion == "1":
        nombre = input("Nombre del producto: ").strip()
        categoria = input("Categoría: ").strip()
        precio = input("Precio (sin centavos): ").strip()

        if nombre and categoria and precio.isdigit():
            productos.append([nombre, categoria, int(precio)])
            print("Producto agregado correctamente.")
        else:
            print("Datos inválidos. Por favor, vuelva a intentarlo.")

    # Opción 2: Mostrar productos
    elif opcion == "2":
        if not productos:
            print("No hay productos registrados.")
        else:
            print("\nLista de productos:")
            for i, p in enumerate(productos, start=1):
                print(f"{i}. {p[0]} - {p[1]} - ${p[2]}")

    # Opción 3: Buscar producto por nombre
    elif opcion == "3":
        if not productos:
            print("No hay productos registrados.")
        else:
            buscar = input("Ingrese nombre o parte del nombre: ").strip().lower()
            if not buscar:
                print("Búsqueda vacía. Ingrese al menos un carácter.")
            else:
                encontrados = [p for p in productos if buscar in p[0].lower()]
                if encontrados:
                    for p in encontrados:
                        print(f"{p[0]} - {p[1]} - ${p[2]}")
                else:
                    print("No se encontraron productos con ese nombre.")

    # Opción 4: Eliminar producto
    elif opcion == "4":
        if not productos:
            print("No hay productos para eliminar.")
        else:
            for i, p in enumerate(productos, start=1):
                print(f"{i}. {p[0]} - {p[1]} - ${p[2]}")
            num = input("Número del producto a eliminar: ")
            if num.isdigit() and 1 <= int(num) <= len(productos):
                eliminado = productos.pop(int(num) - 1)
                print(f"Producto eliminado: {eliminado[0]}")
            else:
                print("Número inválido.")

    # Opción 5: Salir del programa
    elif opcion == "5":
        print("Programa finalizado.")
        break

    else:
        print("Opción inválida. Intente nuevamente.")
