# ============================================
# STUDENT SEARCH SYSTEM - Backend (app.py)
# ============================================
# Simple Python Flask web application
# This stores student records in a list and allows searching

from flask import Flask, request, jsonify

# Create Flask app
app = Flask(__name__)

# ============================================
# STUDENT DATA - List of student records
# ============================================
students = [
    {"id": "CS001", "name": "Aarav Sharma", "dept": "Computer Science", "year": 1},
    {"id": "CS002", "name": "Priya Nair", "dept": "Computer Science", "year": 2},
    {"id": "CS003", "name": "Rohit Verma", "dept": "Computer Science", "year": 3},
    {"id": "ME001", "name": "Sneha Patel", "dept": "Mechanical", "year": 1},
    {"id": "ME002", "name": "Arjun Mehta", "dept": "Mechanical", "year": 2},
    {"id": "EC001", "name": "Divya Krishnan", "dept": "Electronics", "year": 1},
    {"id": "EC002", "name": "Karan Singh", "dept": "Electronics", "year": 3},
    {"id": "CI001", "name": "Meera Pillai", "dept": "Civil", "year": 2},
    {"id": "CI002", "name": "Suresh Rao", "dept": "Civil", "year": 4},
]

# ============================================
# ROUTE 1: Get all students
# ============================================
@app.route("/api/students", methods=["GET"])
def get_students():
    return jsonify(students)

# ============================================
# ROUTE 2: Search students by name or ID
# ============================================
@app.route("/api/search", methods=["GET"])
def search_students():
    query = request.args.get("q", "").lower()
    
    # If no search query, return all students
    if not query:
        return jsonify(students)
    
    # Search through students list
    results = []
    for student in students:
        if query in student["name"].lower() or query in student["id"].lower():
            results.append(student)
    
    return jsonify(results)

# ============================================
# ROUTE 3: Add a new student
# ============================================
@app.route("/api/add", methods=["POST"])
def add_student():
    data = request.json
    new_student = {
        "id": data.get("id"),
        "name": data.get("name"),
        "dept": data.get("dept"),
        "year": int(data.get("year", 1))
    }
    students.append(new_student)
    return jsonify({"success": True, "message": "Student added!"})

# ============================================
# ROUTE 4: Delete a student by ID
# ============================================
@app.route("/api/delete/<student_id>", methods=["DELETE"])
def delete_student(student_id):
    global students
    students = [s for s in students if s["id"] != student_id]
    return jsonify({"success": True, "message": "Student deleted!"})

# ============================================
# ROUTE 5: Serve the HTML frontend
# ============================================
@app.route("/")
def home():
    with open("index.html", "r", encoding="utf-8") as f:
        return f.read()

# ============================================
# START THE SERVER
# ============================================
if __name__ == "__main__":
    print("Starting Student Search System...")
    print("Open http://localhost:5000 in your browser")
    app.run(debug=True, port=5000)
