package compilado.sort;

import java.util.Arrays;

public class DualPivotQuickSort {

    // Método principal para ordenar un arreglo
    public static void dualPivotQuickSort(int[] arr, int low, int high) {
        if (low < high) {
            // Encuentra los dos pivotes y particiona el arreglo
            int[] pivots = partition(arr, low, high);
            int pivot1 = pivots[0];
            int pivot2 = pivots[1];

            // Ordena recursivamente las tres particiones
            dualPivotQuickSort(arr, low, pivot1 - 1);   // Izquierda del primer pivote
            dualPivotQuickSort(arr, pivot1 + 1, pivot2 - 1); // Entre los dos pivotes
            dualPivotQuickSort(arr, pivot2 + 1, high);  // Derecha del segundo pivote
        }
    }

    // Método para particionar el arreglo usando dos pivotes
    private static int[] partition(int[] arr, int low, int high) {
        // Asegurarse de que el primer pivote sea menor o igual al segundo
        if (arr[low] > arr[high]) {
            swap(arr, low, high);
        }

        int pivot1 = arr[low];
        int pivot2 = arr[high];

        int i = low + 1;
        int lt = low + 1; // Menores que pivot1
        int gt = high - 1; // Mayores que pivot2

        while (i <= gt) {
            if (arr[i] < pivot1) {
                swap(arr, i++, lt++);
            } else if (arr[i] > pivot2) {
                swap(arr, i, gt--);
            } else {
                i++;
            }
        }

        // Coloca los pivotes en sus posiciones correctas
        swap(arr, low, --lt);
        swap(arr, high, ++gt);

        // Retorna las posiciones de los pivotes
        return new int[]{lt, gt};
    }

    // Método para intercambiar dos elementos en el arreglo
    private static void swap(int[] arr, int i, int j) {
        int temp = arr[i];
        arr[i] = arr[j];
        arr[j] = temp;
    }

    // Método principal para probar el algoritmo
    public static void main(String[] args) {
        int[] arr = {24, 8, 42, 75, 29, 77, 38, 57};
        System.out.println("Arreglo original: " + Arrays.toString(arr));

        dualPivotQuickSort(arr, 0, arr.length - 1);
        System.out.println("Arreglo ordenado: " + Arrays.toString(arr));
    }
}
