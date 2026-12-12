# A static practice app: index.html plus data.js, served by nginx on port 8080.
FROM nginx:stable-alpine
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY index.html data.js /usr/share/nginx/html/
EXPOSE 8080
