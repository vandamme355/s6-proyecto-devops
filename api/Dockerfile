
# Imagen base de Python
FROM python:3.12-slim

# Directorio de trabajo
WORKDIR /app

# Instalar dependencias
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar codigo fuente
COPY src/ .

# Crear usuario sin privilegios de administrador
RUN useradd --create-home appuser
USER appuser

# Puerto interno de la API
EXPOSE 5000

# Ejecutar la aplicacion Flask
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--access-logfile", "-", "app:app"]

