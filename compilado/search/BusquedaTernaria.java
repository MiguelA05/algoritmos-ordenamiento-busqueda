package compilado.search;

public class BusquedaTernaria {

    // Método para realizar la búsqueda ternaria
    public static int busquedaTernaria(int[] arr, int izquierda, int derecha, int objetivo) {
        while (izquierda <= derecha) {
            // Dividimos el rango en tres partes
            int tercio1 = izquierda + (derecha - izquierda) / 3;
            int tercio2 = derecha - (derecha - izquierda) / 3;

            // Verificamos si el objetivo está en alguno de los tercios
            if (arr[tercio1] == objetivo) {
                return tercio1; // Encontrado en el primer tercio
            }
            if (arr[tercio2] == objetivo) {
                return tercio2; // Encontrado en el segundo tercio
            }

            // Reducimos el rango de búsqueda
            if (objetivo < arr[tercio1]) {
                // El objetivo está en el primer tercio
                derecha = tercio1 - 1;
            } else if (objetivo > arr[tercio2]) {
                // El objetivo está en el tercer tercio
                izquierda = tercio2 + 1;
            } else {
                // El objetivo está en el segundo tercio
                izquierda = tercio1 + 1;
                derecha = tercio2 - 1;
            }
        }

        // Si no se encuentra el objetivo
        return -1;
    }

    public static void main(String[] args) {
        // Ejemplo de uso
        int[] arreglo = {1, 3, 5, 7, 9, 11, 13, 15, 17, 19};
        int objetivo = 7;

        int resultado = busquedaTernaria(arreglo, 0, arreglo.length - 1, objetivo);

        if (resultado != -1) {
            System.out.println("Elemento encontrado en el índice: " + resultado);
        } else {
            System.out.println("Elemento no encontrado.");
        }
    }
}
