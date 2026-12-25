# Service Health API

Небольшой сервис на FastAPI с проверкой доступности PostgreSQL.

## Эндпоинты

| Метод | Путь | Ответ |
| --- | --- | --- |
| GET | `/` | Название и версия сервиса |
| GET | `/health` | `200` при доступной базе, `503` при ошибке подключения |

Без `DATABASE_URL` проверка базы отключена, а в ответе указано `not_configured`. Документация API доступна по адресу `http://localhost:8000/docs`.

## Запуск с Docker Compose

Нужен Docker с поддержкой Compose. Для настройки локальных переменных скопируйте `.env.example` в `.env`. Значения по умолчанию предназначены только для локальной разработки.

```bash
cp .env.example .env
docker compose up --build -d --wait
curl http://localhost:8000/health
docker compose down
```

Данные PostgreSQL сохраняются в именованном томе. Команда `docker compose down --volumes` удаляет этот том вместе с данными. Если порт 5432 занят, удалите публикацию порта `db` в Compose, если доступ к базе с хоста не нужен. При изменении реквизитов используйте URL-кодирование специальных символов в строке подключения.

## Локальный запуск без Docker

Требуется Python 3.12. Для запуска без базы оставьте `DATABASE_URL` пустым или не задавайте его. Если создан `.env`, удалите из него эту переменную или очистите её значение.

```bash
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
python -m uvicorn app.main:app --reload
```

## Проверки

```bash
python -m pytest -q
docker compose config --quiet
```

GitHub Actions запускает тесты, собирает образ, поднимает API и PostgreSQL, проверяет `/health` и останавливает контейнеры. Файл `.env` исключён из Git и контекста сборки.
