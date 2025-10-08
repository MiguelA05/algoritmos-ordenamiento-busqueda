package compilado.utils;

import java.io.BufferedReader;
import java.io.FileReader;
import java.io.IOException;

public class LeerAleatorios {

    /**
     * Lee el archivo datos_10000.txt y retorna un arreglo de 10,000 enteros
     * @return arreglo de enteros con los datos del archivo
     * @throws IOException si ocurre un error al leer el archivo
     */
    public static int[] leerDatos10000() throws IOException {
        String rutaArchivo = "datasets/datos_10000.txt";
        int[] datos = new int[10000];
        
        try (BufferedReader reader = new BufferedReader(new FileReader(rutaArchivo))) {
            for (int i = 0; i < 10000; i++) {
                String linea = reader.readLine();
                if (linea != null && !linea.trim().isEmpty()) {
                    datos[i] = Integer.parseInt(linea.trim());
                } else {
                    throw new IOException("El archivo no contiene suficientes datos válidos");
                }
            }
        }
        
        return datos;
    }

    /**
     * Lee el archivo datos_100000.txt y retorna un arreglo de 100,000 enteros
     * @return arreglo de enteros con los datos del archivo
     * @throws IOException si ocurre un error al leer el archivo
     */
    public static int[] leerDatos100000() throws IOException {
        String rutaArchivo = "datasets/datos_100000.txt";
        int[] datos = new int[100000];
        
        try (BufferedReader reader = new BufferedReader(new FileReader(rutaArchivo))) {
            for (int i = 0; i < 100000; i++) {
                String linea = reader.readLine();
                if (linea != null && !linea.trim().isEmpty()) {
                    datos[i] = Integer.parseInt(linea.trim());
                } else {
                    throw new IOException("El archivo no contiene suficientes datos válidos");
                }
            }
        }
        
        return datos;
    }

    /**
     * Lee el archivo datos_1000000.txt y retorna un arreglo de 1,000,000 enteros
     * @return arreglo de enteros con los datos del archivo
     * @throws IOException si ocurre un error al leer el archivo
     */
    public static int[] leerDatos1000000() throws IOException {
        String rutaArchivo = "datasets/datos_1000000.txt";
        int[] datos = new int[1000000];
        
        try (BufferedReader reader = new BufferedReader(new FileReader(rutaArchivo))) {
            for (int i = 0; i < 1000000; i++) {
                String linea = reader.readLine();
                if (linea != null && !linea.trim().isEmpty()) {
                    datos[i] = Integer.parseInt(linea.trim());
                } else {
                    throw new IOException("El archivo no contiene suficientes datos válidos");
                }
            }
        }
        
        return datos;
    }

    /**
     * Método main para probar la funcionalidad de la clase
     */
    public static void main(String[] args) {
        try {
            // Probar lectura de datos_10000.txt
            System.out.println("Leyendo datos_10000.txt...");
            int[] datos10k = leerDatos10000();
            System.out.println("✓ Leídos " + datos10k.length + " números");
            System.out.println("Primer número: " + datos10k[0] + ", Último número: " + datos10k[datos10k.length - 1]);
            
            // Probar lectura de datos_100000.txt
            System.out.println("\nLeyendo datos_100000.txt...");
            int[] datos100k = leerDatos100000();
            System.out.println("✓ Leídos " + datos100k.length + " números");
            System.out.println("Primer número: " + datos100k[0] + ", Último número: " + datos100k[datos100k.length - 1]);
            
            // Probar lectura de datos_1000000.txt
            System.out.println("\nLeyendo datos_1000000.txt...");
            int[] datos1M = leerDatos1000000();
            System.out.println("✓ Leídos " + datos1M.length + " números");
            System.out.println("Primer número: " + datos1M[0] + ", Último número: " + datos1M[datos1M.length - 1]);
            
        } catch (IOException e) {
            System.err.println("Error al leer los archivos: " + e.getMessage());
            System.err.println("Asegúrate de que los archivos existen en la carpeta datasets/");
        }
    }

}
