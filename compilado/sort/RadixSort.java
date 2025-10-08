package compilado.sort;

import java.util.Arrays;

public class RadixSort {

    // Función principal para realizar Radix Sort
    public static void radixSort(int[] arr) {
        // Encontrar el número máximo para determinar el número de dígitos
        int max = getMax(arr);

        // Realizar Counting Sort para cada dígito
        // Se pasa el lugar actual (1, 10, 100, ...) como parámetro
        for (int place = 1; max / place > 0; place *= 10) {
            countingSort(arr, place);
        }
    }

    // Función para encontrar el número máximo en el arreglo
    private static int getMax(int[] arr) {
        int max = arr[0];
        for (int num : arr) {
            if (num > max) {
                max = num;
            }
        }
        return max;
    }

    // Counting Sort adaptado para Radix Sort
    private static void countingSort(int[] arr, int place) {
        int n = arr.length;
        int[] output = new int[n]; // Arreglo de salida
        int[] count = new int[10]; // Contador para dígitos (0-9)

        // Contar las ocurrencias de cada dígito en el lugar actual
        for (int i = 0; i < n; i++) {
            int digit = (arr[i] / place) % 10;
            count[digit]++;
        }

        // Actualizar count[i] para contener las posiciones reales en output[]
        for (int i = 1; i < 10; i++) {
            count[i] += count[i - 1];
        }

        // Construir el arreglo de salida
        for (int i = n - 1; i >= 0; i--) {
            int digit = (arr[i] / place) % 10;
            output[count[digit] - 1] = arr[i];
            count[digit]--;
        }

        // Copiar el arreglo de salida al arreglo original
        System.arraycopy(output, 0, arr, 0, n);
    }

    // Método principal para probar el algoritmo
    public static void main(String[] args) {
        int[] arr = {170, 45, 75, 90, 802, 24, 2, 66};

        System.out.println("Arreglo original: " + Arrays.toString(arr));
        radixSort(arr);
        System.out.println("Arreglo ordenado: " + Arrays.toString(arr));
    }
}
