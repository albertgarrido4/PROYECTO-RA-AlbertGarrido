-- MODELO DATA WAREHOUSE - PYSPARK
-- Proyecto RA1: Análisis de Jugadores de Fútbol
-- Autor: Albert Garrido
-- Fecha: Diciembre 2025

-- DIMENSIONES

-- Dimensión: Nacionalidad
-- Almacena los países de origen de los jugadores
CREATE TABLE IF NOT EXISTS dim_nacionalidad (
    id_nacionalidad INTEGER PRIMARY KEY,
    nombre_pais TEXT NOT NULL
);

-- Dimensión: Club
-- Almacena información de equipos y sus ligas
CREATE TABLE IF NOT EXISTS dim_club (
    id_club INTEGER PRIMARY KEY,
    nombre_club TEXT NOT NULL,
    nombre_liga TEXT NOT NULL
);

-- Dimensión: Posición
-- Catálogo de posiciones de juego
CREATE TABLE IF NOT EXISTS dim_posicion (
    id_posicion INTEGER PRIMARY KEY,
    codigo_posicion TEXT NOT NULL,
    tipo_jugador TEXT NOT NULL
);

-- Dimensión: Jugador
-- Información personal de cada jugador
CREATE TABLE IF NOT EXISTS dim_jugador (
    id_jugador INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL,
    edad REAL,
    categoria_edad TEXT,
    altura REAL,
    peso REAL,
    pie_dominante TEXT,
    fecha_nacimiento TEXT,
    internacional INTEGER
);

-- TABLA DE HECHOS

-- Tabla de Hechos: Estadísticas de Jugadores
-- Contiene métricas y estadísticas de rendimiento
-- Procesada con Apache Spark
CREATE TABLE IF NOT EXISTS fact_estadisticas (
    id_fact INTEGER PRIMARY KEY,
    id_jugador INTEGER,
    id_nacionalidad INTEGER,
    id_club INTEGER,
    id_posicion INTEGER,
    -- Métricas de valoración
    overall REAL,
    potencial REAL,
    margen_mejora REAL,
    valor_mercado_millones REAL,
    salario_semanal_miles REAL,
    -- Estadísticas de juego
    partidos_jugados REAL,
    goles REAL,
    asistencias REAL,
    tarjetas_amarillas REAL,
    tarjetas_rojas REAL,
    -- Atributos de habilidad
    ritmo REAL,
    tiro REAL,
    pase REAL,
    regate REAL,
    defensa REAL,
    fisico REAL,
    -- Métricas calculadas
    indice_rendimiento REAL,
    goles_por_partido REAL,
    categoria_valor TEXT,
    -- Foreign Keys
    FOREIGN KEY (id_jugador) REFERENCES dim_jugador(id_jugador),
    FOREIGN KEY (id_nacionalidad) REFERENCES dim_nacionalidad(id_nacionalidad),
    FOREIGN KEY (id_club) REFERENCES dim_club(id_club),
    FOREIGN KEY (id_posicion) REFERENCES dim_posicion(id_posicion)
);
