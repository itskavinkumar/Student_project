from fastapi import FastAPI
from models import Student
import json
import os

app = FastAPI()

FILE_NAME = "students.json"


# ---------- FILE HANDLING FUNCTIONS ----------

def load_students():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as f:
        return json.load(f)


def save_students(data):
    with open(FILE_NAME, "w") as f:
        json.dump(data, f, indent=4)


# ---------- BUSINESS LOGIC ----------

def calculate_avg_and_grade(maths, science):
    avg = (maths + science) / 2
    if avg >= 90:
        grade = "A"
    elif avg >= 75:
        grade = "B"
    elif avg >= 60:
        grade = "C"
    else:
        grade = "D"
    return avg, grade


# ---------- API ENDPOINTS ----------

@app.post("/add-student")
def add_student(student: Student):
    students = load_students()

    avg, grade = calculate_avg_and_grade(student.maths, student.science)

    students.append({
        "id": student.id,
        "name": student.name,
        "maths": student.maths,
        "science": student.science,
        "avg": avg,
        "grade": grade
    })

    save_students(students)

    return {"message": "Student added successfully"}


@app.get("/students")
def get_students():
    return load_students()


@app.get("/max-science")
def max_science():
    students = load_students()
    if not students:
        return {"message": "No students found"}
    return max(students, key=lambda x: x["science"])


@app.get("/filter-grade/{grade}")
def filter_grade(grade: str):
    students = load_students()
    return [
        s for s in students
        if s["grade"].lower() == grade.lower()
    ]
