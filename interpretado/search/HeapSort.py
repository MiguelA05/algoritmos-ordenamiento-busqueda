def heapify(arr, n, i):
    """
    Función para mantener la propiedad de un heap máximo.
    :param arr: Lista a ordenar.
    :param n: Tamaño del heap.
    :param i: Índice del nodo actual.
    """
    largest = i  # Inicializamos el nodo raíz como el más grande
    left = 2 * i + 1  # Hijo izquierdo
    right = 2 * i + 2  # Hijo derecho

    # Verificamos si el hijo izquierdo es mayor que la raíz
    if left < n and arr[left] > arr[largest]:
        largest = left

    # Verificamos si el hijo derecho es mayor que el más grande hasta ahora
    if right < n and arr[right] > arr[largest]:
        largest = right

    # Si el nodo raíz no es el más grande, intercambiamos y continuamos heapificando
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]  # Intercambio
        heapify(arr, n, largest)  # Heapificar el subárbol afectado


def heap_sort(arr):
    """
    Función principal para realizar el ordenamiento Heap Sort.
    :param arr: Lista a ordenar.
    """
    n = len(arr)

    # Construimos un heap máximo
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    # Extraemos los elementos del heap uno por uno
    for i in range(n - 1, 0, -1):
        arr[i], arr[0] = arr[0], arr[i]  # Mover la raíz al final
        heapify(arr, i, 0)  # Reducir el heap y heapificar


# Ejemplo de uso
if __name__ == "__main__":
    # Lista de ejemplo
    arr = [12, 11, 13, 5, 6, 7]
    print("Lista original:", arr)

    # Ordenar la lista
    heap_sort(arr)
    print("Lista ordenada:", arr)
