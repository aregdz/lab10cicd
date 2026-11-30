# Лабораторная работа № 10 — Развертывание на тестовый стенд

**Выполнил:** Джараян Арег. **Вариант:** базовый №15 — Docker-образ, Docker Compose и проверка `/health`.

Веб-приложение на Python отвечает на `/` и `/health`. Тестовый стенд разворачивается через Docker Compose на временной виртуальной машине GitHub Actions. После запуска проверяются HTTP-адреса и сохраняются логи.

## Как запустить локально

```bash
python3 -m unittest discover -s tests -v
docker compose -f docker-compose.test.yml up -d --build --wait
bash scripts/smoke-test.sh
docker compose -f docker-compose.test.yml logs web
docker compose -f docker-compose.test.yml down
```

Сайт при локальном запуске: http://127.0.0.1:18080/ . Проверка: http://127.0.0.1:18080/health .

## Что делает GitHub Actions

1. Запускает три модульных теста.
2. Проверяет `docker-compose.test.yml`.
3. Собирает Docker-образ и поднимает контейнер в окружении `test`.
4. Дожидается проверки `healthcheck`.
5. Выполняет smoke-тест по HTTP и проверяет логи.
6. Прикрепляет артефакт `test-stand-report` с журналом контейнера и HTTP-ответами.
7. Останавливает временный контейнер после работы.

**Важно:** тестовый стенд работает на GitHub-hosted runner и доступен только во время выполнения задания. После завершения задания контейнер останавливается, постоянного публичного адреса здесь нет. Для долгосрочного публичного тестового сервера потребуется выделенный хост.

[Запуски GitHub Actions](https://github.com/aregdz/lab10cicd/actions)
