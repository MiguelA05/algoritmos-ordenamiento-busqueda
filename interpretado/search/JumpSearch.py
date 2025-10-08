import math

def jump_search(arr, target):
    """
    Implementación del algoritmo de Búsqueda por Saltos (Jump Search).
    
    :param arr: Lista ordenada donde se realizará la búsqueda.
    :param target: Elemento que se desea buscar.
    :return: Índice del elemento si se encuentra, de lo contrario -1.
    """
    n = len(arr)
    step = int(math.sqrt(n))  # Tamaño del salto
    prev = 0

    # Saltar bloques hasta encontrar un rango que pueda contener el objetivo
    while prev < n and arr[min(step, n) - 1] < target:
        prev = step
        step += int(math.sqrt(n))
        if prev >= n:
            return -1  # El objetivo no está en el arreglo

    # Búsqueda lineal dentro del bloque identificado
    for i in range(prev, min(step, n)):
        if arr[i] == target:
            return i  # Retorna el índice del objetivo

    return -1  # Si no se encuentra el objetivo


# Ejemplo de uso
if __name__ == "__main__":
    # Arreglo ordenado
    arr = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21]
    target = 15

    # Llamada al algoritmo
    result = jump_search(arr, target)

    # Mostrar resultado
    if result != -1:
        print(f"El elemento {target} se encuentra en el índice {result}.")
    else:
        print(f"El elemento {target} no está en el arreglo.")
