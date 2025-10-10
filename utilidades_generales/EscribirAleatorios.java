package utilidades_generales;

import java.io.BufferedWriter;
import java.io.FileWriter;
import java.io.IOException;
import java.util.Random;

public class EscribirAleatorios {
    
    private static final Random random = new Random();
    
    /**
     * Genera un número aleatorio de exactamente 8 dígitos
     * @return un número entero entre 10,000,000 y 99,999,999
     */
    public static int generarNumeroAleatorio8Digitos() {
        // Rango: de 10.000.000 a 99.999.999 (ambos inclusive)
        int min = 10000000;
        int max = 99999999;

        return random.nextInt(max - min + 1) + min;
    }
    
    /**
     * Escribe 10,000 números aleatorios de 8 dígitos al archivo datos_10000.txt
     * Los números se escriben uno por línea, sin línea vacía al final
     * @throws IOException si ocurre un error al escribir en el archivo
     */
    public static void escribirNumerosAleatorios10000() throws IOException {
        String rutaArchivo = "datasets/datos_10000.txt";
        
        try (BufferedWriter writer = new BufferedWriter(new FileWriter(rutaArchivo))) {
            for (int i = 0; i < 10000; i++) {
                int numeroAleatorio = generarNumeroAleatorio8Digitos();
                writer.write(String.valueOf(numeroAleatorio));
                
                // Solo agregar nueva línea si no es el último elemento
                if (i < 9999) {
                    writer.newLine();
                }
            }
            System.out.println("Se han escrito 10.000 números aleatorios en " + rutaArchivo);
        }
    }
    

    /**
     * Escribe 100,000 números aleatorios de 8 dígitos al archivo datos_100000.txt
     * Los números se escriben uno por línea, sin línea vacía al final
     * @throws IOException si ocurre un error al escribir en el archivo
     */
    public static void escribirNumerosAleatorios100000() throws IOException {
        String rutaArchivo = "datasets/datos_100000.txt";
        
        try (BufferedWriter writer = new BufferedWriter(new FileWriter(rutaArchivo))) {
            for (int i = 0; i < 100000; i++) {
                int numeroAleatorio = generarNumeroAleatorio8Digitos();
                writer.write(String.valueOf(numeroAleatorio));
                
                // Solo agregar nueva línea si no es el último elemento
                if (i < 99999) {
                    writer.newLine();
                }
            }
            System.out.println("Se han escrito 100.000 números aleatorios en " + rutaArchivo);
        }
    }

    /**
     * Escribe 1,000,000 números aleatorios de 8 dígitos al archivo datos_1000000.txt
     * Los números se escriben uno por línea, sin línea vacía al final
     * @throws IOException si ocurre un error al escribir en el archivo
     */
    public static void escribirNumerosAleatorios1000000() throws IOException {
        String rutaArchivo = "datasets/datos_1000000.txt";
        
        try (BufferedWriter writer = new BufferedWriter(new FileWriter(rutaArchivo))) {
            for (int i = 0; i < 1000000; i++) {
                int numeroAleatorio = generarNumeroAleatorio8Digitos();
                writer.write(String.valueOf(numeroAleatorio));
                
                // Solo agregar nueva línea si no es el último elemento
                if (i < 999999) {
                    writer.newLine();
                }
            }
            System.out.println("Se han escrito 1.000.000 números aleatorios en " + rutaArchivo);
        }
    }
    /**
     * Método main para probar la funcionalidad de la clase
     */
    public static void main(String[] args) {
        try {
            escribirNumerosAleatorios10000();
            escribirNumerosAleatorios100000();
            escribirNumerosAleatorios1000000();
            System.out.println("Archivo generado exitosamente.");
        } catch (IOException e) {
            System.err.println("Error al escribir el archivo: " + e.getMessage());
        }
    }
    
}
