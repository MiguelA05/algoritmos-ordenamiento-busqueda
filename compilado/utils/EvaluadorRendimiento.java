package compilado.utils;

import compilado.sort.*;
import java.io.BufferedWriter;
import java.io.FileWriter;
import java.io.IOException;
import java.util.Arrays;
import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;

public class EvaluadorRendimiento {
    
    // Arreglos para almacenar los resultados de tiempo en nanosegundos
    // Índice 0: 10k elementos, Índice 1: 100k elementos, Índice 2: 1M elementos
    private static double[] resultadosMergeSort = new double[3];
    private static double[] resultadosHeapSort = new double[3];
    private static double[] resultadosDualPivotQuickSort = new double[3];
    private static double[] resultadosRadixSort = new double[3];
    private static double[] resultadosShakerSort = new double[3];
    
    /**
     * Mide el tiempo de ejecución de un algoritmo de ordenamiento
     * @param datos arreglo de datos a ordenar
     * @param algoritmo nombre del algoritmo para identificación
     * @return tiempo de ejecución en milisegundos
     */
    public static double medirTiempo(int[] datos, String algoritmo) {
        // Crear una copia del arreglo para no modificar el original
        int[] copia = Arrays.copyOf(datos, datos.length);
        
        // Iniciar medición de tiempo
        long tiempoInicio;;
        
        // Ejecutar el algoritmo correspondiente
        switch (algoritmo.toLowerCase()) {
            case "mergesort":
                tiempoInicio = System.nanoTime();
                MergeSort.mergeSort(copia);
                break;
            case "heapsort":
                tiempoInicio = System.nanoTime();  
                HeapSort.heapSort(copia);
                break;
            case "dualpivotquicksort":
                tiempoInicio = System.nanoTime();
                DualPivotQuickSort.dualPivotQuickSort(copia, 0, copia.length - 1);
                break;
            case "radixsort":
                tiempoInicio = System.nanoTime();
                RadixSort.radixSort(copia);
                break;
            case "shakersort":
                tiempoInicio = System.nanoTime();
                ShakerSort.shakerSort(copia);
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
            
            // Evaluar cada algoritmo
            String[] algoritmos = {"MergeSort", "HeapSort", "DualPivotQuickSort", "RadixSort", "ShakerSort"};
            
            for (int i = 0; i < algoritmos.length; i++) {
                String algoritmo = algoritmos[i];
                System.out.print("Evaluando " + algoritmo + "... ");
                
                double tiempo = medirTiempo(datos10k, algoritmo);
                
                // Almacenar resultado en el arreglo correspondiente (índice 0 = 10k)
                switch (i) {
                    case 0: resultadosMergeSort[0] = tiempo; break;
                    case 1: resultadosHeapSort[0] = tiempo; break;
                    case 2: resultadosDualPivotQuickSort[0] = tiempo; break;
                    case 3: resultadosRadixSort[0] = tiempo; break;
                    case 4: resultadosShakerSort[0] = tiempo; break;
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
            
            // Evaluar cada algoritmo
            String[] algoritmos = {"MergeSort", "HeapSort", "DualPivotQuickSort", "RadixSort", "ShakerSort"};
            
            for (int i = 0; i < algoritmos.length; i++) {
                String algoritmo = algoritmos[i];
                System.out.print("Evaluando " + algoritmo + "... ");
                
                double tiempo = medirTiempo(datos100k, algoritmo);
                
                // Almacenar resultado en el arreglo correspondiente (índice 1 = 100k)
                switch (i) {
                    case 0: resultadosMergeSort[1] = tiempo; break;
                    case 1: resultadosHeapSort[1] = tiempo; break;
                    case 2: resultadosDualPivotQuickSort[1] = tiempo; break;
                    case 3: resultadosRadixSort[1] = tiempo; break;
                    case 4: resultadosShakerSort[1] = tiempo; break;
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

            // Evaluar cada algoritmo (No se evalua shaker sort por tiempo de ejecución alto pero se va a hacer proyecciones)
            String[] algoritmos = {"MergeSort", "HeapSort", "DualPivotQuickSort", "RadixSort"};
            
            for (int i = 0; i < algoritmos.length; i++) {
                String algoritmo = algoritmos[i];
                System.out.print("Evaluando " + algoritmo + "... ");

                double tiempo = medirTiempo(datos1M, algoritmo);

                // Almacenar resultado en el arreglo correspondiente (índice 2 = 1M)
                switch (i) {
                    case 0: resultadosMergeSort[2] = tiempo; break;
                    case 1: resultadosHeapSort[2] = tiempo; break;
                    case 2: resultadosDualPivotQuickSort[2] = tiempo; break;
                    case 3: resultadosRadixSort[2] = tiempo; break;
                    case 4: resultadosShakerSort[2] = tiempo; break;
                }
                
                System.out.printf("%.2f ms%n", tiempo);
            }
            
            System.out.println("✓ Evaluación completada\n");
            
        } catch (IOException e) {
            System.err.println("Error al cargar los datos: " + e.getMessage());
        }
    }


    /**
     * Los meotodos a contunuacion son mas que todo para ejecutar y mostrar resultados de los metodos anteriores
     * y no son parte del evaluador en si
     */
    
    /**
     * Muestra los resultados almacenados hasta el momento
     */
    public static void mostrarResultados() {
        System.out.println("=== RESULTADOS DE RENDIMIENTO ===");
        System.out.printf("%-20s %15s %15s %15s%n", "Algoritmo", "10k elem (ms)", "100k elem (ms)", "1M elem (ms)");
        System.out.println("-".repeat(75));
        
        System.out.printf("%-20s %15.2f %15.2f %15.2f%n", 
            "MergeSort", resultadosMergeSort[0], resultadosMergeSort[1], resultadosMergeSort[2]);
        System.out.printf("%-20s %15.2f %15.2f %15.2f%n", 
            "HeapSort", resultadosHeapSort[0], resultadosHeapSort[1], resultadosHeapSort[2]);
        System.out.printf("%-20s %15.2f %15.2f %15.2f%n", 
            "DualPivotQuickSort", resultadosDualPivotQuickSort[0], resultadosDualPivotQuickSort[1], resultadosDualPivotQuickSort[2]);
        System.out.printf("%-20s %15.2f %15.2f %15.2f%n", 
            "RadixSort", resultadosRadixSort[0], resultadosRadixSort[1], resultadosRadixSort[2]);
        System.out.printf("%-20s %15.2f %15.2f %15.2f%n", 
            "ShakerSort", resultadosShakerSort[0], resultadosShakerSort[1], resultadosShakerSort[2]);
    }
    
    /**
     * Exporta los resultados de rendimiento a un archivo JSON
     * @throws IOException si ocurre un error al escribir el archivo
     */
    public static void exportarResultadosJSON() throws IOException {
        String rutaArchivo = "resultados/compilado/sort/sort_results.json";
        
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
            json.append("    \"description\": \"Resultados de rendimiento de algoritmos de ordenamiento\"\n");
            json.append("  },\n");
            json.append("  \"results\": {\n");
            
            // MergeSort
            json.append("    \"MergeSort\": {\n");
            json.append("      \"10k_elements\": ").append(resultadosMergeSort[0]).append(",\n");
            json.append("      \"100k_elements\": ").append(resultadosMergeSort[1]).append(",\n");
            json.append("      \"1M_elements\": ").append(resultadosMergeSort[2]).append("\n");
            json.append("    },\n");
            
            // HeapSort
            json.append("    \"HeapSort\": {\n");
            json.append("      \"10k_elements\": ").append(resultadosHeapSort[0]).append(",\n");
            json.append("      \"100k_elements\": ").append(resultadosHeapSort[1]).append(",\n");
            json.append("      \"1M_elements\": ").append(resultadosHeapSort[2]).append("\n");
            json.append("    },\n");
            
            // DualPivotQuickSort
            json.append("    \"DualPivotQuickSort\": {\n");
            json.append("      \"10k_elements\": ").append(resultadosDualPivotQuickSort[0]).append(",\n");
            json.append("      \"100k_elements\": ").append(resultadosDualPivotQuickSort[1]).append(",\n");
            json.append("      \"1M_elements\": ").append(resultadosDualPivotQuickSort[2]).append("\n");
            json.append("    },\n");
            
            // RadixSort
            json.append("    \"RadixSort\": {\n");
            json.append("      \"10k_elements\": ").append(resultadosRadixSort[0]).append(",\n");
            json.append("      \"100k_elements\": ").append(resultadosRadixSort[1]).append(",\n");
            json.append("      \"1M_elements\": ").append(resultadosRadixSort[2]).append("\n");
            json.append("    },\n");
            
            // ShakerSort
            json.append("    \"ShakerSort\": {\n");
            json.append("      \"10k_elements\": ").append(resultadosShakerSort[0]).append(",\n");
            json.append("      \"100k_elements\": ").append(resultadosShakerSort[1]).append(",\n");
            json.append("      \"1M_elements\": ").append(resultadosShakerSort[2]).append("\n");
            json.append("    }\n");
            
            json.append("  },\n");
            json.append("  \"units\": \"milliseconds\",\n");
            json.append("  \"note\": \"Tiempos de ejecución medidos con System.nanoTime()\"\n");
            json.append("}\n");
            
            // Escribir el JSON al archivo
            writer.write(json.toString());
            System.out.println("✓ Resultados exportados a: " + rutaArchivo);
        }
    }
    
    // Getters públicos para acceder a los resultados desde otras clases
    public static double[] getResultadosMergeSort() { return resultadosMergeSort.clone(); }
    public static double[] getResultadosHeapSort() { return resultadosHeapSort.clone(); }
    public static double[] getResultadosDualPivotQuickSort() { return resultadosDualPivotQuickSort.clone(); }
    public static double[] getResultadosRadixSort() { return resultadosRadixSort.clone(); }
    public static double[] getResultadosShakerSort() { return resultadosShakerSort.clone(); }
    
    /**
     * Método main para ejecutar las evaluaciones
     */
    public static void main(String[] args) {
        System.out.println("🚀 EVALUADOR DE RENDIMIENTO DE ALGORITMOS DE ORDENAMIENTO 🚀\n");
        
        // Evaluar todos los tamaños
        evaluarRendimiento10k();
        evaluarRendimiento100k();
        evaluarRendimiento1M();
        
        // Mostrar resultados
        mostrarResultados();
        
        // Exportar resultados a JSON
        try {
            exportarResultadosJSON();
        } catch (IOException e) {
            System.err.println("❌ Error al exportar resultados a JSON: " + e.getMessage());
        }
    }
}