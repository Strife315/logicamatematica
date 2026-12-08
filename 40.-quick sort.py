def quicksort_conceptual(lista: list[int]) -> list[int]:
    # Caso base: una lista de 0 o 1 elementos ya está ordenada
    if len(lista) <= 1:
        return lista

    # Elegimos el elemento central como pivote
    pivote = lista[len(lista) // 2]

    # Particionamos en tres sublistas
    menores = [x for x in lista if x < pivote]
    iguales = [x for x in lista if x == pivote]
    mayores = [x for x in lista if x > pivote]

    # Ordenamos recursivamente los extremos y concatenamos
    return quicksort_conceptual(menores) + iguales + quicksort_conceptual(mayores)