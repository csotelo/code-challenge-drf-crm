# drf-crm/backend/Dockerfile

# Usamos una imagen base ligera de Python
FROM python:3.11-slim

# Establecer variables de entorno para evitar problemas de buffering
ENV PYTHONUNBUFFERED 1
ENV PYTHONDONTWRITEBYTECODE 1

# Directorio de trabajo en el contenedor
WORKDIR /app

# Instalar dependencias del sistema necesarias para psycopg2, etc.
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
    build-essential \
    libpq-dev \
    gcc \
    # Eliminar paquetes temporales y limpiar caché
    && rm -rf /var/lib/apt/lists/*

# Copiar archivos de requisitos y split-settings
COPY ./requirements /app/requirements

# Instalar dependencias
RUN pip install --upgrade pip
RUN pip install -r requirements/base.txt

# Copiar el script de entrada y darle permisos de ejecución
COPY ./entrypoint.sh /usr/local/bin/entrypoint.sh
RUN chmod +x /usr/local/bin/entrypoint.sh

# Copiar el código fuente de Django
COPY ./src /app

# Puerto por defecto de Django
EXPOSE 8000

# Usar el script como punto de entrada
ENTRYPOINT ["/usr/local/bin/entrypoint.sh"]

# Comando por defecto (será sobrescrito en docker-compose para desarrollo)
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]