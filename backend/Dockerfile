FROM python:3.9-slim

WORKDIR /app

# Создаем пользователя, чтобы не запускать от root
RUN useradd -m appuser
USER appuser

COPY app.py .

# Документируем порт (но не публикуем его наружу)
EXPOSE 8080

CMD ["python", "app.py"]