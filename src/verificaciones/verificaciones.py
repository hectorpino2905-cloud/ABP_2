categorias = ("mouse", "teclado", "monitor", "cascos")

def pedir_entero(mensaje, minimo=None, maximo=None):
    while True:
        valor = input(mensaje).strip()
        if not valor.isdigit():
            print("Debe ingresar un número entero (0 o mayor).")
            continue
        n = int(valor)
        if minimo is not None and n < minimo:
            print(f"Opción inválida. Debe estar entre {minimo} y {maximo}.")
            continue
        if maximo is not None and n > maximo:
            print(f"Opción inválida. Debe estar entre {minimo} y {maximo}.")
            continue
        return n

def pedir_texto(mensaje):
    while True:
        texto = input(mensaje).strip()
        if texto != "":
            return texto
        print("El texto no puede estar vacío.")

def pedir_categoria(mensaje):
    while True:
        categoria = input(mensaje).strip().lower()
        if categoria in categorias:
            return categoria
        print("Categoría inválida.\nOpciones válidas: mouse, teclado, monitor, cascos")