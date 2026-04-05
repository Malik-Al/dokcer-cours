# Docker Course — FastAPI

## Структура проекта

```
docker-course/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── ml/
│   │   ├── user01.json
│   │   ├── user02.json
│   │   └── user03.json
│   ├── route/
│   │   ├── __init__.py
│   │   ├── router.py
│   │   └── dto/
│   │       ├── __init__.py
│   │       └── schema.py
│   └── services/
│       ├── __init__.py
│       └── service.py
├── .dockerignore
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── run.sh
```

---

## Запуск локально (без Docker)

```bash
# 1. Создать виртуальное окружение
python -m venv .venv

# 2. Активировать
# Linux/Mac:
source .venv/bin/activate
# Windows:
.venv\Scripts\activate

# 3. Установить зависимости
pip install -r requirements.txt

# 4. Запустить
uvicorn app.main:app --reload --port 8000
```

Swagger UI: http://localhost:8000/docs

---

## Docker — основные команды

### Сборка образа
```bash
docker build -t docker-course .
```

### Запуск одного контейнера
```bash
docker run -p 8000:8000 docker-course
```

### Запуск с переменной окружения
```bash
docker run -p 8000:8000 -e JSON_FILE="user01.json" docker-course
```

### Запуск с volume (hot reload в dev)
```bash
# Linux/Mac:
docker run -p 8000:8000 -v ./app:/app/app docker-course

# Windows (Git Bash):
docker run -p 8000:8000 -v "D:/Docker-course/app:/app/app" docker-course
```

---

## Запуск контейнера на каждый JSON файл

```bash
# Дать права на запуск скрипта
chmod +x run.sh

# Запустить
./run.sh
```

После запуска доступны:
```
http://localhost:8001/users/data  →  user01.json
http://localhost:8002/users/data  →  user02.json
http://localhost:8003/users/data  →  user03.json
```

---

## Управление контейнерами

```bash
# Список запущенных контейнеров
docker ps

# Список всех контейнеров (включая остановленные)
docker ps -a

# Логи контейнера
docker logs user01

# Логи в реальном времени
docker logs -f user01

# Войти внутрь контейнера
docker exec -it user01 bash

# Остановить контейнер
docker stop user01

# Удалить контейнер
docker rm user01

# Остановить и удалить одной командой
docker rm -f user01

# Остановить и удалить все контейнеры
docker stop user01 user02 user03
docker rm user01 user02 user03
```

---

## Управление образами

```bash
# Список образов
docker images

# Удалить образ
docker rmi docker-course

# Пересобрать образ
docker build -t docker-course .

# Удалить всё неиспользуемое (осторожно!)
docker system prune -a
```

---

## Docker Compose

```bash
# Запустить все сервисы
docker compose up -d

# Пересобрать и запустить
docker compose up -d --build

# Остановить все сервисы
docker compose down

# Остановить и удалить volumes
docker compose down -v

# Логи сервиса
docker compose logs -f api

# Выполнить команду внутри сервиса
docker compose exec api bash
docker compose exec api alembic upgrade head

# Статус сервисов
docker compose ps
```

---

## Тестирование запросов

```bash
# Проверить что сервер живой
curl http://localhost:8001/health

# POST запрос
curl -X POST http://localhost:8001/users/ \
  -H "Content-Type: application/json" \
  -d '{"name": "Malik", "email": "malik@test.com", "age": 28}'

# GET данные из json
curl http://localhost:8001/users/data

# Проверить все контейнеры сразу
for port in 8001 8002 8003; do
    echo "=== Порт $port ==="
    curl -s http://localhost:$port/users/data
    echo ""
done
```

---

## Частые ошибки

| Ошибка | Решение |
|--------|---------|
| `port already in use` | `docker rm -f <id>` или убить процесс |
| `permission denied: ./run.sh` | `chmod +x run.sh` |
| `repository name must be lowercase` | Имя образа только строчными: `docker build -t docker-course .` |
| `ModuleNotFoundError: No module named 'app'` | Убрать `-v` volume или проверить путь монтирования |
| `Empty reply from server` | Подождать 3-5 сек, проверить `docker logs <name>` |