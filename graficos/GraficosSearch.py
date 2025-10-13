"""
Generador de Gráficos para Algoritmos de Busqueda.

Este módulo lee los resultados JSON de Java y Python y genera gráficos
comparativos de barras para visualizar los tiempos de ejecución.

Genera 3 gráficos:
- Comparación para 10k elementos
- Comparación para 100k elementos  
- Comparación para 1M elementos
"""

import json
import matplotlib.pyplot as plt
import numpy as np
import os
from pathlib import Path

import traceback

class GeneradorGraficos:
    """Clase para generar gráficos comparativos de algoritmos de busqueda."""
    
    def __init__(self):
        """Inicializa el generador con las rutas de los archivos JSON."""
        self.ruta_java = "resultados/compilado/search/search_results.json"
        self.ruta_python = "resultados/interpretado/search/search_results.json"
        self.datos_java = None
        self.datos_python = None
        self.algoritmos = ["BinarySearch", "BusquedaTernaria", "JumpSearch"]
        
        # Configuración de colores para cada lenguaje
        self.color_java = '#FF6B35'      # Naranja (Java)
        self.color_python = '#4A90E2'    # Azul (Python)
        
        # Crear directorio de salida si no existe
        os.makedirs("graficos/output_search", exist_ok=True)
    
    def cargar_datos(self):
        """Carga los datos JSON de ambos lenguajes."""
        try:
            # Cargar datos de Java
            if os.path.exists(self.ruta_java):
                with open(self.ruta_java, 'r', encoding='utf-8') as f:
                    self.datos_java = json.load(f)
                print(f"✓ Datos de Java cargados desde: {self.ruta_java}")
            else:
                print(f"❌ No se encontró el archivo: {self.ruta_java}")
                return False
            
            # Cargar datos de Python
            if os.path.exists(self.ruta_python):
                with open(self.ruta_python, 'r', encoding='utf-8') as f:
                    self.datos_python = json.load(f)
                print(f"✓ Datos de Python cargados desde: {self.ruta_python}")
            else:
                print(f"❌ No se encontró el archivo: {self.ruta_python}")
                return False
                
            return True
            
        except Exception as e:
            print(f"❌ Error al cargar los datos: {e}")
            traceback.print_exc()
            return False
    
    def obtener_tiempos(self, tamaño):
        """
        Obtiene los tiempos de ejecución para un tamaño específico.
        
        Args:
            tamaño (str): '10k', '100k' o '1M'
            
        Returns:
            tuple: (tiempos_java, tiempos_python, algoritmos_validos)
        """
        campo_tiempo = f"{tamaño}_elements"
        campo_tiempo1 = f"{tamaño}_elementos_ms"
        tiempos_java = []
        tiempos_python = []
        algoritmos_validos = []
        
        for algoritmo in self.algoritmos:
            # Obtener tiempo de Java
            tiempo_java = None
            if (self.datos_java and 
                "results" in self.datos_java and 
                algoritmo in self.datos_java["results"]):
                tiempo_java = self.datos_java["results"][algoritmo].get(campo_tiempo)
            
            # Obtener tiempo de Python
            tiempo_python = None
            if (self.datos_python and 
                "resultados" in self.datos_python and 
                algoritmo in self.datos_python["resultados"]):
                tiempo_python = self.datos_python["resultados"][algoritmo].get(campo_tiempo1)
            
            # Solo incluir si ambos tiempos están disponibles y no son None
            if (tiempo_java is not None and tiempo_python is not None
                and tiempo_java > 0 and tiempo_python > 0):
                tiempos_java.append(tiempo_java)
                tiempos_python.append(tiempo_python)
                algoritmos_validos.append(algoritmo)
            else:
                print(f"⚠️  Datos faltantes para {algoritmo} ({tamaño}): Java={tiempo_java}, Python={tiempo_python}")
        
        return tiempos_java, tiempos_python, algoritmos_validos
    
    def generar_grafico(self, tamaño, tiempos_java, tiempos_python, algoritmos_validos):
        """
        Genera un gráfico de barras comparativo para un tamaño específico.
        
        Args:
            tamaño (str): Tamaño de los datos ('10k', '100k', '1M')
            tiempos_java (list): Tiempos de ejecución en Java
            tiempos_python (list): Tiempos de ejecución en Python
            algoritmos_validos (list): Lista de algoritmos con datos válidos
        """
        if not algoritmos_validos:
            print(f"❌ No hay datos suficientes para generar el gráfico de {tamaño}")
            return
        
        # Configurar el gráfico
        plt.figure(figsize=(12, 8))
        
        # Posiciones de las barras
        x = np.arange(len(algoritmos_validos))
        width = 0.35  # Ancho de las barras
        
        # Crear las barras
        barras_java = plt.bar(x - width/2, tiempos_java, width, 
                             label='Java (Compilado)', color=self.color_java, alpha=0.8)
        barras_python = plt.bar(x + width/2, tiempos_python, width,
                               label='Python (Interpretado)', color=self.color_python, alpha=0.8)
        
        # Personalizar el gráfico
        plt.title(f'Comparación de Rendimiento - {tamaño.upper()} Elementos', 
                  fontsize=16, fontweight='bold', pad=20)
        plt.xlabel('Algoritmos de Busqueda', fontsize=12, fontweight='bold')
        plt.ylabel('Tiempo de Ejecución (ms)', fontsize=12, fontweight='bold')
        plt.xticks(x, algoritmos_validos, rotation=45, ha='right')
        plt.legend(fontsize=11)
        
        # Agregar valores en las barras
        self.agregar_valores_barras(barras_java)
        self.agregar_valores_barras(barras_python)
        
        # Ajustar diseño
        plt.grid(axis='y', alpha=0.3, linestyle='--')
        plt.tight_layout()
        
        # Guardar el gráfico
        nombre_archivo = f"graficos/output_search/comparacion_{tamaño}_elementos.png"
        plt.savefig(nombre_archivo, dpi=300, bbox_inches='tight')
        plt.close()
        
        print(f"✓ Gráfico guardado: {nombre_archivo}")
    
    def agregar_valores_barras(self, barras):
        """Agrega los valores numéricos encima de cada barra."""
        for barra in barras:
            altura = barra.get_height()
            if altura is not None and altura > 0:
                plt.text(barra.get_x() + barra.get_width()/2., altura + altura*0.01,
                        f'{altura:.2f}', ha='center', va='bottom', fontsize=9)
    
    def generar_grafico_comparativo_general(self):
        """Genera un gráfico que muestra todos los tamaños en una sola visualización."""
        tamaños = ['10k', '100k', '1M']
        fig, axes = plt.subplots(1, 3, figsize=(18, 6))
        fig.suptitle('Comparación Completa: Java vs Python - Algoritmos de Busqueda', 
                     fontsize=16, fontweight='bold')
        
        for i, tamaño in enumerate(tamaños):
            tiempos_java, tiempos_python, algoritmos_validos = self.obtener_tiempos(tamaño)
            
            if algoritmos_validos:
                ax = axes[i]
                x = np.arange(len(algoritmos_validos))
                width = 0.35
                
                ax.bar(x - width/2, tiempos_java, width, 
                      label='Java', color=self.color_java, alpha=0.8)
                ax.bar(x + width/2, tiempos_python, width,
                      label='Python', color=self.color_python, alpha=0.8)
                
                ax.set_title(f'{tamaño.upper()} Elementos', fontweight='bold')
                ax.set_xlabel('Algoritmos')
                ax.set_ylabel('Tiempo (ms)')
                ax.set_xticks(x)
                ax.set_xticklabels([alg.replace('Search', '') for alg in algoritmos_validos], 
                                  rotation=45, ha='right')
                ax.grid(axis='y', alpha=0.3)
                ax.legend()
        
        plt.tight_layout()
        nombre_archivo = "graficos/output_search/comparacion_completa.png"
        plt.savefig(nombre_archivo, dpi=300, bbox_inches='tight')
        plt.close()
        
        print(f"✓ Gráfico comparativo general guardado: {nombre_archivo}")
    
    def mostrar_estadisticas(self):
        """Muestra estadísticas comparativas entre Java y Python."""
        print("\n" + "="*60)
        print("📊 ESTADÍSTICAS COMPARATIVAS")
        print("="*60)
        
        for tamaño in ['10k', '100k', '1M']:
            tiempos_java, tiempos_python, algoritmos_validos = self.obtener_tiempos(tamaño)
            
            if algoritmos_validos:
                print(f"\n🔍 {tamaño.upper()} ELEMENTOS:")
                print("-" * 30)
                
                for i, algoritmo in enumerate(algoritmos_validos):
                    t_java = tiempos_java[i]
                    t_python = tiempos_python[i]
                    ratio = t_python / t_java if t_java > 0 else 0
                    
                    if ratio > 1:
                        diferencia = f"Python es {ratio:.1f}x más lento"
                    else:
                        diferencia = f"Java es {1/ratio:.1f}x más lento"
                    
                    print(f"  {algoritmo:<20}: Java={t_java:>8.1f}ms | Python={t_python:>8.1f}ms | {diferencia}")
    
    def generar_todos_los_graficos(self):
        """Método principal que genera todos los gráficos."""
        print("🎨 GENERADOR DE GRÁFICOS DE ALGORITMOS DE BUSQUEDA 🎨\n")
        
        # Cargar datos
        if not self.cargar_datos():
            return
        
        # Generar gráficos individuales para cada tamaño
        tamaños = ['10k', '100k', '1M']
        for tamaño in tamaños:
            print(f"\n📊 Generando gráfico para {tamaño} elementos...")
            tiempos_java, tiempos_python, algoritmos_validos = self.obtener_tiempos(tamaño)
            self.generar_grafico(tamaño, tiempos_java, tiempos_python, algoritmos_validos)
        
        # Generar gráfico comparativo general
        print(f"\n📊 Generando gráfico comparativo general...")
        self.generar_grafico_comparativo_general()
        
        # Mostrar estadísticas
        self.mostrar_estadisticas()
        
        print(f"\n✅ ¡Todos los gráficos generados exitosamente!")
        print(f"📁 Revisa la carpeta: graficos/output_search/")


def main():
    """Función principal."""
    generador = GeneradorGraficos()
    generador.generar_todos_los_graficos()


if __name__ == "__main__":
    main()
