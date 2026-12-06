# Matriz con los datos del inventario
inventario = [
    ["A001", "Teclado", 8, 15],
    ["A002", "Mouse", 20, 10],
    ["A003", "Monitor", 4, 8],
    ["A004", "Cable USB", 30, 20],
    ["A005", "Audifonos", 6, 12]
]

# Funcion para calcular la cantidad que se debe pedir
def calcular_reabastecimiento(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad


# Mostrar los resultados
print("CONTROL DE INVENTARIO")
print("------------------------------")

for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_reabastecimiento(
        stock_actual, stock_minimo
    )

    print("Codigo:", codigo)
    print("Articulo:", nombre)
    print("Cantidad a pedir:", cantidad_pedir)
    print("------------------------------")
