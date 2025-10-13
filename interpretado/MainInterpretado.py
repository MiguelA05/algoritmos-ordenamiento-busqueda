"""
Main de Python - Punto de entrada principal para evaluaciones de rendimiento.
Equivalente a MainCompilado.java pero implementado en Python.

Este módulo coordina la ejecución de evaluaciones de rendimiento de algoritmos
de ordenamiento y exporta los resultados a JSON.
"""

import sys
import os

# Agregar la ruta del proyecto al path para imports
proyecto_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, proyecto_root)

# Importar el evaluador de rendimiento
from utils.EvaluadorRendimiento import (
    evaluar_rendimiento_10k,
    evaluar_rendimiento_100k, 
    evaluar_rendimiento_1m,
    mostrar_resultados,
    exportar_resultados_json
)


def realizarWarmUp():
    print("Realizando warm-up\n")
    with open(os.devnull, "w") as fnull:
        old_stdout = sys.stdout
        try:
            sys.stdout = fnull
            evaluar_rendimiento_10k()
            evaluar_rendimiento_100k()
            evaluar_rendimiento_1m()
        finally:
            sys.stdout = old_stdout
            
def main():
    """
    Función principal que coordina toda la evaluación de rendimiento.
    Equivalente al MainCompilado.java - ejecuta todas las evaluaciones automáticamente.
    """
    print("EVALUADOR DE RENDIMIENTO DE ALGORITMOS DE ORDENAMIENTO - PYTHON\n")
    
    try:
        
        # Warm-up para mitigar efectos de JIT y caché
        realizarWarmUp()
        # ==========================
        # 🚀 EJECUCIÓN REAL DE PRUEBAS
        # ==========================
        # Ejecutar evaluaciones para todos los tamaños
        evaluar_rendimiento_10k()
        evaluar_rendimiento_100k()
        evaluar_rendimiento_1m()

        print("2")
        
        # Mostrar resumen de resultados
        mostrar_resultados()
        
        # Exportar resultados a JSON
        print("\n" + "="*75)
        exportar_resultados_json()
        
        print("\n✅ Evaluación completada exitosamente.")
        print("📁 Resultados guardados en: resultados/interpretado/sort/sort_results.json")
        
    except KeyboardInterrupt:
        print("\n❌ Evaluación interrumpida por el usuario")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error durante la evaluación: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
