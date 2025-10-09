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

# Imports dinámicos para evitar problemas de Pylance
def importar_algoritmos():
    """Importa dinámicamente los algoritmos de ordenamiento."""
    # Agregar la ruta de los algoritmos
    sort_path = os.path.join(os.path.dirname(__file__), '..', 'sort')
    if sort_path not in sys.path:
        sys.path.insert(0, sort_path)
    
    try:
        # Importar usando importlib para evitar errores de Pylance
        import importlib.util
        
        # Cargar MergeSort
        spec = importlib.util.spec_from_file_location("MergeSort", 
            os.path.join(sort_path, "MergeSort.py"))
        merge_module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(merge_module)
        
        # Cargar HeapSort
        spec = importlib.util.spec_from_file_location("HeapSort", 
            os.path.join(sort_path, "HeapSort.py"))
        heap_module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(heap_module)
        
        # Cargar DualPivotQuickSort
        spec = importlib.util.spec_from_file_location("DualPivotQuickSort", 
            os.path.join(sort_path, "DualPivotQuickSort.py"))
        dual_module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(dual_module)
        
        # Cargar RadixSort
        spec = importlib.util.spec_from_file_location("RadixSort", 
            os.path.join(sort_path, "RadixSort.py"))
        radix_module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(radix_module)
        
        # Cargar ShakerSort
        spec = importlib.util.spec_from_file_location("ShakerSort", 
            os.path.join(sort_path, "ShakerSort.py"))
        shaker_module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(shaker_module)
        
        return merge_module, heap_module, dual_module, radix_module, shaker_module
        
    except Exception as e:
        print(f"Error importando algoritmos: {e}")
        print(f"Ruta de búsqueda: {sort_path}")
        sys.exit(1)

# Cargar los módulos
merge_module, heap_module, dual_module, radix_module, shaker_module = importar_algoritmos()

# Función de conveniencia para DualPivotQuickSort
def dual_pivot_quick_sort_wrapper(arr):
    """Wrapper para dual_pivot_quicksort que maneja los parámetros automáticamente."""
    if len(arr) <= 1:
        return arr
    arr_copy = arr.copy()  # Trabajar con una copia
    dual_module.dual_pivot_quicksort(arr_copy, 0, len(arr_copy) - 1)
    return arr_copy

# Importar el módulo de lectura de datos
from LeerAleatorios import leer_datos_10000, leer_datos_100000, leer_datos_1000000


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
    tiempo_inicio = time.perf_counter()
    
    # Ejecutar el algoritmo correspondiente
    algoritmo_lower = algoritmo.lower()
    
    if algoritmo_lower == "mergesort":
        resultado = merge_module.merge_sort(copia)
    elif algoritmo_lower == "heapsort":
        resultado = heap_module.heap_sort(copia)
    elif algoritmo_lower == "dualpivotquicksort":
        resultado = dual_pivot_quick_sort_wrapper(copia)
    elif algoritmo_lower == "radixsort":
        resultado = radix_module.radix_sort(copia)
    elif algoritmo_lower == "shakersort":
        resultado = shaker_module.shaker_sort(copia)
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
        
        algoritmos = ["MergeSort", "HeapSort", "DualPivotQuickSort", "RadixSort", "ShakerSort"]
        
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
    
    # Por ahora solo evaluamos 10k elementos
    evaluar_rendimiento_10k()
    evaluar_rendimiento_100k()
    evaluar_rendimiento_1m()
    
    # Mostrar resultados
    mostrar_resultados()



if __name__ == "__main__":
    main()
