from fastapi import FastAPI
from models import Students

app = FastAPI()

@app.get("/")
def greet():
    return "Hello! this is my first api"

students = [
    Students(id=1, name="Shreya"),
    Students(id=4, name="Riya")
]

@app.get("/Students")
def get_all_students():
    return students

@app.get("/Students/{id}")
def get_student_by_id(id: int):
    for student in students:
        if student.id == id:
            return student
    return "student not found"

@app.post("/Students")
def add_student(student: Students):
    students.append(student)
    return "student added successfully"

@app.put("/Students/{id}")
def update_student(id: int , student: Students):
    for i in range(len(students)):
        if students[i].id == id:
            students[i] = student
            return "Student updated successfully"
    return "Student not found"

@app.delete("/Students/{id}")
def delete_student(id: int):
    for i in range (len(students)):
        if students[i].id == id:
            del students[i]
            return "student deleted successfully"
    return "student not found"