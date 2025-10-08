def merge_sort(arr):
    """
    Implementación del algoritmo Merge Sort para ordenar una lista.
    :param arr: Lista de elementos a ordenar.
    :return: Lista ordenada.
    """
    # Caso base: si la lista tiene 1 o 0 elementos, ya está ordenada
    if len(arr) <= 1:
        return arr

    # Dividir la lista en dos mitades
    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]

    # Llamadas recursivas para ordenar ambas mitades
    left_sorted = merge_sort(left_half)
    right_sorted = merge_sort(right_half)

    # Combinar las dos mitades ordenadas
    return merge(left_sorted, right_sorted)


def merge(left, right):
    """
    Combina dos listas ordenadas en una sola lista ordenada.
    :param left: Lista izquierda ordenada.
    :param right: Lista derecha ordenada.
    :return: Lista combinada y ordenada.
    """
    sorted_list = []
    i = j = 0

    # Comparar elementos de ambas listas y añadir el menor a la lista ordenada
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            sorted_list.append(left[i])
            i += 1
        else:
            sorted_list.append(right[j])
            j += 1

    # Añadir los elementos restantes de la lista izquierda (si los hay)
    while i < len(left):
        sorted_list.append(left[i])
        i += 1

    # Añadir los elementos restantes de la lista derecha (si los hay)
    while j < len(right):
        sorted_list.append(right[j])
        j += 1

    return sorted_list


# Ejemplo de uso
if __name__ == "__main__":
    # Lista de ejemplo
    lista = [38, 27, 43, 3, 9, 82, 10]
    print("Lista original:", lista)

    # Ordenar la lista usando Merge Sort
    lista_ordenada = merge_sort(lista)
    print("Lista ordenada:", lista_ordenada)
