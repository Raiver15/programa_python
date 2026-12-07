

# Matriz:
inventario = [
    ["A001", "Teclado",   5, 10],
    ["A002", "Mouse",    20, 15],
    ["A003", "Monitor",   3,  8],
    ["A004", "USB 16GB", 50, 30],
    ["A005", "Impresora", 2,  4],
]

def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0

def generar_informe(matriz):
    print("INFORME DE REABASTECIMIENTO")
    print("-" * 45)
    for fila in matriz:
        codigo, nombre, stock_actual, stock_minimo = fila
        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"{nombre}: solicitar {cantidad} unidades")

# Programa principal
if __name__ == "__main__":
    generar_informe(inventario)