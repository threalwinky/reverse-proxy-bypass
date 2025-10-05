FROM nginx:latest

COPY nginx.conf /etc/nginx/nginx.conf

COPY static /var/www/html/static

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]