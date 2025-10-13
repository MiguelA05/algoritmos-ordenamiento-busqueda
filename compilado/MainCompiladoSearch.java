package compilado;

import compilado.utils.EvaluadorRendimientoBusqueda;
import java.io.IOException;
import java.io.OutputStream;
import java.io.PrintStream;

public class MainCompiladoSearch {

    public static void main(String[] args) {
        System.out.println("=== SISTEMA DE EVALUACIÓN DE ALGORITMOS DE ORDENAMIENTO ===\n");
        
        try {

            // Realizar warm-up para optimización de la JVM
            realizarWarmUp();

            // Ejecutar evaluaciones de rendimiento
            System.out.println("Iniciando evaluaciones de rendimiento en Lenguaje Compilado...\n");
            
            // Evaluar 10k elementos
            System.out.println("Evaluando con 10,000 elementos...");
            EvaluadorRendimientoBusqueda.evaluarRendimiento10k();
            
            // Evaluar 100k elementos
            System.out.println("Evaluando con 100,000 elementos...");
            EvaluadorRendimientoBusqueda.evaluarRendimiento100k();
            
            // Evaluar 1M elementos
            System.out.println("Evaluando con 1,000,000 elementos...");
            EvaluadorRendimientoBusqueda.evaluarRendimiento1M();
            
            // Mostrar resumen de resultados
            System.out.println("\n" + "=".repeat(60));
            EvaluadorRendimientoBusqueda.mostrarResultados();
            System.out.println("=".repeat(60));
            
            // Exportar resultados a JSON
            System.out.println("\nExportando resultados...");
            EvaluadorRendimientoBusqueda.exportarResultadosJSON();
            
            System.out.println("\nEvaluación completada exitosamente!");
            System.out.println("Revisa el archivo: resultados/compilado/sort/sort_results.json");
            
        } catch (IOException e) {
            System.err.println("❌ Error durante la evaluación: " + e.getMessage());
            e.printStackTrace();
        } catch (Exception e) {
            System.err.println("❌ Error inesperado: " + e.getMessage());
            e.printStackTrace();
        }
    }

    /**
     * Realiza un warm-up ejecutando los algoritmos de ordenamiento sin medir tiempo.
     * Esto ayuda a que la JVM optimice el código antes de las mediciones reales.
     */
    public static void realizarWarmUp() {
        System.out.println("Realizando warm-up\n");
        
        PrintStream originalOut = System.out; // guardar salida original
        System.setOut(new PrintStream(new OutputStream() {
            public void write(int b) {} // no hace nada
        }));

        EvaluadorRendimientoBusqueda.evaluarRendimiento10k();
        EvaluadorRendimientoBusqueda.evaluarRendimiento100k();
        EvaluadorRendimientoBusqueda.evaluarRendimiento1M();

        System.setOut(originalOut); // restaurar salida original
    }
    
}
