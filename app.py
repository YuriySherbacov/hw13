from flask import Flask, jsonify, request
import pandas as pd
import os

app = Flask(__name__)

CSV_FILE = 'students.csv'

# Створення CSV файлу, якщо його немає
if not os.path.exists(CSV_FILE):
    df = pd.DataFrame(columns=['id', 'first_name', 'last_name', 'age'])
    df.to_csv(CSV_FILE, index=False)

def load_students():
    return pd.read_csv(CSV_FILE)

def save_students(df):
    df.to_csv(CSV_FILE, index=False)

# ====================== GET ======================
@app.route('/students', methods=['GET'])
def get_all_students():
    df = load_students()
    return jsonify(df.to_dict(orient='records'))

@app.route('/students/<int:student_id>', methods=['GET'])
def get_student_by_id(student_id):
    df = load_students()
    student = df[df['id'] == student_id]
    if student.empty:
        return jsonify({"error": "Student not found"}), 404
    return jsonify(student.to_dict(orient='records')[0])

@app.route('/students/lastname/<string:last_name>', methods=['GET'])
def get_student_by_lastname(last_name):
    df = load_students()
    students = df[df['last_name'].str.lower() == last_name.lower()]
    if students.empty:
        return jsonify({"error": "No students found with this last name"}), 404
    return jsonify(students.to_dict(orient='records'))

# ====================== POST ======================
@app.route('/students', methods=['POST'])
def create_student():
    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided"}), 400
    if not all(k in data for k in ['first_name', 'last_name', 'age']):
        return jsonify({"error": "Missing required fields: first_name, last_name, age"}), 400

    df = load_students()
    new_id = int(df['id'].max() + 1) if not df.empty else 1

    new_student = {
        'id': new_id,
        'first_name': data['first_name'],
        'last_name': data['last_name'],
        'age': int(data['age'])
    }

    df = pd.concat([df, pd.DataFrame([new_student])], ignore_index=True)
    save_students(df)
    
    return jsonify(new_student), 201

# ====================== PUT ======================
@app.route('/students/<int:student_id>', methods=['PUT'])
def update_student(student_id):
    data = request.get_json()
    if not data or not all(k in data for k in ['first_name', 'last_name', 'age']):
        return jsonify({"error": "Missing required fields"}), 400

    df = load_students()
    if student_id not in df['id'].values:
        return jsonify({"error": "Student not found"}), 404

    df.loc[df['id'] == student_id, ['first_name', 'last_name', 'age']] = [
        data['first_name'], data['last_name'], int(data['age'])
    ]
    save_students(df)
    return jsonify(df[df['id'] == student_id].to_dict(orient='records')[0])

# ====================== PATCH ======================
@app.route('/students/<int:student_id>', methods=['PATCH'])
def patch_student_age(student_id):
    data = request.get_json()
    if not data or 'age' not in data:
        return jsonify({"error": "Missing age field"}), 400

    df = load_students()
    if student_id not in df['id'].values:
        return jsonify({"error": "Student not found"}), 404

    df.loc[df['id'] == student_id, 'age'] = int(data['age'])
    save_students(df)
    return jsonify(df[df['id'] == student_id].to_dict(orient='records')[0])

# ====================== DELETE ======================
@app.route('/students/<int:student_id>', methods=['DELETE'])
def delete_student(student_id):
    df = load_students()
    if student_id not in df['id'].values:
        return jsonify({"error": "Student not found"}), 404

    df = df[df['id'] != student_id]
    save_students(df)
    return jsonify({"message": f"Student with id {student_id} has been deleted"}), 200


if __name__ == '__main__':
    app.run(debug=True)