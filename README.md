# Student REST API + Docker

Цей проект реалізує REST API для керування студентами з використанням Flask та Docker.

## Використані технології

- Python + Flask
- Pandas (для роботи з CSV)
- Gunicorn (production WSGI сервер)
- Docker

## API Endpoints

| Метод   | Endpoint                        | Опис                        |
|--------|---------------------------------|-----------------------------|
| GET    | `/students`                     | Отримати всіх студентів     |
| GET    | `/students/<id>`                | Отримати студента за ID     |
| GET    | `/students/lastname/<name>`     | Отримати за прізвищем       |
| POST   | `/students`                     | Створити нового студента    |
| PUT    | `/students/<id>`                | Повне оновлення             |
| PATCH  | `/students/<id>`                | Оновити вік                 |
| DELETE | `/students/<id>`                | Видалити студента           |

## Як запустити локально

```bash
python app.py