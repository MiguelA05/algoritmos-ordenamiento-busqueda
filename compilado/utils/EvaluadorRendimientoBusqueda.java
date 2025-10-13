package compilado.utils;

import compilado.search.BinarySearch;
import compilado.search.BusquedaTernaria;
import compilado.search.JumpSearch;
import compilado.sort.HeapSort;
import java.io.BufferedWriter;
import java.io.FileWriter;
import java.io.IOException;
import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;

public class EvaluadorRendimientoBusqueda {

    private static double[] resultadosBusquedaBinaria = new double[3];
    private static double[] resultadosBusquedaTernaria = new double[3];
    private static double[] resultadosBusquedaSaltos = new double[3];
    
    /**
     * Mide el tiempo de ejecución de un algoritmo de ordenamiento
     * @param datos arreglo de datos a ordenar
     * @param algoritmo nombre del algoritmo para identificación
     * @return tiempo de ejecución en milisegundos
     */
    public static double medirTiempo(int[] datos, String algoritmo,int datoBuscar) {
        // Crear una copia del arreglo para no modificar el original
        
        // Iniciar medición de tiempo
        long tiempoInicio = System.nanoTime();
        algoritmo=algoritmo.toLowerCase();
        // Ejecutar el algoritmo correspondiente
        switch (algoritmo) {
            case "binarysearch":
                BinarySearch.binarySearch(datos, datoBuscar);
                break;
            case "busquedaternaria":
                    BusquedaTernaria.busquedaTernaria(datos, 0, datos.length - 1, datoBuscar);
                break;
            case "jumpsearch":
                JumpSearch.jumpSearch(datos, datoBuscar);
                break;
            default:
                throw new IllegalArgumentException("Algoritmo no reconocido: " + algoritmo);
        }

        // Detener medición de tiempo
        long tiempoFin = System.nanoTime();
        
        // Calcular tiempo transcurrido en milisegundos (1m de nanosegundos = 1 milisegundo)
        double tiempoEjecucion = (tiempoFin - tiempoInicio) / 1000000.0;
        
        return tiempoEjecucion;
    }

    /**
     * Evalúa el rendimiento de todos los algoritmos con datos de 10k elementos
     */
    public static void evaluarRendimiento10k() {
        try {
            System.out.println("=== Evaluación de Rendimiento - 10,000 elementos ===");
            
            // Cargar datos de 10k elementos
            int[] datos10k = LeerAleatorios.leerDatos10000();
            System.out.println("✓ Datos cargados: " + datos10k.length + " elementos");

            HeapSort.heapSort(datos10k);

            //Dato a buscar
            int datoBuscar = datos10k[datos10k.length - 1];
            
            // Evaluar cada algoritmo
            String[] algoritmos = {"binarySearch", "busquedaTernaria", "jumpSearch"};
            
            for (int i = 0; i < algoritmos.length; i++) {
                String algoritmo = algoritmos[i];
                System.out.print("Evaluando " + algoritmo + "... ");
                
                double tiempo = medirTiempo(datos10k,algoritmo,datoBuscar);
                
                // Almacenar resultado en el arreglo correspondiente (índice 0 = 10k)
                switch (i) {
                    case 0: resultadosBusquedaBinaria[0] = tiempo; break;
                    case 1: resultadosBusquedaTernaria[0] = tiempo; break;
                    case 2: resultadosBusquedaSaltos[0] = tiempo; break;
                }
                
                System.out.printf("%.2f ms%n", tiempo);
            }
            
            System.out.println("✓ Evaluación completada\n");
            
        } catch (IOException e) {
            System.err.println("Error al cargar los datos: " + e.getMessage());
        }
    }

    /**
     * Evalúa el rendimiento de todos los algoritmos con datos de 100k elementos
     */
    public static void evaluarRendimiento100k() {
        try {
            System.out.println("=== Evaluación de Rendimiento - 100,000 elementos ===");
            
            // Cargar datos de 100k elementos
            int[] datos100k = LeerAleatorios.leerDatos100000();
            System.out.println("✓ Datos cargados: " + datos100k.length + " elementos");

            HeapSort.heapSort(datos100k);

            //Dato a buscar
            int datoBuscar = datos100k[datos100k.length - 1];
            
            // Evaluar cada algoritmo
            String[] algoritmos = {"binarySearch", "busquedaTernaria", "jumpSearch"};
            
            for (int i = 0; i < algoritmos.length; i++) {
                String algoritmo = algoritmos[i];
                System.out.print("Evaluando " + algoritmo + "... ");
                
                double tiempo = medirTiempo(datos100k, algoritmo,datoBuscar);
                
                // Almacenar resultado en el arreglo correspondiente (índice 0 = 10k)
                switch (i) {
                    case 0: resultadosBusquedaBinaria[1] = tiempo; break;
                    case 1: resultadosBusquedaTernaria[1] = tiempo; break;
                    case 2: resultadosBusquedaSaltos[1] = tiempo; break;
                }
                
                System.out.printf("%.2f ms%n", tiempo);
            }
            
            System.out.println("✓ Evaluación completada\n");
            
        } catch (IOException e) {
            System.err.println("Error al cargar los datos: " + e.getMessage());
        }
    }

    /**
     * Evalúa el rendimiento de todos los algoritmos con datos de 1M elementos
     */
    public static void evaluarRendimiento1M() {
        try {
            System.out.println("=== Evaluación de Rendimiento - 1,000,000 elementos ===");
            
            // Cargar datos de 1M elementos
            int[] datos1M = LeerAleatorios.leerDatos1000000();
            System.out.println("✓ Datos cargados: " + datos1M.length + " elementos");

            HeapSort.heapSort(datos1M);

            //Dato a buscar
            int datoBuscar = datos1M[datos1M.length - 1];
            
            // Evaluar cada algoritmo
            String[] algoritmos = {"binarySearch", "busquedaTernaria", "jumpSearch"};
            
            for (int i = 0; i < algoritmos.length; i++) {
                String algoritmo = algoritmos[i];
                System.out.print("Evaluando " + algoritmo + "... ");
                
                double tiempo = medirTiempo(datos1M, algoritmo,datoBuscar);
                
                // Almacenar resultado en el arreglo correspondiente (índice 0 = 10k)
                switch (i) {
                    case 0: resultadosBusquedaBinaria[2] = tiempo; break;
                    case 1: resultadosBusquedaTernaria[2] = tiempo; break;
                    case 2: resultadosBusquedaSaltos[2] = tiempo; break;
                }
                
                System.out.printf("%.2f ms%n", tiempo);
            }
            
            System.out.println("✓ Evaluación completada\n");
            
        } catch (IOException e) {
            System.err.println("Error al cargar los datos: " + e.getMessage());
        }
    }

    /**
     * Muestra los resultados almacenados hasta el momento
     */
    public static void mostrarResultados() {
        System.out.println("=== RESULTADOS DE RENDIMIENTO ===");
        System.out.printf("%-20s %15s %15s %15s%n", "Algoritmo", "10k elem (ms)", "100k elem (ms)", "1M elem (ms)");
        System.out.println("-".repeat(75));
        
        System.out.printf("%-20s %15.2f %15.2f %15.2f%n", 
            "BinarySearch", resultadosBusquedaBinaria[0], resultadosBusquedaBinaria[1], resultadosBusquedaBinaria[2]);
        System.out.printf("%-20s %15.2f %15.2f %15.2f%n", 
            "BusquedaTernaria", resultadosBusquedaTernaria[0], resultadosBusquedaTernaria[1], resultadosBusquedaTernaria[2]);
        System.out.printf("%-20s %15.2f %15.2f %15.2f%n", 
            "JumpSearch", resultadosBusquedaSaltos[0], resultadosBusquedaSaltos[1], resultadosBusquedaSaltos[2]);
    }

    /**
     * Exporta los resultados de rendimiento a un archivo JSON
     * @throws IOException si ocurre un error al escribir el archivo
     */
    public static void exportarResultadosJSON() throws IOException {
        String rutaArchivo = "resultados/compilado/search/search_results.json";
        
        try (BufferedWriter writer = new BufferedWriter(new FileWriter(rutaArchivo))) {
            // Obtener timestamp actual
            LocalDateTime ahora = LocalDateTime.now();
            DateTimeFormatter formatter = DateTimeFormatter.ofPattern("yyyy-MM-dd HH:mm:ss");
            String timestamp = ahora.format(formatter);
            
            // Construir JSON manualmente (sin librerías externas)
            StringBuilder json = new StringBuilder();
            json.append("{\n");
            json.append("  \"metadata\": {\n");
            json.append("    \"timestamp\": \"").append(timestamp).append("\",\n");
            json.append("    \"language\": \"Java\",\n");
            json.append("    \"version\": \"1.0\",\n");
            json.append("    \"description\": \"Resultados de rendimiento de algoritmos de busqueda\"\n");
            json.append("  },\n");
            json.append("  \"results\": {\n");
            
            // BinarySearch
            json.append("    \"BinarySearch\": {\n");
            json.append("      \"10k_elements\": ").append(resultadosBusquedaBinaria[0]).append(",\n");
            json.append("      \"100k_elements\": ").append(resultadosBusquedaBinaria[1]).append(",\n");
            json.append("      \"1M_elements\": ").append(resultadosBusquedaBinaria[2]).append("\n");
            json.append("    },\n");
            
            // BusquedaTernaria
            json.append("    \"BusquedaTernaria\": {\n");
            json.append("      \"10k_elements\": ").append(resultadosBusquedaTernaria[0]).append(",\n");
            json.append("      \"100k_elements\": ").append(resultadosBusquedaTernaria[1]).append(",\n");
            json.append("      \"1M_elements\": ").append(resultadosBusquedaTernaria[2]).append("\n");
            json.append("    },\n");
            
            // JumpSearch
            json.append("    \"JumpSearch\": {\n");
            json.append("      \"10k_elements\": ").append(resultadosBusquedaSaltos[0]).append(",\n");
            json.append("      \"100k_elements\": ").append(resultadosBusquedaSaltos[1]).append(",\n");
            json.append("      \"1M_elements\": ").append(resultadosBusquedaSaltos[2]).append("\n");
            json.append("    },\n");
            
            json.append("  },\n");
            json.append("  \"units\": \"milliseconds\",\n");
            json.append("  \"note\": \"Tiempos de ejecución medidos con System.nanoTime()\"\n");
            json.append("}\n");
            
            // Escribir el JSON al archivo
            writer.write(json.toString());
            System.out.println("✓ Resultados exportados a: " + rutaArchivo);
        }
    }

}
