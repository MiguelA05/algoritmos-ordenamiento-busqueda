package compilado.sort;

import java.util.Arrays;

public class HeapSort {

    // Método principal para ordenar un arreglo usando Heap Sort
    public static void heapSort(int[] array) {
        int n = array.length;

        // Construir el heap máximo
        for (int i = n / 2 - 1; i >= 0; i--) {
            heapify(array, n, i);
        }

        // Extraer elementos del heap uno por uno
        for (int i = n - 1; i > 0; i--) {
            // Mover la raíz actual (máximo) al final
            swap(array, 0, i);

            // Llamar a heapify en el heap reducido
            heapify(array, i, 0);
        }
    }

    // Método para reorganizar un subárbol en forma de heap
    private static void heapify(int[] array, int n, int i) {
        int largest = i; // Inicializar el nodo raíz como el más grande
        int left = 2 * i + 1; // Hijo izquierdo
        int right = 2 * i + 2; // Hijo derecho

        // Si el hijo izquierdo es mayor que la raíz
        if (left < n && array[left] > array[largest]) {
            largest = left;
        }

        // Si el hijo derecho es mayor que el más grande hasta ahora
        if (right < n && array[right] > array[largest]) {
            largest = right;
        }

        // Si el más grande no es la raíz
        if (largest != i) {
            swap(array, i, largest);

            // Recursivamente heapify el subárbol afectado
            heapify(array, n, largest);
        }
    }

    // Método para intercambiar dos elementos en el arreglo
    private static void swap(int[] array, int i, int j) {
        int temp = array[i];
        array[i] = array[j];
        array[j] = temp;
    }

    // Método principal para probar el algoritmo
    public static void main(String[] args) {
        int[] array = {12, 11, 13, 5, 6, 7};

        System.out.println("Arreglo original: " + Arrays.toString(array));

        heapSort(array);

        System.out.println("Arreglo ordenado: " + Arrays.toString(array));
    }
}
