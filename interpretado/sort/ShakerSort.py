def shaker_sort(arr):
    """
    Implementación del algoritmo Shaker Sort.
    Ordena una lista en orden ascendente.
    
    :param arr: Lista de elementos a ordenar.
    :return: Lista ordenada.
    """
    n = len(arr)
    swapped = True
    start = 0
    end = n - 1

    while swapped:
        swapped = False

        # Recorrido de izquierda a derecha
        for i in range(start, end):
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swapped = True

        # Si no hubo intercambios, la lista ya está ordenada
        if not swapped:
            break

        # Reducir el rango del recorrido
        end -= 1
        swapped = False

        # Recorrido de derecha a izquierda
        for i in range(end, start, -1):
            if arr[i] < arr[i - 1]:
                arr[i], arr[i - 1] = arr[i - 1], arr[i]
                swapped = True

        # Incrementar el inicio del rango
        start += 1

    return arr


# Ejemplo de uso
if __name__ == "__main__":
    # Lista de ejemplo
    lista = [5, 3, 8, 6, 2, 7, 4, 1]
    print("Lista original:", lista)

    # Ordenar la lista
    lista_ordenada = shaker_sort(lista)
    print("Lista ordenada:", lista_ordenada)
