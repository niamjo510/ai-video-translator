# Usamos una versión ligera de Python 3.11
FROM python:3.11-slim

# Instalamos ffmpeg (vital para que Whisper pueda leer los audios)
RUN apt-get update && \
    apt-get install -y ffmpeg && \
    rm -rf /var/lib/apt/lists/*

# Definimos nuestra carpeta de trabajo dentro del contenedor
WORKDIR /app

# Copiamos las dependencias primero para aprovechar el caché de Docker
COPY requirements.txt .
RUN pip install --default-timeout=1000 -r requirements.txt
