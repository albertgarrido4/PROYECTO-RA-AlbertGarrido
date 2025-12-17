# 🏆 Proyecto RA1: Análisis de Jugadores de Fútbol

## 📋 Descripción del Proyecto

Este proyecto implementa un flujo completo de **análisis y procesamiento de datos** utilizando un dataset de jugadores de fútbol profesional. Se desarrollan dos pipelines ETL paralelos:

-  Procesamiento con **Pandas**
-  Procesamiento con **PySpark**

Ambos culminan en la creación de un **Data Warehouse** con modelo dimensional en **SQLite**.

---

## 👤 Autor

- **Nombre:** Albert Garrido
- **Fecha:** Diciembre 2025


---

## 📁 Estructura del Proyecto

```
PROYECTO-RA-AlbertGarrido/
│
├── 📂 data/
│   ├── futbol_players.csv          # Dataset original (datos sucios)
│   └── futbol_players_limpio.csv   # Dataset procesado (generado por Pandas)
│
├── 📂 notebooks/
│   ├── 01_pandas.ipynb             # ETL completo con Pandas
│   └── 02_pyspark.ipynb            # ETL completo con PySpark
│
├── 📂 warehouse/
│   ├── modelo_datawarehouse_pandas.sql    # DDL del modelo Pandas
│   ├── modelo_datawarehouse_pyspark.sql   # DDL del modelo PySpark
│   ├── warehouse_pandas.db                # Base de datos SQLite (Pandas)
│   └── warehouse_pyspark.db               # Base de datos SQLite (PySpark)
│
├── 🐳 Dockerfile                   # Configuración Docker
├── 🐳 docker-compose.yml           # Orquestación de contenedores
├── 📋 requirements.txt             # Dependencias Python
└── 📖 README.md                    # Documentación principal
```

---

## 🛠️ Herramientas Utilizadas

| Herramienta | Versión | Uso |
|-------------|---------|-----|
| Python | 3.10+ | Lenguaje principal |
| Pandas | 2.0+ | Procesamiento de datos |
| PySpark | 3.5+ | Procesamiento distribuido |
| SQLite | 3.x | Data Warehouse |
| Jupyter Notebook | - | Notebooks interactivos |
| Docker | 24.0+ | Contenerización |

---

## 📊 Dataset: Jugadores de Fútbol

### Descripción
Dataset con **+10,500 registros** de jugadores de fútbol profesional con información de:

- Datos personales (nombre, edad, nacionalidad)
- Información deportiva (club, liga, posición)
- Estadísticas (goles, asistencias, partidos)
- Valoración (overall, potencial, valor de mercado)
- Atributos (ritmo, tiro, pase, regate, defensa, físico)

### Características de los Datos Sucios
El dataset original incluye intencionalmente:
- Valores nulos: `N/A`, `null`, `None`, `?`, `-`
- Formatos inconsistentes: `1.85m`, `185cm`, `185`
- Valores erróneos: `-1`, `ERROR`, `#N/A`
- Tipos mixtos: booleanos como `True`, `1`, `Si`, `Y`

---

## � FASE 1: Procesamiento con Pandas (01_pandas.ipynb)

### 🎯 Objetivos de la Fase Pandas

Pandas es una librería de Python especializada en análisis y manipulación de datos estructurados. En este proyecto se utiliza para:

1. **Exploración inicial** del dataset
2. **Limpieza exhaustiva** de datos sucios
3. **Transformación** y creación de nuevas variables
4. **Construcción** del modelo dimensional
5. **Carga** en SQLite Data Warehouse

### 📥 1.1 Exploración y Análisis Inicial

**Librerías utilizadas:**
```python
import pandas as pd
import numpy as np
import sqlite3
from sqlalchemy import create_engine
```

**Carga del dataset:**
```python
df_raw = pd.read_csv('../data/futbol_players.csv')
```

**Análisis exploratorio realizado:**

1. **Dimensiones del dataset:**
   - Número de filas y columnas: `df_raw.shape`
   - Tamaño: 10,500 registros × 32 columnas

2. **Tipos de datos:**
   - Usando `df_raw.info()` identificamos tipos inconsistentes
   - Muchas columnas numéricas leídas como `object` por valores sucios

3. **Valores faltantes:**
   - Detección con `df_raw.isnull().sum()`
   - Identificación de valores "sucios" (`N/A`, `?`, `null`, etc.)
   - Análisis de porcentaje de nulos por columna

4. **Duplicados:**
   - Búsqueda con `df_raw.duplicated().sum()`
   - Identificación de registros repetidos

5. **Estadísticas descriptivas:**
   - `df_raw.describe()` para columnas numéricas
   - Detección de outliers y valores fuera de rango

### 🧹 1.2 Limpieza Avanzada de Datos (8 Técnicas)

**Técnica 1: Detección de Valores Especiales**
```python
VALORES_SUCIOS = ['N/A', 'null', 'NULL', 'None', '?', '-', '', 
                   'Unknown', 'ERROR', '#N/A', 'missing', 
                   'undefined', '-1', 'nan']

# Reemplazar valores sucios por NaN
for col in df.columns:
    df[col] = df[col].replace(VALORES_SUCIOS, np.nan)
```
**Justificación:** Estandarizar representaciones de datos faltantes para tratamiento consistente.

**Técnica 2: Normalización de Texto**
```python
columnas_texto = ['nombre', 'club', 'liga', 'posicion', ...]
for col in columnas_texto:
    df[col] = df[col].astype(str).str.strip().str.title()
```
**Justificación:** Eliminar espacios extra y unificar capitalización para comparaciones.

**Técnica 3: Conversión Segura de Tipos**
```python
columnas_numericas = ['edad', 'overall', 'goles', ...]
for col in columnas_numericas:
    df[col] = pd.to_numeric(df[col], errors='coerce')
```
**Justificación:** Convertir tipos de forma segura, colocando NaN donde falla la conversión.

**Técnica 4: Normalización de Unidades**
```python
# Altura a centímetros
df['altura'] = df['altura'].apply(limpiar_altura)  # 1.85m → 185cm

# Peso a kilogramos
df['peso'] = df['peso'].apply(limpiar_peso)  # 85kg, 85 → 85
```
**Justificación:** Estandarizar unidades para cálculos matemáticos correctos.

**Técnica 5: Normalización de Fechas**
```python
df['fecha_nacimiento'] = pd.to_datetime(df['fecha_nacimiento'], 
                                        errors='coerce',
                                        format='mixed')
```
**Justificación:** Convertir a tipo datetime para operaciones temporales.

**Técnica 6: Imputación Inteligente**
```python
# Numéricos: MEDIANA (robusta a outliers)
for col in columnas_numericas:
    mediana = df[col].median()
    df[col] = df[col].fillna(mediana)

# Categóricos: Valor por defecto
for col in columnas_texto:
    df[col] = df[col].fillna('Desconocido')
```
**Justificación:** Mediana es robusta ante outliers; 'Desconocido' indica explícitamente datos faltantes.

**Técnica 7: Escalado Min-Max (Normalización 0-1)**
```python
for col in columnas_escalar:
    col_min = df[col].min()
    col_max = df[col].max()
    df[col + '_scaled'] = (df[col] - col_min) / (col_max - col_min)
```
**Justificación:** Normalizar a [0,1] facilita comparaciones entre variables de diferentes escalas.

**Técnica 8: Eliminación de Duplicados**
```python
df = df.drop_duplicates()
```
**Justificación:** Evitar sesgo en estadísticas causado por registros repetidos.

### 🔄 1.3 Transformación y Enriquecimiento

**Creación de Columnas Derivadas:**

1. **Categoría de Edad:**
```python
def categorizar_edad(edad):
    if edad < 21: return 'Joven'
    elif edad < 28: return 'Prime'
    elif edad < 33: return 'Veterano'
    else: return 'Leyenda'

df['categoria_edad'] = df['edad'].apply(categorizar_edad)
```

2. **Rating Normalizado:**
```python
df['rating_normalizado'] = (df['overall'] / 10).round(1)
```

3. **Margen de Mejora:**
```python
df['margen_mejora'] = df['potencial'] - df['overall']
```

4. **Goles por Partido:**
```python
df['goles_por_partido'] = (df['goles'] / 
                            df['partidos_jugados'].replace(0, 1)).round(2)
```

5. **Categoría de Valor de Mercado:**
```python
def categorizar_valor(valor):
    if valor < 5: return 'Bajo'
    elif valor < 30: return 'Medio'
    elif valor < 80: return 'Alto'
    else: return 'Élite'

df['categoria_valor'] = df['valor_mercado_millones'].apply(categorizar_valor)
```

6. **Índice de Rendimiento:**
```python
df['indice_rendimiento'] = df[['ritmo', 'tiro', 'pase', 
                                'regate', 'defensa', 'fisico']].mean(axis=1)
```

7. **Tipo de Jugador:**
```python
def tipo_jugador(posicion):
    if posicion in ['GK']: return 'Portero'
    elif posicion in ['CB', 'LB', 'RB']: return 'Defensa'
    elif posicion in ['CDM', 'CM', 'CAM']: return 'Centrocampista'
    elif posicion in ['LW', 'RW', 'ST']: return 'Atacante'
    else: return 'Otro'

df['tipo_jugador'] = df['posicion'].apply(tipo_jugador)
```

### 🏗️ 1.4 Construcción del Modelo Dimensional

**Paso 1: Crear Dimensión Nacionalidad**
```python
dim_nacionalidad = df[['nacionalidad']].drop_duplicates().reset_index(drop=True)
dim_nacionalidad['id_nacionalidad'] = dim_nacionalidad.index + 1
dim_nacionalidad.columns = ['nombre_pais', 'id_nacionalidad']
```

**Paso 2: Crear Dimensión Club**
```python
dim_club = df[['club', 'liga']].drop_duplicates().reset_index(drop=True)
dim_club['id_club'] = dim_club.index + 1
dim_club = dim_club[['id_club', 'club', 'liga']]
dim_club.columns = ['id_club', 'nombre_club', 'nombre_liga']
```

**Paso 3: Crear Dimensión Posición**
```python
dim_posicion = df[['posicion', 'tipo_jugador']].drop_duplicates()
dim_posicion['id_posicion'] = dim_posicion.index + 1
dim_posicion.columns = ['codigo_posicion', 'tipo_jugador', 'id_posicion']
```

**Paso 4: Crear Dimensión Jugador**
```python
dim_jugador = df[['nombre', 'edad', 'categoria_edad', 'altura', 'peso',
                   'pie_dominante', 'fecha_nacimiento', 
                   'internacional']].drop_duplicates()
dim_jugador['id_jugador'] = dim_jugador.index + 1
```

**Paso 5: Crear Tabla de Hechos con Joins**
```python
# Hacer merge con dimensiones para obtener IDs
fact = df.merge(dim_nacionalidad, left_on='nacionalidad', 
                right_on='nombre_pais', how='left')
fact = fact.merge(dim_club, left_on=['club', 'liga'], 
                  right_on=['nombre_club', 'nombre_liga'], how='left')
fact = fact.merge(dim_posicion, left_on=['posicion', 'tipo_jugador'], 
                  right_on=['codigo_posicion', 'tipo_jugador'], how='left')
fact = fact.merge(dim_jugador, on=['nombre', 'edad', ...], how='left')

# Seleccionar solo columnas necesarias
fact_estadisticas = fact[['id_jugador', 'id_nacionalidad', 'id_club', 
                          'id_posicion', 'overall', 'potencial', 
                          'valor_mercado_millones', 'goles', ...]]
```

### 💾 1.5 Carga en SQLite (Pandas)

```python
# Crear conexión a SQLite
db_path = '../warehouse/warehouse_pandas.db'
engine = create_engine(f'sqlite:///{db_path}')

# Cargar dimensiones
dim_nacionalidad.to_sql('dim_nacionalidad', engine, 
                        if_exists='replace', index=False)
dim_club.to_sql('dim_club', engine, if_exists='replace', index=False)
dim_posicion.to_sql('dim_posicion', engine, if_exists='replace', index=False)
dim_jugador.to_sql('dim_jugador', engine, if_exists='replace', index=False)

# Cargar tabla de hechos
fact_estadisticas.to_sql('fact_estadisticas', engine, 
                         if_exists='replace', index=False)

print(f"✅ Data Warehouse creado: {db_path}")
```

**Ventajas del enfoque Pandas:**
- ✅ Sintaxis intuitiva y fácil de aprender
- ✅ Excelente para datasets que caben en memoria
- ✅ Gran ecosistema de librerías compatibles
- ✅ Ideal para análisis exploratorio rápido
- ✅ Documentación extensa y comunidad activa

**Limitaciones:**
- ⚠️ Limitado por la RAM disponible
- ⚠️ Procesamiento single-threaded (no paralelo)
- ⚠️ No escalable a grandes volúmenes (>1GB)

---

## ⚡ FASE 2: Procesamiento con PySpark (02_pyspark.ipynb)

### 🎯 Objetivos de la Fase PySpark

PySpark es la interfaz Python de Apache Spark, un motor de procesamiento distribuido diseñado para Big Data. En este proyecto se utiliza para:

1. **Demostrar** procesamiento distribuido en el mismo dataset
2. **Aplicar** transformaciones con Spark DataFrame API
3. **Utilizar** Window Functions avanzadas
4. **Construir** el mismo modelo dimensional
5. **Comparar** rendimiento y sintaxis vs Pandas

### ⚙️ 2.1 Configuración de SparkSession

```python
from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

# Crear SparkSession
spark = SparkSession.builder \
    .appName("Proyecto_RA1_Futbol_ETL") \
    .config("spark.driver.memory", "4g") \
    .config("spark.executor.memory", "4g") \
    .getOrCreate()

# Configurar nivel de log para reducir ruido
spark.sparkContext.setLogLevel("ERROR")
```

**Parámetros importantes:**
- `appName`: Identificador de la aplicación
- `spark.driver.memory`: Memoria para el driver (4GB)
- `spark.executor.memory`: Memoria para executors
- Log level: `ERROR` para ver solo errores críticos

### 📥 2.2 Carga y Exploración con Spark

```python
# Cargar dataset
df_raw = spark.read.csv(
    '../data/futbol_players.csv',
    header=True,
    inferSchema=True,  # Inferir tipos automáticamente
    encoding='utf-8'
)

# Ver esquema
df_raw.printSchema()

# Contar registros
print(f"Total registros: {df_raw.count()}")

# Mostrar primeras filas
df_raw.show(10, truncate=False)
```

**Diferencias con Pandas:**
- Spark usa **lazy evaluation** (no ejecuta hasta acción)
- `.show()` es acción, `.select()` es transformación
- Esquema se define explícitamente o se infiere

### 🔄 2.3 Transformaciones con Spark

**Transformación 1: Limpieza de Valores Sucios**
```python
VALORES_SUCIOS = ['N/A', 'null', 'NULL', 'None', '?', '-', 
                   'Unknown', 'ERROR', '#N/A']

def limpiar_columna_texto(df, columna):
    condicion = col(columna).isNull()
    for valor in VALORES_SUCIOS:
        condicion = condicion | (trim(col(columna)) == valor)
    return df.withColumn(columna, 
                         when(condicion, lit(None)).otherwise(col(columna)))

# Aplicar a todas las columnas de texto
columnas_texto = ['nombre', 'club', 'liga', 'nacionalidad', ...]
for col_name in columnas_texto:
    df = limpiar_columna_texto(df, col_name)
```

**Transformación 2: Imputación de Nulos**
```python
# Calcular medianas para imputación
medianas = {}
for col_name in columnas_numericas:
    med = df.approxQuantile(col_name, [0.5], 0.01)
    if med:
        medianas[col_name] = med[0]

# Imputar numéricas con mediana
for col_name, mediana in medianas.items():
    df = df.withColumn(col_name, coalesce(col(col_name), lit(mediana)))

# Imputar texto con 'Desconocido'
for col_name in columnas_texto:
    df = df.withColumn(col_name, coalesce(col(col_name), lit('Desconocido')))
```

**Transformación 3: Creación de Columnas Derivadas**
```python
# Categoría de edad
df = df.withColumn('categoria_edad',
    when(col('edad') < 21, 'Joven')
    .when(col('edad') < 28, 'Prime')
    .when(col('edad') < 33, 'Veterano')
    .otherwise('Leyenda'))

# Margen de mejora
df = df.withColumn('margen_mejora', col('potencial') - col('overall'))

# Goles por partido
df = df.withColumn('goles_por_partido',
    round(col('goles') / 
          when(col('partidos_jugados') == 0, 1)
          .otherwise(col('partidos_jugados')), 2))

# Índice de rendimiento
df = df.withColumn('indice_rendimiento',
    round((col('ritmo') + col('tiro') + col('pase') + 
           col('regate') + col('defensa') + col('fisico')) / 6, 1))
```

**Transformación 4: Window Functions (Ranking)**
```python
from pyspark.sql.window import Window

# Ranking de jugadores por overall dentro de cada tipo de jugador
window_spec = Window.partitionBy('tipo_jugador').orderBy(col('overall').desc())

# Añadir columna de ranking
df_ranked = df.withColumn('rank', dense_rank().over(window_spec))

# Mostrar top 3 por tipo de jugador
df_ranked.filter(col('rank') <= 3).select(
    'nombre', 'tipo_jugador', 'overall', 'rank'
).orderBy('tipo_jugador', 'rank').show()
```

**Transformación 5: Agregaciones con GroupBy**
```python
# Estadísticas por liga
stats_liga = df.groupBy('liga').agg(
    count('*').alias('num_jugadores'),
    round(avg('overall'), 2).alias('avg_overall'),
    round(avg('valor_mercado'), 2).alias('avg_valor'),
    sum('goles').alias('total_goles'),
    max('overall').alias('max_overall'),
    min('overall').alias('min_overall')
).orderBy(col('avg_overall').desc())

stats_liga.show(10, truncate=False)
```

### 🏗️ 2.4 Construcción del Modelo Dimensional (Spark)

**Crear Dimensiones:**

```python
# Dimensión Nacionalidad
dim_nacionalidad = df.select('nacionalidad').distinct()
dim_nacionalidad = dim_nacionalidad.withColumn(
    'id_nacionalidad', monotonically_increasing_id() + 1
).withColumnRenamed('nacionalidad', 'nombre_pais')

# Dimensión Club
dim_club = df.select('club', 'liga').distinct()
dim_club = dim_club.withColumn(
    'id_club', monotonically_increasing_id() + 1
).select('id_club', 
         col('club').alias('nombre_club'), 
         col('liga').alias('nombre_liga'))

# Dimensión Posición
dim_posicion = df.select('posicion', 'tipo_jugador').distinct()
dim_posicion = dim_posicion.withColumn(
    'id_posicion', monotonically_increasing_id() + 1
).select('id_posicion', 
         col('posicion').alias('codigo_posicion'), 
         'tipo_jugador')

# Dimensión Jugador
dim_jugador = df.select('nombre', 'edad', 'categoria_edad', 
                         'altura', 'peso', 'pie_dominante',
                         'fecha_nacimiento', 'internacional').distinct()
dim_jugador = dim_jugador.withColumn(
    'id_jugador', monotonically_increasing_id() + 1
)
```

**Crear Tabla de Hechos con Joins:**

```python
# Join para obtener IDs de dimensiones
fact = df.join(dim_nacionalidad, 
               df.nacionalidad == dim_nacionalidad.nombre_pais, 
               'left')
fact = fact.join(dim_club, 
                 (df.club == dim_club.nombre_club) & 
                 (df.liga == dim_club.nombre_liga), 
                 'left')
fact = fact.join(dim_posicion, 
                 (df.posicion == dim_posicion.codigo_posicion) & 
                 (df.tipo_jugador == dim_posicion.tipo_jugador), 
                 'left')
fact = fact.join(dim_jugador, 
                 (df.nombre == dim_jugador.nombre) & 
                 (df.edad == dim_jugador.edad), 
                 'left')

# Seleccionar columnas finales
fact_estadisticas = fact.select(
    'id_jugador', 'id_nacionalidad', 'id_club', 'id_posicion',
    'overall', 'potencial', 'margen_mejora',
    'valor_mercado_millones', 'salario_semanal_miles',
    'partidos_jugados', 'goles', 'asistencias',
    'tarjetas_amarillas', 'tarjetas_rojas',
    'ritmo', 'tiro', 'pase', 'regate', 'defensa', 'fisico',
    'indice_rendimiento', 'goles_por_partido', 'categoria_valor'
)
```

### 💾 2.5 Carga en SQLite (PySpark)

```python
# Convertir Spark DataFrames a Pandas
dim_nacionalidad_pd = dim_nacionalidad.toPandas()
dim_club_pd = dim_club.toPandas()
dim_posicion_pd = dim_posicion.toPandas()
dim_jugador_pd = dim_jugador.toPandas()
fact_estadisticas_pd = fact_estadisticas.toPandas()

# Crear conexión SQLite
import sqlite3
db_path = '../warehouse/warehouse_pyspark.db'
conn = sqlite3.connect(db_path)

# Cargar en SQLite usando Pandas
dim_nacionalidad_pd.to_sql('dim_nacionalidad', conn, 
                           if_exists='replace', index=False)
dim_club_pd.to_sql('dim_club', conn, if_exists='replace', index=False)
dim_posicion_pd.to_sql('dim_posicion', conn, 
                       if_exists='replace', index=False)
dim_jugador_pd.to_sql('dim_jugador', conn, 
                      if_exists='replace', index=False)
fact_estadisticas_pd.to_sql('fact_estadisticas', conn, 
                            if_exists='replace', index=False)

conn.close()
print(f"✅ Data Warehouse PySpark creado: {db_path}")

# Cerrar SparkSession
spark.stop()
```

**Ventajas del enfoque PySpark:**
- ✅ Procesamiento distribuido y paralelo
- ✅ Escalable a datasets masivos (TB/PB)
- ✅ Lazy evaluation (optimización automática)
- ✅ Window Functions avanzadas
- ✅ Integración con Hadoop ecosystem
- ✅ Soporte para SQL nativo

**Limitaciones:**
- ⚠️ Overhead mayor para datasets pequeños
- ⚠️ Curva de aprendizaje más pronunciada
- ⚠️ Debugging más complejo
- ⚠️ Requiere JVM (Java Virtual Machine)

> 💡 **Nota importante:** A diferencia de Pandas, PySpark **NO genera un CSV limpio intermedio** (`futbol_players_limpio.csv`). Esto es intencional debido a la **Lazy Evaluation** de Spark:
> - Las transformaciones se acumulan en un plan de ejecución optimizado
> - Guardar archivos intermedios forzaría la ejecución y añadiría I/O innecesario
> - En Big Data real (TB/PB), esto sería muy ineficiente
> - El flujo va directo: **Dataset sucio → Transformaciones en memoria → SQLite**

---

## 🔄 EXPLICACIÓN DETALLADA DEL PROCESO ETL

### 📥 EXTRACCIÓN (Extract)

**¿Qué es la Extracción?**

La extracción es el proceso de obtener datos de una o múltiples fuentes. En este proyecto:

**Fuente de datos:**
- **Archivo:** `data/futbol_players.csv`
- **Formato:** CSV (Comma-Separated Values)
- **Tamaño:** 10,500 registros × 32 columnas
- **Codificación:** UTF-8

**Proceso de extracción en Pandas:**
```python
df_raw = pd.read_csv('../data/futbol_players.csv', 
                     encoding='utf-8',
                     low_memory=False)  # Para columnas con tipos mixtos
```

**Proceso de extracción en PySpark:**
```python
df_raw = spark.read.csv('../data/futbol_players.csv',
                        header=True,
                        inferSchema=True,
                        encoding='utf-8')
```

**Análisis inicial (Profile del dataset):**

1. **Estructura:**
   - 32 columnas originales
   - Tipos de datos mixtos
   - Valores nulos presentes

2. **Calidad de datos:**
   - ~15% de valores sucios detectados
   - Formatos inconsistentes en altura/peso
   - Fechas en múltiples formatos

3. **Integridad:**
   - Duplicados encontrados: ~2%
   - Registros completos: ~60%
   - Registros parciales: ~40%

### 🔄 TRANSFORMACIÓN (Transform)

**¿Qué es la Transformación?**

Es el proceso de limpiar, normalizar, enriquecer y estructurar los datos extraídos para que sean útiles para el análisis. Este es el paso más complejo del ETL.

**Operaciones Principales Aplicadas en el Proyecto:**

1. **Limpieza:** Reemplazo de valores sucios por NULL
2. **Normalización:** Altura/peso a unidades estándar, fechas a datetime
3. **Imputación:** Mediana para numéricos, 'Desconocido' para categóricos
4. **Deduplicación:** Eliminación de registros repetidos
5. **Enriquecimiento:** Creación de 7 columnas derivadas
6. **Agregación:** GroupBy para estadísticas por liga/posición
7. **Escalado:** Min-Max normalizado a [0,1]
8. **Dimensionalización:** Construcción de modelo estrella (4 dims + 1 fact)
9. **Joins:** Unión de dimensiones con tabla de hechos

**Comparación de Sintaxis: Pandas vs PySpark**

| Operación | Pandas | PySpark |
|-----------|--------|---------|
| **Filtrado** | `df[df['edad'] > 25]` | `df.filter(col('edad') > 25)` |
| **Selección** | `df[['nombre', 'edad']]` | `df.select('nombre', 'edad')` |
| **Creación columna** | `df['nueva'] = df['a'] + df['b']` | `df.withColumn('nueva', col('a') + col('b'))` |
| **Renombrar** | `df.rename(columns={'old': 'new'})` | `df.withColumnRenamed('old', 'new')` |
| **Agregación** | `df.groupby('liga').agg({'overall': 'mean'})` | `df.groupBy('liga').agg(avg('overall'))` |
| **Join** | `pd.merge(df1, df2, on='key')` | `df1.join(df2, on='key')` |
| **Ordenar** | `df.sort_values('overall', ascending=False)` | `df.orderBy(col('overall').desc())` |
| **Fill NA** | `df.fillna(0)` | `df.fillna(0)` |
| **Drop NA** | `df.dropna()` | `df.dropna()` |

### 💾 CARGA (Load)

**¿Qué es la Carga?**

Es el proceso de escribir los datos transformados en el destino final (Data Warehouse).

**Destino:** SQLite Data Warehouse

**Proceso de Carga en Pandas:**

```python
from sqlalchemy import create_engine

# 1. Crear engine de SQLAlchemy
db_path = '../warehouse/warehouse_pandas.db'
engine = create_engine(f'sqlite:///{db_path}')

# 2. Cargar cada DataFrame como tabla
dim_nacionalidad.to_sql('dim_nacionalidad', engine, 
                        if_exists='replace', index=False)
dim_club.to_sql('dim_club', engine, if_exists='replace', index=False)
dim_posicion.to_sql('dim_posicion', engine, if_exists='replace', index=False)
dim_jugador.to_sql('dim_jugador', engine, if_exists='replace', index=False)
fact_estadisticas.to_sql('fact_estadisticas', engine, 
                         if_exists='replace', index=False)

print(f"✅ Data Warehouse creado: {db_path}")
```

**Proceso de Carga en PySpark:**

```python
import sqlite3

# Convertir Spark DataFrames a Pandas
dim_nacionalidad_pd = dim_nacionalidad.toPandas()
dim_club_pd = dim_club.toPandas()
dim_posicion_pd = dim_posicion.toPandas()
dim_jugador_pd = dim_jugador.toPandas()
fact_estadisticas_pd = fact_estadisticas.toPandas()

# Crear conexión SQLite
db_path = '../warehouse/warehouse_pyspark.db'
conn = sqlite3.connect(db_path)

# Cargar en SQLite usando Pandas
dim_nacionalidad_pd.to_sql('dim_nacionalidad', conn, 
                           if_exists='replace', index=False)
dim_club_pd.to_sql('dim_club', conn, if_exists='replace', index=False)
# ... (resto de tablas)

conn.close()
```

---

## �️ Diagrama del Flujo ETL

```
                        ┌──────────────────────┐
                        │  futbol_players.csv  │
                        │   (Dataset Sucio)    │
                        │   10,500 registros   │
                        └──────────┬───────────┘
                                   │
                 ┌─────────────────┴─────────────────┐
                 │                                   │
                 ▼                                   ▼
┌─────────────────────────────┐     ┌─────────────────────────────┐
│      FLUJO 1: PANDAS        │     │     FLUJO 2: PYSPARK        │
│      (01_pandas.ipynb)      │     │     (02_pyspark.ipynb)      │
├─────────────────────────────┤     ├─────────────────────────────┤
│  📥 EXTRACCIÓN              │     │  📥 EXTRACCIÓN              │
│  • pd.read_csv()            │     │  • spark.read.csv()         │
│                             │     │                             │
│  🔄 TRANSFORMACIÓN          │     │  🔄 TRANSFORMACIÓN          │
│  • 8 técnicas limpieza      │     │  • Limpieza con Spark       │
│  • 7 columnas derivadas     │     │  • 7 columnas derivadas     │
│  • Modelo dimensional       │     │  • Window Functions         │
│                             │     │  • Modelo dimensional       │
│  💾 CARGA                   │     │  💾 CARGA                   │
│  • SQLAlchemy + to_sql()    │     │  • toPandas() + to_sql()    │
└──────────────┬──────────────┘     └──────────────┬──────────────┘
               │                                   │
               ▼                                   ▼
┌─────────────────────────────┐     ┌─────────────────────────────┐
│   warehouse_pandas.db       │     │   warehouse_pyspark.db      │
│   (SQLite)                  │     │   (SQLite)                  │
├─────────────────────────────┤     ├─────────────────────────────┤
│  • dim_nacionalidad         │     │  • dim_nacionalidad         │
│  • dim_club                 │     │  • dim_club                 │
│  • dim_posicion             │     │  • dim_posicion             │
│  • dim_jugador              │     │  • dim_jugador              │
│  • fact_estadisticas        │     │  • fact_estadisticas        │
└─────────────────────────────┘     └─────────────────────────────┘
```

---

## �📐 Modelo Dimensional (Esquema en Estrella)

```
                    ┌──────────────────┐
                    │ dim_nacionalidad │
                    │──────────────────│
                    │ id_nacionalidad  │
                    │ nombre_pais      │
                    └────────┬─────────┘
                             │
       ┌─────────────────────┼─────────────────────┐
       │                     │                     │
┌──────┴───────┐    ┌────────┴────────┐    ┌──────┴───────┐
│  dim_club    │    │ fact_estadisticas│    │ dim_posicion │
│──────────────│    │─────────────────│    │──────────────│
│ id_club      │◄───┤ id_fact          │───►│ id_posicion  │
│ nombre_club  │    │ id_jugador       │    │ codigo_pos   │
│ nombre_liga  │    │ id_nacionalidad  │    │ tipo_jugador │
└──────────────┘    │ id_club          │    └──────────────┘
                    │ id_posicion      │
                    │ overall          │
                    │ potencial        │
                    │ valor_mercado    │
                    │ goles            │
                    │ asistencias      │
                    │ ...              │
                    └────────┬─────────┘
                             │
                    ┌────────┴─────────┐
                    │   dim_jugador    │
                    │──────────────────│
                    │ id_jugador       │
                    │ nombre           │
                    │ edad             │
                    │ categoria_edad   │
                    │ altura           │
                    │ peso             │
                    └──────────────────┘
```

---

## 📝 DDL de las Tablas (SQLite)

```sql
-- Dimensión: Nacionalidad
CREATE TABLE dim_nacionalidad (
    id_nacionalidad INTEGER PRIMARY KEY,
    nombre_pais TEXT NOT NULL
);

-- Dimensión: Club
CREATE TABLE dim_club (
    id_club INTEGER PRIMARY KEY,
    nombre_club TEXT NOT NULL,
    nombre_liga TEXT NOT NULL
);

-- Dimensión: Posición
CREATE TABLE dim_posicion (
    id_posicion INTEGER PRIMARY KEY,
    codigo_posicion TEXT NOT NULL,
    tipo_jugador TEXT NOT NULL
);

-- Dimensión: Jugador
CREATE TABLE dim_jugador (
    id_jugador INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL,
    edad INTEGER,
    categoria_edad TEXT,
    altura REAL,
    peso REAL,
    pie_dominante TEXT,
    fecha_nacimiento TEXT,
    internacional INTEGER
);

-- Tabla de Hechos: Estadísticas
CREATE TABLE fact_estadisticas (
    id_fact INTEGER PRIMARY KEY AUTOINCREMENT,
    id_jugador INTEGER,
    id_nacionalidad INTEGER,
    id_club INTEGER,
    id_posicion INTEGER,
    overall REAL,
    potencial REAL,
    margen_mejora REAL,
    valor_mercado_millones REAL,
    salario_semanal_miles REAL,
    partidos_jugados REAL,
    goles REAL,
    asistencias REAL,
    tarjetas_amarillas REAL,
    tarjetas_rojas REAL,
    ritmo REAL,
    tiro REAL,
    pase REAL,
    regate REAL,
    defensa REAL,
    fisico REAL,
    indice_rendimiento REAL,
    goles_por_partido REAL,
    categoria_valor TEXT,
    FOREIGN KEY (id_jugador) REFERENCES dim_jugador(id_jugador),
    FOREIGN KEY (id_nacionalidad) REFERENCES dim_nacionalidad(id_nacionalidad),
    FOREIGN KEY (id_club) REFERENCES dim_club(id_club),
    FOREIGN KEY (id_posicion) REFERENCES dim_posicion(id_posicion)
);
```

---

## 🔍 Consultas y Preguntas de Análisis

| Pregunta | Consulta SQL |
|----------|--------------|
| ¿Cuáles son los 10 mejores jugadores por overall? | `SELECT j.nombre, f.overall, c.nombre_club FROM fact_estadisticas f JOIN dim_jugador j ON f.id_jugador = j.id_jugador JOIN dim_club c ON f.id_club = c.id_club ORDER BY f.overall DESC LIMIT 10;` |
| ¿Cuál es el promedio de overall por liga? | `SELECT c.nombre_liga, AVG(f.overall) as avg_overall FROM fact_estadisticas f JOIN dim_club c ON f.id_club = c.id_club GROUP BY c.nombre_liga ORDER BY avg_overall DESC;` |
| ¿Qué nacionalidades tienen más jugadores? | `SELECT n.nombre_pais, COUNT(*) as total FROM fact_estadisticas f JOIN dim_nacionalidad n ON f.id_nacionalidad = n.id_nacionalidad GROUP BY n.nombre_pais ORDER BY total DESC LIMIT 10;` |
| ¿Cuáles son los máximos goleadores? | `SELECT j.nombre, f.goles, f.partidos_jugados FROM fact_estadisticas f JOIN dim_jugador j ON f.id_jugador = j.id_jugador ORDER BY f.goles DESC LIMIT 10;` |
| ¿Qué tipo de jugador tiene mejor valoración? | `SELECT p.tipo_jugador, AVG(f.overall) as avg_overall FROM fact_estadisticas f JOIN dim_posicion p ON f.id_posicion = p.id_posicion GROUP BY p.tipo_jugador ORDER BY avg_overall DESC;` |

---

## 🚀 Instrucciones de Ejecución

### 💻 Sin Docker (Local)

#### Requisitos previos:
- Python 3.10+
- Java 11+ (para PySpark)
- pip

#### Pasos:

```bash
# 1. Navegar al directorio del proyecto
cd PROYECTO-RA-AlbertGarrido

# 2. Crear entorno virtual
python -m venv venv
source venv/bin/activate  # Linux/Mac
# o
.\venv\Scripts\activate   # Windows

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Ejecutar Jupyter Notebook
jupyter notebook

# 5. Abrir y ejecutar los notebooks en orden:
#    - notebooks/01_pandas.ipynb
#    - notebooks/02_pyspark.ipynb
```

### 🐳 Con Docker

#### Requisitos previos:
- Docker Desktop instalado
- Docker Compose

#### Ejecutar:

```bash
# 1. Levantar contenedor
docker-compose up -d --build

# 2. Acceder a Jupyter Notebook
# Abrir navegador en: http://localhost:8888
# (sin token - configurado en docker-compose.yml)

# 3. Ejecutar notebooks en orden:
#    - 01_pandas.ipynb
#    - 02_pyspark.ipynb

# 4. Detener contenedor
docker-compose down
```

## 📊 Resultados Obtenidos

### Métricas del Dataset Procesado:
- **Total registros:** 10,500 jugadores
- **Columnas originales:** 32
- **Columnas finales:** 39 (con derivadas)
- **Valores sucios tratados:** ~15% del dataset

### Data Warehouse:
- **warehouse_pandas.db:** ~5 MB
- **warehouse_pyspark.db:** ~5 MB
- **Dimensiones:** 4 tablas
- **Hechos:** 1 tabla con 24 métricas

---

## 🎓 Conclusiones y Aprendizajes

### Técnicos:
1. **Limpieza de datos:** Importancia de identificar y tratar valores sucios antes del análisis
2. **Modelo dimensional:** El esquema estrella facilita consultas analíticas
3. **ETL robusto:** Un pipeline bien diseñado es reutilizable y mantenible
4. **PySpark vs Pandas:** Cada herramienta tiene su caso de uso óptimo

### Profesionales:
1. **Documentación:** Fundamental para la reproducibilidad
2. **Docker:** Garantiza consistencia entre entornos
3. **Control de versiones:** Git para tracking de cambios
4. **Estructura de proyecto:** Organización clara facilita colaboración

---

## 📚 Referencias

- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [PySpark Documentation](https://spark.apache.org/docs/latest/api/python/)
- [SQLite Documentation](https://www.sqlite.org/docs.html)
- [Docker Documentation](https://docs.docker.com/)
- [Data Warehouse Concepts - Kimball](https://www.kimballgroup.com/)

---

## 📄 Licencia

Este proyecto es parte del curso de **Sistemas de Big Data** y tiene fines educativos.

