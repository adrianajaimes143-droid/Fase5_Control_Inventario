# Programa para el control de inventario

# Matriz con los datos de los productos
inventario = [
    ["A01", "Arroz", 5, 10],
    ["A02", "Azucar", 15, 10],
    ["A03", "Aceite", 3, 8],
    ["A04", "Leche", 6, 12],
    ["A05", "Cafe", 10, 10]
]

# Funcion para calcular las unidades que se deben pedir
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Mostrar los resultados
print("CONTROL DE INVENTARIO")
print("----------------------")

for producto in inventario:
    codigo = producto[0]
    nombre = producto[1]
    stock_actual = producto[2]
    stock_minimo = producto[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    print("Producto:", nombre)
    print("Codigo:", codigo)
    print("Unidades que se deben pedir:", cantidad_pedir)
    print("----------------------")
