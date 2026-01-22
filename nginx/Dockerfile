FROM nginx:alpine
# Удаляем дефолтный конфиг да да
RUN rm /etc/nginx/conf.d/default.conf
# Копируем наш конфиг
COPY nginx.conf /etc/nginx/nginx.conf