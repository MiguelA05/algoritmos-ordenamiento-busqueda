package compilado.search;

import java.util.Scanner;

public class BinarySearch {
    // Método para realizar la búsqueda binaria de forma iterativa
    public static int binarySearch(int[] array, int target) {
        int left = 0;
        int right = array.length - 1;

        while (left <= right) {
            int mid = left + (right - left) / 2; // Evita desbordamiento

            if (array[mid] == target) {
                return mid; // Elemento encontrado
            } else if (array[mid] < target) {
                left = mid + 1; // Buscar en la mitad derecha
            } else {
                right = mid - 1; // Buscar en la mitad izquierda
            }
        }

        return -1; // Elemento no encontrado
    }

    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);

        // Entrada del usuario
        System.out.println("Ingrese el tamaño del arreglo:");
        int n = scanner.nextInt();
        int[] array = new int[n];

        System.out.println("Ingrese los elementos del arreglo en orden ascendente:");
        for (int i = 0; i < n; i++) {
            array[i] = scanner.nextInt();
        }

        System.out.println("Ingrese el número que desea buscar:");
        int target = scanner.nextInt();

        // Llamada al método de búsqueda binaria
        int result = binarySearch(array, target);

        // Mostrar el resultado
        if (result != -1) {
            System.out.println("Elemento encontrado en el índice: " + result);
        } else {
            System.out.println("Elemento no encontrado en el arreglo.");
        }

        scanner.close();
    }
}
