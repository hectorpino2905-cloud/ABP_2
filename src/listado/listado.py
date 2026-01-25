from src.data.productos import productos

def listar_todos(productos):
    if len(productos) == 0:
        print("No hay productos registrados.")
        return

    print("productos:\n")
    for p in productos:
        print(p)

def listar_por_categoria(productos, categoria):
    encontrados = 0
    print("productos de la categoria:", categoria , "\n")
    for producto in productos:
        if producto["categoria"] == categoria:
            print(producto)
            encontrados += 1
    if encontrados == 0:
        print("No hay productos en esa categoría.")

def listar_por_stock(productos, stock_objetivo):
    encontrados = 0
    print("con stock =", stock_objetivo, "\n")
    for producto in productos:
        if producto["stock"] == stock_objetivo:
            print(producto)
            encontrados += 1
    if encontrados == 0:
        print("No hay productos con ese stock.")