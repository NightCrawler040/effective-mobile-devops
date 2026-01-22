# Тестовое задание DEVOPS
## Запуск
Run: 'docker-compose up -d --build'
## Проверка
Open: http://localhost

## Архитектура
Взаимодействие компонентов настроено следующим образом:

User (Browser/Curl)
      │
      │ HTTP :80
      ▼
┌──────────────┐       Docker Network       ┌──────────────┐
│    Nginx     │ ─────────────────────────> │   Backend    │
│ (Reverse Pr) │       HTTP :8080           │ (Python App) │
└──────────────┘                            └──────────────┘