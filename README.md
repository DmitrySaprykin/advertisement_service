# Advertisement Service

Сервис объявлений купли/продажи на FastAPI с авторизацией и правами доступа.

## Описание

REST API для управления объявлениями купли/продажи с системой пользователей и ролей.

## Функциональность

### Часть 1: Базовые операции с объявлениями

- Создание объявления: POST /advertisement
- Обновление: PATCH /advertisement/{advertisement_id}
- Удаление: DELETE /advertisement/{advertisement_id}
- Получение по id: GET /advertisement/{advertisement_id}
- Поиск по полям: GET /advertisement?{query_string}

### Часть 2: Авторизация и пользователи

- Логин: POST /login (получение JWT токена)
- Создание пользователя: POST /user
- Получение списка пользователей: GET /user (только для админов)
- Получение пользователя по id: GET /user/{user_id}
- Обновление пользователя: PATCH /user/{user_id}
- Удаление пользователя: DELETE /user/{user_id}

## Поля объявления

- Заголовок (title)
- Описание (description)
- Цена (price)
- Автор (author)
- Дата создания (created_at)
- ID владельца (owner_id)

## Поля пользователя

- Имя пользователя (username)
- Пароль (password)
- Группа (group): user или admin
- Дата создания (created_at)

## Роли и права доступа

### Неавторизованный пользователь

- Создание пользователя: POST /user
- Получение пользователя по id: GET /user/{user_id}
- Получение объявления по id: GET /advertisement/{advertisement_id}
- Поиск объявлений: GET /advertisement?{query_string}

### Авторизованный пользователь (группа user)

Все права неавторизованного пользователя, плюс:

- Обновление своих данных: PATCH /user/{user_id}
- Удаление себя: DELETE /user/{user_id}
- Создание объявления: POST /advertisement
- Обновление своего объявления: PATCH /advertisement/{advertisement_id}
- Удаление своего объявления: DELETE /advertisement/{advertisement_id}

### Авторизованный пользователь (группа admin)

- Любые действия с любыми сущностями
- Получение списка всех пользователей: GET /user
- Изменение группы пользователей: PATCH /user/{user_id}

## Технологии

- FastAPI
- PostgreSQL
- SQLAlchemy
- JWT (JSON Web Tokens)
- bcrypt (хеширование паролей)
- Docker
- Docker Compose

## Запуск

### Через Docker

```bash
docker-compose up --build
```

После запуска:

- Swagger UI: http://localhost:8000/docs

- ReDoc: http://localhost:8000/redoc

### Локально

```bash
# Создание виртуального окружения
python -m venv venv

# Активация
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# Установка зависимостей
pip install -r requirements.txt

# Запуск
uvicorn app.main:app --reload
```

## API Endpoints

### Аутентификация

| Метод | URL | Описание |
|-------|-----|----------|
| POST | /login | Получить JWT токен |

### Пользователи

| Метод | URL | Описание | Доступ |
|-------|-----|----------|--------|
| POST | /user | Создать пользователя | Все |
| GET | /user | Список пользователей | Только admin |
| GET | /user/{user_id} | Получить пользователя | Все |
| PATCH | /user/{user_id} | Обновить пользователя | Свой профиль или admin |
| DELETE | /user/{user_id} | Удалить пользователя | Свой профиль или admin |

### Объявления

| Метод | URL | Описание | Доступ |
|-------|-----|----------|--------|
| POST | /advertisement | Создать объявление | Авторизованные |
| GET | /advertisement/{id} | Получить по ID | Все |
| GET | /advertisement | Поиск по полям | Все |
| PATCH | /advertisement/{id} | Обновить объявление | Владелец или admin |
| DELETE | /advertisement/{id} | Удалить объявление | Владелец или admin |

## Ошибки

- 400: Bad Request (неверные данные)
- 401: Unauthorized (неверный логин/пароль или нет токена)
- 403: Forbidden (недостаточно прав)
- 404: Not Found (сущность не найдена)
- 422: Validation Error (ошибка валидации данных)