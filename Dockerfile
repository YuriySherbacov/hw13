# Використовуємо офіційний Python образ
FROM python:3.11-slim

# Встановлюємо робочу директорію
WORKDIR /app

# Копіюємо файли проекту
COPY requirements.txt .

# Встановлюємо залежності
RUN pip install --no-cache-dir -r requirements.txt

# Копіюємо весь код
COPY . .

# Відкриваємо порт 8000
EXPOSE 8000

# Запускаємо застосунок через Gunicorn
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "app:app"]