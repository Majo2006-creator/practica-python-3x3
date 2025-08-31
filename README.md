# practica-python-3x3
Agregar programas de búsqueda y ordenación en matrices 3x3
# Programa 1: Búsqueda en Arreglo Multidimensional

def buscar_valor(matriz, valor):
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            if matriz[i][j] == valor:
                return (i, j)  # Retorna la posición (fila, columna)
    return None


# Matriz de ejemplo 3x3
matriz = [
    [5, 8, 12],
    [7, 3, 9],
    [14, 6, 1]
]

# Valor a buscar
valor_buscado = 9

print("Matriz:")
for fila in matriz:
    print(fila)

resultado = buscar_valor(matriz, valor_buscado)

if resultado:
    print(f"\n✅ El valor {valor_buscado} se encontró en la posición fila {resultado[0]}, columna {resultado[1]}")
else:
    print(f"\n❌ El valor {valor_buscado} no se encontró en la matriz.")
