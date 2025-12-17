# DOCKERFILE - Proyecto RA1
# Análisis de Jugadores de Fútbol con Pandas y PySpark
# Autor: Albert Garrido
# Fecha: Diciembre 2025

# Imagen base con Jupyter y PySpark preinstalados
FROM jupyter/pyspark-notebook:python-3.11

USER root

# Instalar dependencias adicionales del sistema
RUN apt-get update && apt-get install -y \
    curl \
    && rm -rf /var/lib/apt/lists/*

USER ${NB_UID}

# Instalar librerías adicionales de Python
RUN pip install --no-cache-dir \
    sqlalchemy>=2.0.0 \
    faker>=20.0.0

# Crear directorios de trabajo
RUN mkdir -p /home/jovyan/work/notebooks /home/jovyan/work/data /home/jovyan/work/warehouse

# Establecer directorio de trabajo
WORKDIR /home/jovyan/work

# Exponer puerto de Jupyter
EXPOSE 8888
