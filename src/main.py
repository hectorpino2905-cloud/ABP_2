from src.data.productos import productos

from src.verificaciones.verificaciones import pedir_entero, pedir_categoria
from src.modificaciones.modificaciones import agregar_producto, eliminar_producto, modificar_producto, buscar_por_sku
from src.listado.listado import listar_todos, listar_por_categoria, listar_por_stock

def main():
    while True:
        print("\n--- MENÚ ---")
        print("1. Listar productos")
        print("2. Buscar producto por SKU")
        print("3. Agregar producto")
        print("4. Eliminar producto")
        print("5. Modificar producto")
        print("6. Listar por categoría")
        print("7. Listar por stock")
        print("0. Salir")


        op = pedir_entero("Opción: ", 0, 7)


        match op:
            case 0:
                print("Saliendo...")
                break
            case 1:
                listar_todos(productos)
            case 2:
                sku = pedir_entero("Ingrese SKU a buscar: ")
                p = buscar_por_sku(productos, sku)
                if p is None:
                    print("No existe un producto con ese SKU.")
                else:
                    print("\nProducto encontrado:")
                    print(p)
            case 3:
                agregar_producto(productos)
            case 4:
                eliminar_producto(productos)
            case 5:
                modificar_producto(productos)
            case 6:
                cat = pedir_categoria("Ingrese categoría: ")
                listar_por_categoria(productos, cat)
            case 7:
                stock = pedir_entero("Ingrese stock a filtrar: ")
                listar_por_stock(productos, stock)
main()