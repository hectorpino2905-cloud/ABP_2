# Sistema de Gestión de Periféricos

> ABP 3 · Gestión de productos por SKU, categoría y stock

---

## Descripción
Este proyecto consiste en un sistema de gestión para el inventario de productos de una bodega.
La bodega maneja periféricos (mouse, teclado, monitor y cascos), permitiendo administrar los productos por SKU, categoría y stock.

---

## Funcionalidades

### Validaciones
- **pedir_entero**: valida que el número sea entero.
- **pedir_texto**: valida que el texto no esté vacío y que efectivamente sea texto.
- **pedir_categoria**: valida que la categoría exista.

### Modificaciones
- **buscar_por_sku**: busca si el producto existe en los listados (se usa en modificar_productos y en eliminar_productos).
- **agregar_producto**: agrega nuevos productos (en el caso del SKU se hace de forma autoincremental).
- **eliminar_producto**: elimina producto exclusivamente por SKU, no utiliza nombre ni algún otro parámetro.
- **modificar_producto**: modifica parámetros de los productos existentes.

### Listados
- **listar_todos**: imprime todo lo que esté registrado.
- **listar_por_categoria**: imprime solo por la categoría escogida.
- **listar_por_stock**: imprime solo los productos dependiendo de un stock ingresado en la misma consulta.

---
## Estructura de datos

El sistema utiliza una **lista de diccionarios** para almacenar los productos del inventario.

Cada producto se representa en un diccionario, el cual contiene la información básica del producto.

Los campos utilizados son:
- `sku`: identificador único (int autoincremental).
- `marca`: marca del producto.
- `nombre`: nombre del producto.
- `categoria`: tipo de producto (mouse, teclado, monitor o cascos).
- `color`: color del producto.
- `stock`: cantidad disponible.

---
## Decision de datos

El sistema utiliza una **lista de diccionarios** por comodidas a la hora de diseñar siendo esta estructura sencilla de utilizar para modificar , eliminar y añadir nuevos productos 

en el caso de la categoria se utiliza simplemente una **tupla** por que requiero e uso de datos que no sean posibles de cambiar , estos son "inmutables" , y tan solo se ocupan para validar el ingreso de un nuevo producto

---
## Estructura del Proyecto
```

ABP_3/
├─ docs/
│  └─ datos_prueba.ODT   # evidencia / datos del proyecto
└─ src/
   ├─ main.py
   ├─ data/
   │  ├─ __init__.py
   │  └─ productos_base.py
   ├─ verificaciones/
   │  ├─ __init__.py
   │  └─ validar_datos.py
   ├─ modificaciones/
   │  ├─ __init__.py
   │  └─ modificar_productos.py
   └─ listados/
      ├─ __init__.py
      └─ listado_productos.py
      
```
## Cómo ejecutar el proyecto

1. Abrir una terminal y ubicarse en la carpeta raíz del proyecto:
    cd ABP_3 
    ejecutar el codigo 

2. en caso de usar python3 :
    python3 -m src.main en la terminal
