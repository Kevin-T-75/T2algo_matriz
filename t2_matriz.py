import random

def contar_fila(fila):

    if len(fila) == 1:

        if fila[0] % 5 == 0 or fila[0] % 7 == 0:
            return 1
        else:
            return 0

    mitad = len(fila) // 2

    izq = contar_fila(fila[:mitad])
    der = contar_fila(fila[mitad:])

    return izq + der


def contar_matriz(matriz):

    if len(matriz) == 1:
        return contar_fila(matriz[0])

    mitad = len(matriz) // 2

    sup = contar_matriz(matriz[:mitad])
    inf = contar_matriz(matriz[mitad:])

    return sup + inf


n = int(input("tamaño N de la matriz cuadrada: "))

matriz = []

for i in range(n):

    fila = []

    for j in range(n):
        fila.append(random.randint(99, 999))

    matriz.append(fila)

print("MATRIZ:")

for fila in matriz:
    print(fila)

cantidad = contar_matriz(matriz)

print("cantidad de números múltiplos de 5 o 7 :", cantidad)