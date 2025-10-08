package compilado.sort;

import java.util.Arrays;

public class MergeSort {

    // Método principal para Merge Sort
    public static void mergeSort(int[] array) {
        if (array.length < 2) {
            return; // Si el arreglo tiene menos de 2 elementos, ya está ordenado
        }

        // Dividir el arreglo en dos mitades
        int mid = array.length / 2;
        int[] left = Arrays.copyOfRange(array, 0, mid);
        int[] right = Arrays.copyOfRange(array, mid, array.length);

        // Ordenar recursivamente ambas mitades
        mergeSort(left);
        mergeSort(right);

        // Combinar las dos mitades ordenadas
        merge(array, left, right);
    }

    // Método para combinar dos subarreglos ordenados
    private static void merge(int[] array, int[] left, int[] right) {
        int i = 0, j = 0, k = 0;

        // Combinar elementos de left y right en el arreglo original
        while (i < left.length && j < right.length) {
            if (left[i] <= right[j]) {
                array[k++] = left[i++];
            } else {
                array[k++] = right[j++];
            }
        }

        // Copiar los elementos restantes de left (si los hay)
        while (i < left.length) {
            array[k++] = left[i++];
        }

        // Copiar los elementos restantes de right (si los hay)
        while (j < right.length) {
            array[k++] = right[j++];
        }
    }

    // Método principal para probar el algoritmo
    public static void main(String[] args) {
        int[] array = {38, 27, 43, 3, 9, 82, 10};

        System.out.println("Arreglo original: " + Arrays.toString(array));
        mergeSort(array);
        System.out.println("Arreglo ordenado: " + Arrays.toString(array));
    }
}
