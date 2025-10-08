def busqueda_ternaria(arr, objetivo):
    """
    Realiza una búsqueda ternaria en una lista ordenada.
    
    Parámetros:
    - arr: Lista ordenada donde buscar.
    - objetivo: Elemento a buscar.
    
    Retorna:
    - Índice del elemento si se encuentra, o -1 si no está presente.
    """
    izquierda, derecha = 0, len(arr) - 1

    while izquierda <= derecha:
        # Dividir el rango en tres partes
        tercio1 = izquierda + (derecha - izquierda) // 3
        tercio2 = derecha - (derecha - izquierda) // 3

        # Verificar si el objetivo está en uno de los tercios
        if arr[tercio1] == objetivo:
            return tercio1
        if arr[tercio2] == objetivo:
            return tercio2

        # Reducir el rango de búsqueda
        if objetivo < arr[tercio1]:
            derecha = tercio1 - 1  # Buscar en el primer tercio
        elif objetivo > arr[tercio2]:
            izquierda = tercio2 + 1  # Buscar en el tercer tercio
        else:
            izquierda = tercio1 + 1  # Buscar en el segundo tercio
            derecha = tercio2 - 1

    return -1  # Si no se encuentra el objetivo


# Ejemplo de uso
if __name__ == "__main__":
    # Lista ordenada
    lista = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
    objetivo = 7

    # Llamar a la función
    resultado = busqueda_ternaria(lista, objetivo)

    # Mostrar el resultado
    if resultado != -1:
        print(f"El elemento {objetivo} se encuentra en el índice {resultado}.")
    else:
        print(f"El elemento {objetivo} no está en la lista.")
