
# Sudoku 16×16 con BFS y DFS
Juárez Martínez Gabriel Alejandro 
Sánchez Pérez Jessica Maylin

La resolución de Sudoku a tableros de **16 × 16**, mediante búsqueda no informada en
anchura (**BFS**) y en profundidad (**DFS**). La actividad registra los
nodos de búsqueda y permite visualizar el recorrido y las decisiones que
determinan qué número puede colocarse en cada casilla.

## Objetivos

-   Resolver tableros de Sudoku de 16 × 16 con subcuadrículas de 4 × 4.
-   Aplicar las restricciones de fila, columna y bloque para calcular
    candidatos.
-   Comparar el orden de exploración de BFS y DFS.
-   Registrar los nodos, sus relaciones padre-hijo, profundidad y orden
    de visita.
-   Visualizar el árbol de búsqueda y explicar las decisiones paso a
    paso.

## Requisitos

-   Python 3.10 o posterior (se recomienda Python 3.11 o 3.12).
-   Windows, macOS o Linux.
-   No se requieren paquetes externos: el código utiliza módulos de la
    biblioteca estándar de Python.

## Estructura del sudoku

``` text
sudoku-bfs-dfs-16x16/
├── main/
│   ├── sudoku16.py
│   ├── visualizar_sudoku.py
│   ├── simulador_sudoku.py
│   └── simulador_explicado.py
├── README.md
└── Documentacion_Sudoku_BFS_DFS_16x16.docx
```

Los cuatro archivos Python deben permanecer juntos dentro de `main/`,
porque los programas importan módulos locales entre sí.

## Función de cada archivo

  -----------------------------------------------------------------------
  Archivo                             Descripción
  ----------------------------------- -----------------------------------
  `sudoku16.py`                       Contiene el modelo del problema,
                                      los nodos, las reglas del Sudoku,
                                      BFS, DFS y el registro CSV.

  `visualizar_sudoku.py`              Ejecuta ejemplos, permite cargar un
                                      Sudoku desde CSV y genera árboles
                                      en formato SVG.

  `simulador_sudoku.py`               Genera una página HTML interactiva
                                      para reproducir los registros de
                                      BFS y DFS.

  `simulador_explicado.py`            Añade al simulador la explicación
                                      de candidatos, restricciones y
                                      camino desde la raíz hasta el nodo
                                      actual.
  -----------------------------------------------------------------------

## Cómo ejecutar

1.  Descarga o clona este repositorio.

2.  Abre una terminal dentro de la carpeta `main/`.

3.  Comprueba que Python está disponible:

    ``` bash
    python --version
    ```

4.  Ejecuta el simulador explicado:

    ``` bash
    python simulador_explicado.py
    ```

5.  Selecciona una opción del menú:

    -   `1`: ejemplo original de 16 × 16.
    -   `2`: ejemplo con 32 casillas vacías.
    -   `3`: ejemplo con 48 casillas vacías.
    -   `4`: ejemplo con 64 casillas vacías.
    -   `5`: cargar un tablero propio desde un archivo CSV.

El programa ejecuta BFS y DFS, genera los registros y abre en el
navegador el archivo HTML interactivo. Los resultados se guardan en una
carpeta con marca de fecha y hora dentro de `main/resultados/`.

### Generar árboles SVG y probar ejemplos

También se puede ejecutar:

``` bash
python visualizar_sudoku.py
```

Este programa permite graficar los CSV existentes, ejecutar los
ejemplos, cargar un tablero CSV y generar los árboles `arbol_BFS.svg` y
`arbol_DFS.svg`.

### Ejecutar directamente los algoritmos

Para ejecutar el ejemplo incluido en el motor de búsqueda:

``` bash
python sudoku16.py
```

## Formato de los tableros

El tablero es una matriz de 16 filas y 16 columnas. Los números válidos
son del `1` al `16`; el valor `0` representa una casilla vacía. Cada
fila, columna y bloque de 4 × 4 debe contener los valores del 1 al 16
sin repetición.

Para cargar un tablero propio mediante la opción `5`:

-   El archivo debe ser CSV, con 16 filas y 16 columnas.
-   Cada celda debe contener un entero entre `0` y `16`.
-   No agregues encabezados ni etiquetas de fila o columna.
-   Guarda el archivo, por ejemplo, como `mi_sudoku.csv`, y proporciona
    su ruta cuando el programa la solicite.

Ejemplo de una fila CSV:

``` text
5,3,0,6,7,8,9,1,2,4,10,11,12,13,14,15
```

## ¿Cómo se construye la búsqueda?

Un nodo representa un estado completo del tablero. Para expandirlo, el
programa selecciona la primera casilla vacía en orden de lectura y
calcula sus candidatos:

\[ C = U - (F \\cup K \\cup B) \]

donde:

-   `U`: valores del 1 al 16.
-   `F`: valores presentes en la fila.
-   `K`: valores presentes en la columna.
-   `B`: valores presentes en el bloque de 4 × 4.
-   `C`: valores candidatos para la casilla.

Cada candidato genera un estado hijo. Si no hay candidatos, esa rama no
genera hijos y la búsqueda continúa con otro nodo pendiente.

### BFS --- búsqueda en anchura

BFS utiliza una cola FIFO (*First In, First Out*). Extrae primero el
nodo que lleva más tiempo esperando y explora el árbol por niveles.

### DFS --- búsqueda en profundidad

DFS utiliza una pila LIFO (*Last In, First Out*). Extrae el último nodo
agregado y profundiza en esa rama antes de regresar a otras
alternativas.

Ambos algoritmos usan las mismas reglas para generar candidatos; la
diferencia es el orden en que extraen y exploran los nodos.

## Archivos de resultados

Las ejecuciones generan, entre otros, estos archivos:

-   `nodos_BFS.csv` y `nodos_DFS.csv`: registros de los nodos.
-   `arbol_BFS.svg` y `arbol_DFS.svg`: representaciones gráficas de los
    árboles.
-   `sudoku_inicial.csv`: tablero de entrada.
-   `solucion_BFS.csv` y `solucion_DFS.csv`: soluciones encontradas,
    cuando existen.

Las columnas de los registros de nodos son:

  -----------------------------------------------------------------------
  Columna                             Significado
  ----------------------------------- -----------------------------------
  `id`                                Identificador del nodo.

  `padre`                             Identificador del nodo padre.

  `profundidad`                       Nivel del nodo en el árbol.

  `fila`, `columna`                   Coordenadas de la casilla
                                      modificada, desde 1.

  `valor`                             Número asignado.

  `orden_visita`                      Orden en que se visitó el nodo.

  `estado`                            Estado del nodo: pendiente,
                                      expandido, hoja, solución o límite.
  -----------------------------------------------------------------------

## Consideraciones y limitaciones

-   La selección de casilla es fija: se toma la primera casilla vacía en
    orden de lectura.
-   Los ejemplos no garantizan que el Sudoku tenga una única solución.
-   BFS puede requerir mucha memoria porque mantiene estados pendientes
    en su cola.
-   La búsqueda tiene límites configurados para evitar ejecuciones
    excesivamente grandes. Si se alcanza el límite, el resultado es
    **búsqueda incompleta**; no significa que el Sudoku no tenga
    solución.
-   El tiempo de ejecución depende del equipo y de la estructura del
    tablero.
-   Para comparar BFS y DFS, utiliza el mismo tablero y las mismas
    condiciones de ejecución.

## Repositorio de referencia

La implementación toma como referencia conceptual el proyecto
[sudoku-uninformed-search](https://github.com/jderrickguarin/sudoku-uninformed-search).
El código de este repositorio es una adaptación para tableros de 16 × 16
y para el registro y visualización de la búsqueda.****
