# Advertisement Service

Сервис объявлений купли/продажи на FastAPI.

## Описание

REST API для управления объявлениями купли/продажи.

## Функциональность

- Создание объявления: POST /advertisement
- Обновление: PATCH /advertisement/{advertisement_id}
- Удаление: DELETE /advertisement/{advertisement_id}
- Получение по id: GET /advertisement/{advertisement_id}
- Поиск по полям: GET /advertisement?{query_string}

## Поля объявления

- Заголовок (title)
- Описание (description)
- Цена (price)
- Автор (author)
- Дата создания (created_at)

## Технологии

- FastAPI
- PostgreSQL
- SQLAlchemy
- Docker
- Docker Compose

## Запуск

### Через Docker

```bash
docker-compose up --build

После запуска:
Swagger UI: http://localhost:8000/docs
ReDoc: http://localhost:8000/redoc

Локально

# Создание виртуального окружения
python -m venv venv

# Активация
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# Установка зависимостей
pip install -r requirements.txt

# Запуск
uvicorn app.main:app --reload

API Endpoints

|=======|=====================|====================|
|Метод  |URL                  |Описание            |
|=======|=====================|====================|
|POST   |/advertisement       |Создать объявление  |
|GET    |/advertisement/{id}  |Получить по ID      |
|GET    |/advertisement       |Поиск по полям      |
|PATCH  |/advertisement/{id}  |Обновить объявление |
|DELETE |/advertisement/{id}  |Удалить объявление  |
|=======|=====================|====================|
