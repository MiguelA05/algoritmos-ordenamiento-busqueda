"""
Evaluador de Rendimiento para Algoritmos de Ordenamiento en Python.
Equivalente a EvaluadorRendimiento.java pero implementado en Python.

Este módulo mide el tiempo de ejecución de diferentes algoritmos de ordenamiento
con diferentes tamaños de datos (10k, 100k, 1M elementos).
"""

import time
import copy
import sys
import os
import json
from datetime import datetime

# Agregar la ruta del proyecto al path para imports absolutos
proyecto_path = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if proyecto_path not in sys.path:
    sys.path.insert(0, proyecto_path)

# Imports absolutos de los algoritmos de ordenamiento
from interpretado.sort.MergeSort import merge_sort
from interpretado.sort.HeapSort import heap_sort
from interpretado.sort.DualPivotQuickSort import dual_pivot_quicksort
from interpretado.sort.RadixSort import radix_sort
from interpretado.sort.ShakerSort import shaker_sort

# Función de conveniencia para DualPivotQuickSort
def dual_pivot_quick_sort_wrapper(arr):
    """Wrapper para dual_pivot_quicksort que maneja los parámetros automáticamente."""
    if len(arr) <= 1:
        return arr
    arr_copy = arr.copy()  # Trabajar con una copia
    dual_pivot_quicksort(arr_copy, 0, len(arr_copy) - 1)
    return arr_copy

# Importar el módulo de lectura de datos
from interpretado.utils.LeerAleatorios import leer_datos_10000, leer_datos_100000, leer_datos_1000000


# Listas para almacenar los resultados de tiempo en milisegundos
# Índice 0: 10k elementos, Índice 1: 100k elementos, Índice 2: 1M elementos
resultados_merge_sort = [0.0, 0.0, 0.0]
resultados_heap_sort = [0.0, 0.0, 0.0]
resultados_dual_pivot_quick_sort = [0.0, 0.0, 0.0]
resultados_radix_sort = [0.0, 0.0, 0.0]
resultados_shaker_sort = [0.0, 0.0, 0.0]


def medir_tiempo(datos, algoritmo):
    """
    Mide el tiempo de ejecución de un algoritmo de ordenamiento.
    
    Args:
        datos (list): Lista de datos a ordenar
        algoritmo (str): Nombre del algoritmo para identificación
        
    Returns:
        float: Tiempo de ejecución en milisegundos
        
    Raises:
        ValueError: Si el algoritmo no es reconocido
    """
    # Crear una copia de la lista para no modificar la original
    copia = copy.deepcopy(datos)
    
    # Iniciar medición de tiempo usando time.perf_counter() para alta precisión
    tiempo_inicio
    
    # Ejecutar el algoritmo correspondiente
    algoritmo_lower = algoritmo.lower()
    
    if algoritmo_lower == "mergesort":
        tiempo_inicio = time.perf_counter()
        resultado = merge_sort(copia)
    elif algoritmo_lower == "heapsort":
        tiempo_inicio = time.perf_counter()
        resultado = heap_sort(copia)
    elif algoritmo_lower == "dualpivotquicksort":
        tiempo_inicio = time.perf_counter()
        resultado = dual_pivot_quick_sort_wrapper(copia)
    elif algoritmo_lower == "radixsort":
        tiempo_inicio = time.perf_counter()
        resultado = radix_sort(copia)
    elif algoritmo_lower == "shakersort":
        tiempo_inicio = time.perf_counter()
        resultado = shaker_sort(copia)
    else:
        raise ValueError(f"Algoritmo no reconocido: {algoritmo}")
    
    # Detener medición de tiempo
    tiempo_fin = time.perf_counter()
    
    # Calcular tiempo transcurrido en milisegundos
    tiempo_ejecucion = (tiempo_fin - tiempo_inicio) * 1000.0
    
    return tiempo_ejecucion


def evaluar_rendimiento_10k():
    """
    Evalúa el rendimiento de todos los algoritmos con datos de 10k elementos.
    """
    global resultados_merge_sort, resultados_heap_sort, resultados_dual_pivot_quick_sort
    global resultados_radix_sort, resultados_shaker_sort
    
    try:
        print("=== Evaluación de Rendimiento - 10,000 elementos ===")
        
        # Cargar datos de 10k elementos
        datos_10k = leer_datos_10000()
        print(f"✓ Datos cargados: {len(datos_10k):,} elementos")
        
        # Lista de algoritmos a evaluar
        algoritmos = ["MergeSort", "HeapSort", "DualPivotQuickSort", "RadixSort", "ShakerSort"]
        
        for i, algoritmo in enumerate(algoritmos):
            print(f"Evaluando {algoritmo}... ", end="", flush=True)
            
            try:
                tiempo = medir_tiempo(datos_10k, algoritmo)
                
                # Almacenar resultado en la lista correspondiente (índice 0 = 10k)
                if i == 0:
                    resultados_merge_sort[0] = tiempo
                elif i == 1:
                    resultados_heap_sort[0] = tiempo
                elif i == 2:
                    resultados_dual_pivot_quick_sort[0] = tiempo
                elif i == 3:
                    resultados_radix_sort[0] = tiempo
                elif i == 4:
                    resultados_shaker_sort[0] = tiempo
                
                print(f"{tiempo:.2f} ms")
                
            except Exception as e:
                print(f"❌ Error: {e}")
                # Almacenar -1 para indicar error
                if i == 0:
                    resultados_merge_sort[0] = -1
                elif i == 1:
                    resultados_heap_sort[0] = -1
                elif i == 2:
                    resultados_dual_pivot_quick_sort[0] = -1
                elif i == 3:
                    resultados_radix_sort[0] = -1
                elif i == 4:
                    resultados_shaker_sort[0] = -1
        
        print("✓ Evaluación completada\n")
        
    except Exception as e:
        print(f"❌ Error al cargar los datos: {e}")


def evaluar_rendimiento_100k():
    """
    Evalúa el rendimiento de todos los algoritmos con datos de 100k elementos.
    """
    global resultados_merge_sort, resultados_heap_sort, resultados_dual_pivot_quick_sort
    global resultados_radix_sort, resultados_shaker_sort
    
    try:
        print("=== Evaluación de Rendimiento - 100,000 elementos ===")
        
        # Cargar datos de 100k elementos
        datos_100k = leer_datos_100000()
        print(f"✓ Datos cargados: {len(datos_100k):,} elementos")
        
        algoritmos = ["MergeSort", "HeapSort", "DualPivotQuickSort", "RadixSort", "ShakerSort"]
        
        for i, algoritmo in enumerate(algoritmos):
            print(f"Evaluando {algoritmo}... ", end="", flush=True)
            
            try:
                tiempo = medir_tiempo(datos_100k, algoritmo)
                
                # Almacenar resultado en la lista correspondiente (índice 1 = 100k)
                if i == 0:
                    resultados_merge_sort[1] = tiempo
                elif i == 1:
                    resultados_heap_sort[1] = tiempo
                elif i == 2:
                    resultados_dual_pivot_quick_sort[1] = tiempo
                elif i == 3:
                    resultados_radix_sort[1] = tiempo
                elif i == 4:
                    resultados_shaker_sort[1] = tiempo
                
                print(f"{tiempo:.2f} ms")
                
            except Exception as e:
                print(f"❌ Error: {e}")
                # Almacenar -1 para indicar error
                if i == 0:
                    resultados_merge_sort[1] = -1
                elif i == 1:
                    resultados_heap_sort[1] = -1
                elif i == 2:
                    resultados_dual_pivot_quick_sort[1] = -1
                elif i == 3:
                    resultados_radix_sort[1] = -1
                elif i == 4:
                    resultados_shaker_sort[1] = -1
        
        print("✓ Evaluación completada\n")
        
    except Exception as e:
        print(f"❌ Error al cargar los datos: {e}")


def evaluar_rendimiento_1m():
    """
    Evalúa el rendimiento de todos los algoritmos con datos de 1M elementos.
    """
    global resultados_merge_sort, resultados_heap_sort, resultados_dual_pivot_quick_sort
    global resultados_radix_sort, resultados_shaker_sort
    
    try:
        print("=== Evaluación de Rendimiento - 1,000,000 elementos ===")
        
        # Cargar datos de 1M elementos
        datos_1m = leer_datos_1000000()
        print(f"✓ Datos cargados: {len(datos_1m):,} elementos")
        # Se va a hacer la evaluación sin shaker sort por su tiempo de ejecución alto pero se va a hacer proyecciones
        algoritmos = ["MergeSort", "HeapSort", "DualPivotQuickSort", "RadixSort"]
        
        for i, algoritmo in enumerate(algoritmos):
            print(f"Evaluando {algoritmo}... ", end="", flush=True)
            
            try:
                tiempo = medir_tiempo(datos_1m, algoritmo)
                
                # Almacenar resultado en la lista correspondiente (índice 2 = 1M)
                if i == 0:
                    resultados_merge_sort[2] = tiempo
                elif i == 1:
                    resultados_heap_sort[2] = tiempo
                elif i == 2:
                    resultados_dual_pivot_quick_sort[2] = tiempo
                elif i == 3:
                    resultados_radix_sort[2] = tiempo
                elif i == 4:
                    resultados_shaker_sort[2] = tiempo
                
                print(f"{tiempo:.2f} ms")
                
            except Exception as e:
                print(f"❌ Error: {e}")
                # Almacenar -1 para indicar error
                if i == 0:
                    resultados_merge_sort[2] = -1
                elif i == 1:
                    resultados_heap_sort[2] = -1
                elif i == 2:
                    resultados_dual_pivot_quick_sort[2] = -1
                elif i == 3:
                    resultados_radix_sort[2] = -1
                elif i == 4:
                    resultados_shaker_sort[2] = -1
        
        print("✓ Evaluación completada\n")
        
    except Exception as e:
        print(f"❌ Error al cargar los datos: {e}")


def exportar_resultados_json():
    """
    Exporta los resultados de rendimiento a un archivo JSON.
    """
    try:
        # Crear la estructura de datos para el JSON
        resultados_json = {
            "metadata": {
                "fecha_ejecucion": datetime.now().isoformat(),
                "lenguaje": "Python",
                "descripcion": "Resultados de rendimiento de algoritmos de ordenamiento"
            },
            "resultados": {
                "MergeSort": {
                    "10k_elementos_ms": resultados_merge_sort[0] if resultados_merge_sort[0] != -1 else None,
                    "100k_elementos_ms": resultados_merge_sort[1] if resultados_merge_sort[1] != -1 else None,
                    "1M_elementos_ms": resultados_merge_sort[2] if resultados_merge_sort[2] != -1 else None
                },
                "HeapSort": {
                    "10k_elementos_ms": resultados_heap_sort[0] if resultados_heap_sort[0] != -1 else None,
                    "100k_elementos_ms": resultados_heap_sort[1] if resultados_heap_sort[1] != -1 else None,
                    "1M_elementos_ms": resultados_heap_sort[2] if resultados_heap_sort[2] != -1 else None
                },
                "DualPivotQuickSort": {
                    "10k_elementos_ms": resultados_dual_pivot_quick_sort[0] if resultados_dual_pivot_quick_sort[0] != -1 else None,
                    "100k_elementos_ms": resultados_dual_pivot_quick_sort[1] if resultados_dual_pivot_quick_sort[1] != -1 else None,
                    "1M_elementos_ms": resultados_dual_pivot_quick_sort[2] if resultados_dual_pivot_quick_sort[2] != -1 else None
                },
                "RadixSort": {
                    "10k_elementos_ms": resultados_radix_sort[0] if resultados_radix_sort[0] != -1 else None,
                    "100k_elementos_ms": resultados_radix_sort[1] if resultados_radix_sort[1] != -1 else None,
                    "1M_elementos_ms": resultados_radix_sort[2] if resultados_radix_sort[2] != -1 else None
                },
                "ShakerSort": {
                    "10k_elementos_ms": resultados_shaker_sort[0] if resultados_shaker_sort[0] != -1 else None,
                    "100k_elementos_ms": resultados_shaker_sort[1] if resultados_shaker_sort[1] != -1 else None,
                    "1M_elementos_ms": resultados_shaker_sort[2] if resultados_shaker_sort[2] != -1 else None
                }
            }
        }
        
        # Crear el directorio si no existe
        ruta_directorio = "resultados/interpretado/sort"
        os.makedirs(ruta_directorio, exist_ok=True)
        
        # Escribir el archivo JSON
        ruta_archivo = os.path.join(ruta_directorio, "sort_results.json")
        with open(ruta_archivo, 'w', encoding='utf-8') as archivo:
            json.dump(resultados_json, archivo, indent=2, ensure_ascii=False)
        
        print(f"✓ Resultados exportados a: {ruta_archivo}")
        
    except Exception as e:
        print(f"❌ Error al exportar resultados a JSON: {e}")


def mostrar_resultados():
    """
    Muestra los resultados almacenados en formato de tabla.
    """
    print("=== RESULTADOS DE RENDIMIENTO ===")
    print(f"{'Algoritmo':<22} {'10k elem (ms)':<15} {'100k elem (ms)':<15} {'1M elem (ms)':<15}")
    print("-" * 75)
    
    def formatear_tiempo(tiempo):
        """Formatea el tiempo, mostrando 'Error' si es -1"""
        return "Error" if tiempo == -1 else f"{tiempo:.2f}"
    
    print(f"{'MergeSort':<22} {formatear_tiempo(resultados_merge_sort[0]):<15} "
          f"{formatear_tiempo(resultados_merge_sort[1]):<15} {formatear_tiempo(resultados_merge_sort[2]):<15}")
    
    print(f"{'HeapSort':<22} {formatear_tiempo(resultados_heap_sort[0]):<15} "
          f"{formatear_tiempo(resultados_heap_sort[1]):<15} {formatear_tiempo(resultados_heap_sort[2]):<15}")
    
    print(f"{'DualPivotQuickSort':<22} {formatear_tiempo(resultados_dual_pivot_quick_sort[0]):<15} "
          f"{formatear_tiempo(resultados_dual_pivot_quick_sort[1]):<15} {formatear_tiempo(resultados_dual_pivot_quick_sort[2]):<15}")
    
    print(f"{'RadixSort':<22} {formatear_tiempo(resultados_radix_sort[0]):<15} "
          f"{formatear_tiempo(resultados_radix_sort[1]):<15} {formatear_tiempo(resultados_radix_sort[2]):<15}")
    
    print(f"{'ShakerSort':<22} {formatear_tiempo(resultados_shaker_sort[0]):<15} "
          f"{formatear_tiempo(resultados_shaker_sort[1]):<15} {formatear_tiempo(resultados_shaker_sort[2]):<15}")


def main():
    """
    Función principal para ejecutar las evaluaciones.
    """
    print("🐍 EVALUADOR DE RENDIMIENTO DE ALGORITMOS DE ORDENAMIENTO - PYTHON 🐍\n")
    
    # Ejecutar evaluaciones para todos los tamaños
    evaluar_rendimiento_10k()
    evaluar_rendimiento_100k()
    evaluar_rendimiento_1m()
    
    # Mostrar resultados en consola
    mostrar_resultados()
    
    # Exportar resultados a JSON
    print("\n" + "="*75)
    exportar_resultados_json()


if __name__ == "__main__":
    main()
