import time
import copy
import sys
import os
import json
from datetime import datetime

proyecto_path = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if proyecto_path not in sys.path:
    sys.path.insert(0, proyecto_path)

from interpretado.sort.HeapSort import heap_sort
from interpretado.search.BinarySearch import binary_search
from interpretado.search.BusquedaTernaria import busqueda_ternaria
from interpretado.search.JumpSearch import jump_search

from interpretado.utils.LeerAleatorios import leer_datos_10000, leer_datos_100000, leer_datos_1000000

# Listas para almacenar los resultados de tiempo en milisegundos
# Índice 0: 10k elementos, Índice 1: 100k elementos, Índice 2: 1M elementos
resultados_binary_search = [0.0, 0.0, 0.0]
resultados_busqueda_ternaria = [0.0, 0.0, 0.0]
resultados_jump_search = [0.0, 0.0, 0.0]

def medir_tiempo(datos, algoritmo,objetivo):
    
    # Iniciar medición de tiempo usando time.perf_counter() para alta precisión
    tiempo_inicio = time.perf_counter()
    
    # Ejecutar el algoritmo correspondiente
    algoritmo_lower = algoritmo.lower()
    
    if algoritmo_lower == "binarysearch":
        resultado = binary_search(datos,objetivo)
    elif algoritmo_lower == "busquedaternaria":
        resultado = busqueda_ternaria(datos,objetivo)
    elif algoritmo_lower == "jumpsearch":
        resultado = jump_search(datos,objetivo)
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
    global resultados_binary_search, resultados_busqueda_ternaria, resultados_jump_search
    
    try:
        print("=== Evaluación de Rendimiento - 10,000 elementos ===")
        
        # Cargar datos de 10k elementos
        datos_10k = leer_datos_10000()
        print(f"✓ Datos cargados: {len(datos_10k):,} elementos")
        
        heap_sort(datos_10k)
        objetivo = datos_10k[-1]  # Buscar el último elemento para asegurar que está presente
        # Lista de algoritmos a evaluar
        algoritmos = ["BinarySearch", "BusquedaTernaria", "JumpSearch"]
        
        for i, algoritmo in enumerate(algoritmos):
            print(f"Evaluando {algoritmo}... ", end="", flush=True)
            
            try:
                tiempo = medir_tiempo(datos_10k, algoritmo,objetivo)
                
                # Almacenar resultado en la lista correspondiente (índice 0 = 10k)
                if i == 0:
                    resultados_binary_search[0] = tiempo
                elif i == 1:
                    resultados_busqueda_ternaria[0] = tiempo
                elif i == 2:
                    resultados_jump_search[0] = tiempo
                
                print(f"{tiempo:.2f} ms")
                
            except Exception as e:
                print(f"Error: {e}")
                # Almacenar -1 para indicar error
                if i == 0:
                    resultados_binary_search[0] = -1
                elif i == 1:
                    resultados_busqueda_ternaria[0] = -1
                elif i == 2:
                    resultados_jump_search[0] = -1
        
        print("✓ Evaluación completada\n")

    except Exception as e:
        print(f"Error al cargar los datos: {e}")


def evaluar_rendimiento_100k():
    """
    Evalúa el rendimiento de todos los algoritmos con datos de 10k elementos.
    """
    global resultados_binary_search, resultados_busqueda_ternaria, resultados_jump_search
    
    try:
        print("=== Evaluación de Rendimiento - 10,000 elementos ===")
        
        # Cargar datos de 100k elementos
        datos_100k = leer_datos_100000()
        print(f"✓ Datos cargados: {len(datos_100k):,} elementos")
        
        heap_sort(datos_100k)
        objetivo = datos_100k[-1]
        # Lista de algoritmos a evaluar
        algoritmos = ["BinarySearch", "BusquedaTernaria", "JumpSearch"]
        
        for i, algoritmo in enumerate(algoritmos):
            print(f"Evaluando {algoritmo}... ", end="", flush=True)
            
            try:
                tiempo = medir_tiempo(datos_100k, algoritmo,objetivo)
                
                # Almacenar resultado en la lista correspondiente (índice 0 = 10k)
                if i == 0:
                    resultados_binary_search[1] = tiempo
                elif i == 1:
                    resultados_busqueda_ternaria[1] = tiempo
                elif i == 2:
                    resultados_jump_search[1] = tiempo
                
                print(f"{tiempo:.2f} ms")
                
            except Exception as e:
                print(f"Error: {e}")
                # Almacenar -1 para indicar error
                if i == 0:
                    resultados_binary_search[1] = -1
                elif i == 1:
                    resultados_busqueda_ternaria[1] = -1
                elif i == 2:
                    resultados_jump_search[1] = -1
        
        print("✓ Evaluación completada\n")
        
    except Exception as e:
        print(f"Error al cargar los datos: {e}")

def evaluar_rendimiento_1m():
    """
    Evalúa el rendimiento de todos los algoritmos con datos de 10k elementos.
    """
    global resultados_binary_search, resultados_busqueda_ternaria, resultados_jump_search
    
    try:
        print("=== Evaluación de Rendimiento - 10,000 elementos ===")
        
        # Cargar datos de 1m elementos
        datos_1m = leer_datos_1000000()
        print(f"✓ Datos cargados: {len(datos_1m):,} elementos")
        
        heap_sort(datos_1m)
        objetivo = datos_1m[-1]
        # Lista de algoritmos a evaluar
        algoritmos = ["BinarySearch", "BusquedaTernaria", "JumpSearch"]
        
        for i, algoritmo in enumerate(algoritmos):
            print(f"Evaluando {algoritmo}... ", end="", flush=True)
            
            try:
                tiempo = medir_tiempo(datos_1m, algoritmo,objetivo)
                
                # Almacenar resultado en la lista correspondiente (índice 0 = 10k)
                if i == 0:
                    resultados_binary_search[2] = tiempo
                elif i == 1:
                    resultados_busqueda_ternaria[2] = tiempo
                elif i == 2:
                    resultados_jump_search[2] = tiempo
                
                print(f"{tiempo:.2f} ms")
                
            except Exception as e:
                print(f"Error: {e}")
                # Almacenar -1 para indicar error
                if i == 0:
                    resultados_binary_search[2] = -1
                elif i == 1:
                    resultados_busqueda_ternaria[2] = -1
                elif i == 2:
                    resultados_jump_search[2] = -1
        
        print("✓ Evaluación completada\n")
        
    except Exception as e:
        print(f"Error al cargar los datos: {e}")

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
                "descripcion": "Resultados de rendimiento de algoritmos de busqueda"
            },
            "resultados": {
                "BinarySearch": {
                    "10k_elementos_ms": resultados_binary_search[0] if resultados_binary_search[0] != -1 else None,
                    "100k_elementos_ms": resultados_binary_search[1] if resultados_binary_search[1] != -1 else None,
                    "1M_elementos_ms": resultados_binary_search[2] if resultados_binary_search[2] != -1 else None
                },
                "BusquedaTernaria": {
                    "10k_elementos_ms": resultados_busqueda_ternaria[0] if resultados_busqueda_ternaria[0] != -1 else None,
                    "100k_elementos_ms": resultados_busqueda_ternaria[1] if resultados_busqueda_ternaria[1] != -1 else None,
                    "1M_elementos_ms": resultados_busqueda_ternaria[2] if resultados_busqueda_ternaria[2] != -1 else None
                },
                "JumpSearch": {
                    "10k_elementos_ms": resultados_jump_search[0] if resultados_jump_search[0] != -1 else None,
                    "100k_elementos_ms": resultados_jump_search[1] if resultados_jump_search[1] != -1 else None,
                    "1M_elementos_ms": resultados_jump_search[2] if resultados_jump_search[2] != -1 else None
                }
            }
        }
        
        # Crear el directorio si no existe
        ruta_directorio = "resultados/interpretado/search"
        os.makedirs(ruta_directorio, exist_ok=True)
        
        # Escribir el archivo JSON
        ruta_archivo = os.path.join(ruta_directorio, "search_results.json")
        with open(ruta_archivo, 'w', encoding='utf-8') as archivo:
            json.dump(resultados_json, archivo, indent=2, ensure_ascii=False)
        
        print(f"✓ Resultados exportados a: {ruta_archivo}")
        
    except Exception as e:
        print(f"Error al exportar resultados a JSON: {e}")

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
    
    print(f"{'BinarySearch':<22} {formatear_tiempo(resultados_binary_search[0]):<15} "
          f"{formatear_tiempo(resultados_binary_search[1]):<15} {formatear_tiempo(resultados_binary_search[2]):<15}")
    
    print(f"{'BusquedaTernaria':<22} {formatear_tiempo(resultados_busqueda_ternaria[0]):<15} "
          f"{formatear_tiempo(resultados_busqueda_ternaria[1]):<15} {formatear_tiempo(resultados_busqueda_ternaria[2]):<15}")
    
    print(f"{'JumpSearch':<22} {formatear_tiempo(resultados_jump_search[0]):<15} "
          f"{formatear_tiempo(resultados_jump_search[1]):<15} {formatear_tiempo(resultados_jump_search[2]):<15}")
