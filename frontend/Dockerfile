
FROM nginx:alpine

# Copiar los archivos de la pagina web
COPY src/ /usr/share/nginx/html/

# Copiar la configuracion de Nginx
COPY nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 80
