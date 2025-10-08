def dual_pivot_quicksort(arr, low, high):
    """
    Implementación del algoritmo Dual-Pivot QuickSort.
    Ordena el arreglo `arr` en el rango [low, high].
    """
    if low < high:
        # Particionar el arreglo usando dos pivotes
        pivot1, pivot2 = partition(arr, low, high)

        # Ordenar recursivamente las tres subpartes
        dual_pivot_quicksort(arr, low, pivot1 - 1)  # Parte izquierda
        dual_pivot_quicksort(arr, pivot1 + 1, pivot2 - 1)  # Parte central
        dual_pivot_quicksort(arr, pivot2 + 1, high)  # Parte derecha


def partition(arr, low, high):
    """
    Particiona el arreglo en tres partes usando dos pivotes.
    Devuelve las posiciones de los dos pivotes.
    """
    # Asegurarse de que el primer pivote sea menor o igual al segundo
    if arr[low] > arr[high]:
        arr[low], arr[high] = arr[high], arr[low]

    pivot1 = arr[low]
    pivot2 = arr[high]

    # Inicializar punteros
    i = low + 1
    j = low + 1
    k = high - 1

    while j <= k:
        if arr[j] < pivot1:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1
        elif arr[j] > pivot2:
            while arr[k] > pivot2 and j < k:
                k -= 1
            arr[j], arr[k] = arr[k], arr[j]
            k -= 1
            if arr[j] < pivot1:
                arr[i], arr[j] = arr[j], arr[i]
                i += 1
        j += 1

    # Colocar los pivotes en sus posiciones finales
    i -= 1
    k += 1
    arr[low], arr[i] = arr[i], arr[low]
    arr[high], arr[k] = arr[k], arr[high]

    return i, k


# Ejemplo de uso
if __name__ == "__main__":
    arr = [24, 8, 42, 75, 29, 77, 38, 57]
    print("Arreglo original:", arr)
    dual_pivot_quicksort(arr, 0, len(arr) - 1)
    print("Arreglo ordenado:", arr)
