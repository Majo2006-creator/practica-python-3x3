# Programa 2: Ordenación de Arreglo Multidimensional

def bubble_sort(lista):
    n = len(lista)
    for i in range(n):
        for j in range(0, n - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
    return lista


def ordenar_fila(matriz, fila):
    if fila < 0 or fila >= len(matriz):
        print("Fila inválida")
        return matriz
    # Ordenar la fila seleccionada
    matriz[fila] = bubble_sort(matriz[fila])
    return matriz


# Matriz de ejemplo
matriz = [
    [10, 5, 3],
    [8, 15, 2],
    [7, 1, 12]
]

print("🔹 Matriz original:")
for fila in matriz:
    print(fila)

fila_a_ordenar = 1  # Ejemplo: ordenamos la segunda fila (índice 1)

matriz_ordenada = ordenar_fila(matriz, fila_a_ordenar)

print("\n🔹 Matriz con la fila ordenada:")
for fila in matriz_ordenada:
    print(fila)
