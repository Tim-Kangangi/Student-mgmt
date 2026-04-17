from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# simple in-memory storage
students = [
    {"id": 1, "name": "Alice", "course": "Computer Science"},
    {"id": 2, "name": "Brian", "course": "Business"}
]

# GET all students
@app.route('/students', methods=['GET'])
def get_students():
    return jsonify(students)

# GET one student
@app.route('/students/<int:id>', methods=['GET'])
def get_student(id):
    student = next((s for s in students if s["id"] == id), None)
    if student:
        return jsonify(student)
    return jsonify({"error": "Not found"}), 404

# POST new student
@app.route('/students', methods=['POST'])
def add_student():
    data = request.json
    new_student = {
        "id": students[-1]["id"] + 1 if students else 1,
        "name": data["name"],
        "course": data["course"]
    }
    students.append(new_student)
    return jsonify(new_student), 201

# PUT update student
@app.route('/students/<int:id>', methods=['PUT'])
def update_student(id):
    data = request.json
    student = next((s for s in students if s["id"] == id), None)

    if student:
        student["name"] = data.get("name", student["name"])
        student["course"] = data.get("course", student["course"])
        return jsonify(student)

    return jsonify({"error": "Not found"}), 404

# DELETE student
@app.route('/students/<int:id>', methods=['DELETE'])
def delete_student(id):
    global students
    students = [s for s in students if s["id"] != id]
    return jsonify({"message": "Deleted"})

if __name__ == "__main__":
    app.run(debug=True)