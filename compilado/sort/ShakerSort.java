package compilado.sort;

import java.util.Arrays;

public class ShakerSort {

    // Método para realizar el Shaker Sort
    public static void shakerSort(int[] array) {
        if (array == null || array.length <= 1) {
            return; // No es necesario ordenar si el arreglo es nulo o tiene un solo elemento
        }

        int left = 0; // Límite izquierdo
        int right = array.length - 1; // Límite derecho
        boolean swapped;

        do {
            swapped = false;

            // Pasada de izquierda a derecha
            for (int i = left; i < right; i++) {
                if (array[i] > array[i + 1]) {
                    // Intercambiar elementos si están en el orden incorrecto
                    int temp = array[i];
                    array[i] = array[i + 1];
                    array[i + 1] = temp;
                    swapped = true;
                }
            }
            right--; // Reducir el límite derecho

            // Pasada de derecha a izquierda
            for (int i = right; i > left; i--) {
                if (array[i] < array[i - 1]) {
                    // Intercambiar elementos si están en el orden incorrecto
                    int temp = array[i];
                    array[i] = array[i - 1];
                    array[i - 1] = temp;
                    swapped = true;
                }
            }
            left++; // Incrementar el límite izquierdo

        } while (swapped); // Repetir mientras haya intercambios
    }

    public static void main(String[] args) {
        // Ejemplo de uso
        int[] array = {5, 3, 8, 6, 2, 7, 4, 1};

        System.out.println("Arreglo original: " + Arrays.toString(array));
        shakerSort(array);
        System.out.println("Arreglo ordenado: " + Arrays.toString(array));
    }
}
