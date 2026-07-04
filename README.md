# Minería de Datos - Tarea 6

Repositorio desarrollado para la actividad de agrupamiento de propiedades utilizando **Python**, **Pandas**, **Matplotlib** y el algoritmo **K-Means**.

El objetivo principal de la actividad es realizar un análisis exploratorio del dataset, aplicar clustering sobre las variables numéricas y comparar agrupamientos con 2, 3 y 4 clusters.

## Dataset utilizado

El archivo utilizado es:

```text
Propiedades_Precios.xlsx
```

El dataset contiene información de propiedades, incluyendo variables como precio, cantidad de dormitorios, baños, superficie, año de construcción, código postal, latitud y longitud.

## Estructura del proyecto

```text
.
├── Propiedades_Precios.xlsx
├── eda1.py
├── eda2.py
├── eda3.py
├── eda4.py
├── images/
│   ├── eda3_comparacion_de_clusters_usando_silhouette_score.png
│   ├── eda4_k2.png
│   ├── eda4_k3.png
│   └── ieda4_k4.png
└── README.md
```

## Actividad 1: Análisis exploratorio de datos

**Archivo:** [`eda1.py`](eda1.py)

En esta primera parte se realizó una revisión general del dataset para conocer su estructura, cantidad de registros, columnas, tipos de datos, valores nulos, registros duplicados y posibles valores atípicos.

### Resumen general del dataset

- Cantidad de registros: **21.613**
- Cantidad de columnas: **19**
- Variables numéricas: **18**
- Variable de fecha: **1**

### Hallazgos principales

#### 1. No existen valores nulos

Se revisaron todas las columnas del dataset y no se encontraron valores vacíos.

- Cantidad de valores nulos: **0**

Esto significa que no fue necesario eliminar registros o completar datos faltantes.

#### 2. No existen registros duplicados

Se verificó la existencia de registros repetidos utilizando `duplicated()`.

- Cantidad de registros duplicados: **0**

Esto indica que cada registro del dataset corresponde a una propiedad distinta.

#### 3. Existen valores atípicos en algunas variables

Se utilizó el método IQR para detectar valores atípicos en las variables numéricas. Las variables con mayor cantidad de outliers fueron:

| Variable | Cantidad de valores atípicos |
|---|---:|
| `superficietotal_pies2` | 2.425 |
| `vistas` | 2.124 |
| `calificacion` | 1.911 |
| `precio` | 1.146 |
| `ano_renovacion` | 914 |

Uno de los hallazgos más importantes es que la variable `superficietotal_pies2` presenta una gran cantidad de valores atípicos, lo que puede afectar la visualización de los datos y el resultado del agrupamiento.

## Actividad 2: Agrupamiento con K-Means

**Archivo:** [`eda2.py`](eda2.py)

En esta etapa se desarrolló un código Python para aplicar el algoritmo **K-Means** sobre el dataset.

El procedimiento realizado fue:

1. Cargar el archivo Excel.
2. Seleccionar las variables numéricas.
3. Realizar un análisis descriptivo de las variables.
4. Escalar los datos con `StandardScaler`.
5. Aplicar K-Means usando 3 clusters.
6. Revisar la cantidad de registros por cluster.
7. Calcular el promedio de las variables por cluster.

### Variables utilizadas

Se utilizaron las variables numéricas del dataset, entre ellas:

- `precio`
- `nro_domitorios`
- `nro_banos`
- `superficieliving_pies2`
- `superficietotal_pies2`
- `nro_pisos`
- `vista_al_mar`
- `vistas`
- `estado`
- `calificacion`
- `ano_construccion`
- `ano_renovacion`
- `latitud`
- `longitud`

### Resultado con 3 clusters

| Cluster | Cantidad de registros |
|---:|---:|
| 0 | 7.586 |
| 1 | 11.670 |
| 2 | 2.357 |

De acuerdo con los promedios obtenidos, el cluster 2 agrupa propiedades con mayor precio promedio, mayor cantidad de dormitorios, más baños y mayor superficie habitable. En cambio, el cluster 1 agrupa propiedades con valores promedio más bajos.

## Actividad 3: Comparación con 2, 3 y 4 clusters

**Archivo:** [`eda3.py`](eda3.py)

En esta parte se compararon agrupamientos usando **2, 3 y 4 clusters**. Para evaluar los resultados se utilizaron dos métricas:

- **Inertia:** mide la suma de las distancias internas de los puntos hacia sus centros.
- **Silhouette Score:** permite medir qué tan bien separados están los clusters.

### Resultados obtenidos

| Cantidad de clusters | Inertia | Silhouette Score |
|---:|---:|---:|
| 2 | 320846.34 | 0.1938 |
| 3 | 292435.35 | 0.1626 |
| 4 | 269306.84 | 0.1565 |

### Gráfico de comparación

![Comparación de clusters usando Silhouette Score](images/eda3_comparacion_de_clusters_usando_silhouette_score.png)

### Elección del mejor agrupamiento

Se eligió el agrupamiento con **2 clusters**, ya que obtuvo el mayor valor de **Silhouette Score**.

Aunque la inercia disminuye al aumentar la cantidad de clusters, esto es esperable en K-Means y no significa necesariamente que el agrupamiento sea mejor. En este caso, el modelo con 2 clusters tiene una mejor separación entre grupos según el Silhouette Score.

Además, al utilizar 4 clusters aparece un grupo muy pequeño de solo **163 registros**, lo que puede indicar que el algoritmo está separando un conjunto muy específico de datos, posiblemente influenciado por valores atípicos.

Por estas razones, se considera que el agrupamiento con **2 clusters** es el más adecuado para este dataset.

## Actividad 4: Visualización de los grupos

**Archivo:** [`eda4.py`](eda4.py)

En esta actividad se generaron gráficos de dispersión para visualizar los grupos creados por K-Means usando 2, 3 y 4 clusters.

En los gráficos:

- El eje X representa la variable `superficietotal_pies2`.
- El eje Y representa la variable `precio`.
- Cada color representa un cluster diferente.

### Gráfico con 2 clusters

![Agrupamiento K-Means con 2 clusters](images/eda4_k2.png)

### Gráfico con 3 clusters

![Agrupamiento K-Means con 3 clusters](images/eda4_k3.png)

### Gráfico con 4 clusters

![Agrupamiento K-Means con 4 clusters](images/eda4_k4.png)

### Descripción de los gráficos

Los gráficos permiten observar visualmente cómo K-Means separa las propiedades según su superficie total y precio.

En el gráfico con **2 clusters** se aprecia una separación más simple y general de las propiedades. Esta opción fue seleccionada porque obtuvo el mejor Silhouette Score.

En los gráficos con **3 y 4 clusters** se observa una división más detallada de los datos, pero no necesariamente mejora la separación visual de los grupos. Además, con 4 clusters aparece un grupo pequeño, lo que puede estar relacionado con valores atípicos.

También se observa que existen propiedades con precios o superficies muy superiores al resto, lo que hace que la mayoría de los puntos se concentren en una zona del gráfico.

## Conclusión

A través del análisis exploratorio se pudo conocer la estructura del dataset y detectar que no existen valores nulos ni registros duplicados. Sin embargo, sí existen valores atípicos en variables como superficie total, precio y vistas.

Luego se aplicó el algoritmo K-Means para realizar agrupamiento de propiedades. Se compararon modelos con 2, 3 y 4 clusters, y se seleccionó el modelo con **2 clusters** porque obtuvo el mejor Silhouette Score.

Finalmente, mediante gráficos de dispersión se pudo visualizar la forma en que los grupos se distribuyen considerando la superficie total y el precio de las propiedades.

## Requisitos

Para ejecutar los scripts se requiere tener instalado Python y las siguientes librerías:

```bash
pip install pandas matplotlib scikit-learn openpyxl
```

## Ejecución

Los archivos se pueden ejecutar desde la terminal de la siguiente forma:

```bash
python eda1.py
python eda2.py
python eda3.py
python eda4.py
```
