"""
Módulo para leer números aleatorios desde archivos de texto plano.
Equivalente a LeerAleatorios.java pero implementado en Python.
"""

import os


def leer_datos_10000():
    """
    Lee el archivo datos_10000.txt y retorna una lista de 10,000 enteros.
    
    Returns:
        list[int]: Lista con los números del archivo
        
    Raises:
        FileNotFoundError: Si el archivo no existe
        ValueError: Si hay problemas al convertir los datos
        IOError: Si ocurre un error al leer el archivo
    """
    ruta_archivo = "datasets/datos_10000.txt"
    
    try:
        with open(ruta_archivo, 'r', encoding='utf-8') as archivo:
            datos = []
            for i, linea in enumerate(archivo, 1):
                linea = linea.strip()  # Eliminar espacios y saltos de línea
                if linea:  # Solo procesar líneas no vacías
                    try:
                        numero = int(linea)
                        datos.append(numero)
                    except ValueError:
                        raise ValueError(f"Error al convertir '{linea}' a entero en la línea {i}")
                
            if len(datos) != 10000:
                raise IOError(f"Se esperaban 10,000 números, pero se encontraron {len(datos)}")
                
            return datos
            
    except FileNotFoundError:
        raise FileNotFoundError(f"No se pudo encontrar el archivo: {ruta_archivo}")
    except IOError as e:
        raise IOError(f"Error al leer el archivo {ruta_archivo}: {e}")


def leer_datos_100000():
    """
    Lee el archivo datos_100000.txt y retorna una lista de 100,000 enteros.
    
    Returns:
        list[int]: Lista con los números del archivo
        
    Raises:
        FileNotFoundError: Si el archivo no existe
        ValueError: Si hay problemas al convertir los datos
        IOError: Si ocurre un error al leer el archivo
    """
    ruta_archivo = "datasets/datos_100000.txt"
    
    try:
        with open(ruta_archivo, 'r', encoding='utf-8') as archivo:
            datos = []
            for i, linea in enumerate(archivo, 1):
                linea = linea.strip()
                if linea:
                    try:
                        numero = int(linea)
                        datos.append(numero)
                    except ValueError:
                        raise ValueError(f"Error al convertir '{linea}' a entero en la línea {i}")
                
            if len(datos) != 100000:
                raise IOError(f"Se esperaban 100,000 números, pero se encontraron {len(datos)}")
                
            return datos
            
    except FileNotFoundError:
        raise FileNotFoundError(f"No se pudo encontrar el archivo: {ruta_archivo}")
    except IOError as e:
        raise IOError(f"Error al leer el archivo {ruta_archivo}: {e}")


def leer_datos_1000000():
    """
    Lee el archivo datos_1000000.txt y retorna una lista de 1,000,000 enteros.
    
    Returns:
        list[int]: Lista con los números del archivo
        
    Raises:
        FileNotFoundError: Si el archivo no existe
        ValueError: Si hay problemas al convertir los datos
        IOError: Si ocurre un error al leer el archivo
    """
    ruta_archivo = "datasets/datos_1000000.txt"
    
    try:
        with open(ruta_archivo, 'r', encoding='utf-8') as archivo:
            datos = []
            for i, linea in enumerate(archivo, 1):
                linea = linea.strip()
                if linea:
                    try:
                        numero = int(linea)
                        datos.append(numero)
                    except ValueError:
                        raise ValueError(f"Error al convertir '{linea}' a entero en la línea {i}")
                
            if len(datos) != 1000000:
                raise IOError(f"Se esperaban 1,000,000 números, pero se encontraron {len(datos)}")
                
            return datos
            
    except FileNotFoundError:
        raise FileNotFoundError(f"No se pudo encontrar el archivo: {ruta_archivo}")
    except IOError as e:
        raise IOError(f"Error al leer el archivo {ruta_archivo}: {e}")


def main():
    """
    Función principal para probar las funciones de lectura.
    """
    print("🐍 PRUEBA DE LECTURA DE ARCHIVOS - PYTHON 🐍\n")
    
    try:
        # Probar lectura de datos_10000.txt
        print("Leyendo datos_10000.txt...")
        datos_10k = leer_datos_10000()
        print(f"✓ Leídos {len(datos_10k):,} números")
        print(f"Primer número: {datos_10k[0]}, Último número: {datos_10k[-1]}")
        
        # Probar lectura de datos_100000.txt
        print("\nLeyendo datos_100000.txt...")
        datos_100k = leer_datos_100000()
        print(f"✓ Leídos {len(datos_100k):,} números")
        print(f"Primer número: {datos_100k[0]}, Último número: {datos_100k[-1]}")
        
        # Probar lectura de datos_1000000.txt
        print("\nLeyendo datos_1000000.txt...")
        datos_1m = leer_datos_1000000()
        print(f"✓ Leídos {len(datos_1m):,} números")
        print(f"Primer número: {datos_1m[0]}, Último número: {datos_1m[-1]}")
        
        print("\n✅ Todas las lecturas completadas exitosamente!")
        
    except (FileNotFoundError, ValueError, IOError) as e:
        print(f"❌ Error: {e}")
        print("Asegúrate de que los archivos existan en la carpeta datasets/")


if __name__ == "__main__":
    main()
