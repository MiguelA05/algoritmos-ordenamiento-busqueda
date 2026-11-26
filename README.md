# Ordenamiento y búsqueda en Java y Python

Proyecto comparativo con implementaciones en [Java](compilado) y [Python](interpretado), [conjuntos de datos](datasets), [resultados](resultados) y [scripts para graficarlos](graficos). Incluye búsqueda binaria, ternaria y por saltos, además de algoritmos de ordenamiento como Merge Sort y Heap Sort.

## Probar un caso pequeño

Desde la raíz, con Python 3:

```sh
python -c "from interpretado.search.BinarySearch import binary_search; print(binary_search([2, 5, 9], 5), binary_search([2, 5, 9], 4))"
```

La salida esperada es `1 -1`: el índice de 5 y el resultado de buscar un elemento ausente. La búsqueda binaria requiere una secuencia ordenada. Compara la [función Python](interpretado/search/BinarySearch.py) con el [método Java](compilado/search/BinarySearch.java).

## Repetir la búsqueda en Java

Desde la raíz y con un JDK compatible con la ejecución de archivos fuente, ejecuta:

```sh
java compilado/search/BinarySearch.java
```

Introduce `3` como tamaño, luego los valores `2 5 9` en orden ascendente y finalmente `5` como objetivo. Debe informar que encontró el elemento en el índice 1.

## Resultados incluidos

Los conjuntos de entrada contienen 10.000, 100.000 y 1.000.000 de elementos. En la [ejecución Python guardada](resultados/interpretado/sort/sort_results.json), Merge Sort registró **36,56 ms**, **229,32 ms** y **3.468,02 ms** para esos tamaños. Son resultados históricos de una ejecución. Para revisar la comparación, consulta también los [resultados Java](resultados/compilado/sort/sort_results.json) y distingue los experimentos de ordenamiento de los de [búsqueda](resultados/interpretado/search/search_results.json).

## Interpretar las mediciones

Los programas principales de cada lenguaje separan búsqueda y ordenamiento. Revisa los tamaños de entrada y las rutas de los archivos antes de ejecutar los lotes completos. Para comparar tiempos, usa el mismo conjunto de entrada e informa versión del runtime y equipo. Las gráficas representan mediciones de esas ejecuciones.
