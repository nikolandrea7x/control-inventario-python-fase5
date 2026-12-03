
# PROGRAMA DE CONTROL DE INVENTARIO

# Matriz con los datos de los articulos
inventario = [
    ["A001", "Teclado", 5, 10],
    ["A002", "Mouse", 15, 10],
    ["A003", "Monitor", 3, 8],
    ["A004", "Audifonos", 4, 12],
    ["A005", "Webcam", 10, 10]
]


# Funcion para calcular las unidades necesarias
def calcular_reabastecimiento(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0

    return cantidad_pedir


# Mostrar el informe de inventario
print("========================================")
print("       INFORME DE INVENTARIO")
print("========================================")

for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_reabastecimiento(
        stock_actual, stock_minimo
    )

    print(f"Articulo: {nombre}")
    print(f"Codigo: {codigo}")
    print(f"Unidades a solicitar: {cantidad}")
    print("----------------------------------------")

print("Proceso finalizado.")
