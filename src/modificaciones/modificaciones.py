from src.verificaciones.verificaciones import pedir_texto, pedir_categoria, pedir_entero


def buscar_por_sku(productos, sku):
    for p in productos:
        if p["sku"] == sku:
            return p
    return None


def eliminar_producto(productos):
    sku = pedir_entero("Ingrese SKU a eliminar: ")
    p = buscar_por_sku(productos, sku)
    if p is None:
        print("No existe un producto con ese SKU.")
        return False
    productos.remove(p)
    print("Producto eliminado.")
    return True

def agregar_producto(productos):
    sku = 1
    for p in productos:
        if p["sku"] >= sku:
            sku = p["sku"] + 1
    productos.append({
        "sku": sku,
        "marca": pedir_texto("Ingrese marca: "),
        "nombre": pedir_texto("Ingrese nombre: "),
        "categoria": pedir_categoria("Ingrese categoría: "),
        "color": pedir_texto("Ingrese color: "),
        "stock": pedir_entero("Ingrese stock: ")
        })
    print("Producto agregado.")
    return True

def modificar_producto(productos):
    sku = pedir_entero("Ingrese SKU a modificar: ")
    p = buscar_por_sku(productos, sku)

    if p is None:
        print("No existe un producto con ese SKU.")
        return False
    while True:
        print("\n¿Qué desea modificar?")
        print("1. Marca")
        print("2. Nombre")
        print("3. Categoría")
        print("4. Color")
        print("5. Stock")
        print("0. Salir")

        op = pedir_entero("Opción: ", 0, 5)
        match op:
            case 0:
                print("Modificación finalizada.")
                return True
            case 1:
                p["marca"] = pedir_texto("Nueva marca: ")
                print("Marca actualizada.")
            case 2:
                p["nombre"] = pedir_texto("Nuevo nombre: ")
                print("Nombre actualizado.")
            case 3:
                p["categoria"] = pedir_categoria("Nueva categoría: ")
                print("Categoría actualizada.")
            case 4:
                p["color"] = pedir_texto("Nuevo color: ")
                print("Color actualizado.")
            case 5:
                p["stock"] = pedir_entero("Nuevo stock: ")
                print("Stock actualizado.")