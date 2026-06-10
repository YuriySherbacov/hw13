import requests
import json
from datetime import datetime

BASE_URL = "http://127.0.0.1:5000"

def print_response(response, title):
    print(f"\n{'='*60}")
    print(f"{title} | Status: {response.status_code}")
    print('='*60)
    try:
        data = response.json()
        print(json.dumps(data, indent=2, ensure_ascii=False))
    except:
        print(response.text)

print(f"Тестування REST API - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

# 1. Отримати всіх студентів
print_response(requests.get(f"{BASE_URL}/students"), "1. GET - Всі студенти")

# 2. Створити 3 студентів
students = [
    {"first_name": "Іван", "last_name": "Шевченко", "age": 20},
    {"first_name": "Марія", "last_name": "Коваленко", "age": 21},
    {"first_name": "Олег", "last_name": "Мельник", "age": 19}
]

created = []
for i, student in enumerate(students, 1):
    resp = requests.post(f"{BASE_URL}/students", json=student)
    print_response(resp, f"2.{i} POST - Створення студента")
    if resp.status_code == 201:
        created.append(resp.json()["id"])

# 3. Отримати всіх студентів після створення
print_response(requests.get(f"{BASE_URL}/students"), "3. GET - Всі студенти після створення")

# 4. PATCH - оновити вік другого студента
if len(created) >= 2:
    resp = requests.patch(f"{BASE_URL}/students/{created[1]}", json={"age": 22})
    print_response(resp, "4. PATCH - Оновлення віку")

# 5. GET другого студента
if len(created) >= 2:
    print_response(requests.get(f"{BASE_URL}/students/{created[1]}"), "5. GET - Другий студент")

# 6. PUT - повне оновлення третього студента
if len(created) >= 3:
    resp = requests.put(f"{BASE_URL}/students/{created[2]}", 
                       json={"first_name": "Олександр", "last_name": "Бондаренко", "age": 23})
    print_response(resp, "6. PUT - Повне оновлення")

# 7. DELETE - видалити першого студента
if created:
    resp = requests.delete(f"{BASE_URL}/students/{created[0]}")
    print_response(resp, "7. DELETE - Видалення першого студента")

# 8. Фінальний список
print_response(requests.get(f"{BASE_URL}/students"), "8. FINAL GET - Кінцевий список студентів")

print("\nТестування завершено!")