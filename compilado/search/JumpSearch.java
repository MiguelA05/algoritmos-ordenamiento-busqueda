package compilado.search;

import java.util.Scanner;

public class JumpSearch {

    // Método para realizar la búsqueda por saltos
    public static int jumpSearch(int[] arr, int target) {
        int n = arr.length;

        // Determinar el tamaño del bloque (raíz cuadrada del tamaño del arreglo)
        int step = (int) Math.sqrt(n);
        int prev = 0;

        // Saltar bloques hasta encontrar un rango que pueda contener el objetivo
        while (arr[Math.min(step, n) - 1] < target) {
            prev = step;
            step += (int) Math.sqrt(n);
            if (prev >= n) {
                return -1; // El objetivo no está en el arreglo
            }
        }

        // Realizar búsqueda lineal dentro del bloque
        while (arr[prev] < target) {
            prev++;
            if (prev == Math.min(step, n)) {
                return -1; // El objetivo no está en el arreglo
            }
        }

        // Verificar si el elemento encontrado es el objetivo
        if (arr[prev] == target) {
            return prev;
        }

        return -1; // El objetivo no está en el arreglo
    }

    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);

        // Solicitar al usuario el tamaño del arreglo
        System.out.print("Ingrese el tamaño del arreglo: ");
        int size = scanner.nextInt();

        // Validar el tamaño del arreglo
        if (size <= 0) {
            System.out.println("El tamaño del arreglo debe ser mayor que 0.");
            return;
        }

        int[] arr = new int[size];

        // Solicitar al usuario los elementos del arreglo (ordenados)
        System.out.println("Ingrese los elementos del arreglo (ordenados): ");
        for (int i = 0; i < size; i++) {
            arr[i] = scanner.nextInt();
        }

        // Solicitar el elemento a buscar
        System.out.print("Ingrese el elemento a buscar: ");
        int target = scanner.nextInt();

        // Realizar la búsqueda
        int result = jumpSearch(arr, target);

        // Mostrar el resultado
        if (result != -1) {
            System.out.println("Elemento encontrado en el índice: " + result);
        } else {
            System.out.println("Elemento no encontrado en el arreglo.");
        }

        scanner.close();
    }
}
