
# Imagen base del servidor web
FROM nginx:alpine

# Copiar archivos de la interfaz
COPY frontend/src/ /usr/share/nginx/html/

# Configurar proxy inverso
COPY config/nginx.conf /etc/nginx/conf.d/default.conf

# Puerto interno del frontend
EXPOSE 80
