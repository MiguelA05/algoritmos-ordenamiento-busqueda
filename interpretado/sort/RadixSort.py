def counting_sort(arr, exp):
    """
    Función auxiliar para realizar Counting Sort basado en un dígito específico (exp).
    """
    n = len(arr)
    output = [0] * n  # Array de salida
    count = [0] * 10  # Contador para dígitos (0-9)

    # Contar la frecuencia de cada dígito en la posición actual (exp)
    for i in range(n):
        index = (arr[i] // exp) % 10
        count[index] += 1

    # Actualizar count[i] para que contenga la posición real de este dígito en output[]
    for i in range(1, 10):
        count[i] += count[i - 1]

    # Construir el array de salida
    i = n - 1
    while i >= 0:
        index = (arr[i] // exp) % 10
        output[count[index] - 1] = arr[i]
        count[index] -= 1
        i -= 1

    # Copiar los elementos ordenados al array original
    for i in range(n):
        arr[i] = output[i]


def radix_sort(arr):
    """
    Implementación del algoritmo Radix Sort.
    """
    if not arr:
        return  # Manejo de lista vacía

    # Encontrar el número máximo para determinar el número de dígitos
    max_num = max(arr)

    # Aplicar Counting Sort para cada dígito (posición de unidades, decenas, centenas, etc.)
    exp = 1  # exp representa 10^0, 10^1, 10^2, ...
    while max_num // exp > 0:
        counting_sort(arr, exp)
        exp *= 10


# Ejemplo de uso
if __name__ == "__main__":
    # Lista de entrada
    arr = [170, 45, 75, 90, 802, 24, 2, 66]

    print("Lista original:", arr)
    radix_sort(arr)
    print("Lista ordenada:", arr)
