def binary_search(arr, target):
    """
    Implementación iterativa de la búsqueda binaria.
    
    Parámetros:
    - arr: Lista ordenada de elementos.
    - target: Elemento que se desea buscar.
    
    Retorna:
    - Índice del elemento si se encuentra.
    - -1 si el elemento no está en la lista.
    """
    # Definir los límites iniciales
    left, right = 0, len(arr) - 1

    while left <= right:
        # Calcular el punto medio
        mid = left + (right - left) // 2

        # Verificar si el elemento está en el medio
        if arr[mid] == target:
            return mid
        # Si el elemento está en la mitad izquierda
        elif arr[mid] > target:
            right = mid - 1
        # Si el elemento está en la mitad derecha
        else:
            left = mid + 1

    # Si no se encuentra el elemento
    return -1


# Ejemplo de uso
if __name__ == "__main__":
    # Lista ordenada
    sorted_list = [1, 3, 5, 7, 9, 11, 13, 15]
    target = 7

    # Llamar a la función de búsqueda binaria
    result = binary_search(sorted_list, target)

    # Mostrar el resultado
    if result != -1:
        print(f"Elemento encontrado en el índice: {result}")
    else:
        print("Elemento no encontrado en la lista.")
