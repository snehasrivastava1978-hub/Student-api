from fastapi import FastAPI
from models import Students

app = FastAPI()

@app.get("/")
def greet():
    return "Hello! this is my first api"

students = [
    Students(id=1, name="Shreya", course="BBA", semester = 2, email = "Shreya@gmail.com"),
    Students(id=4, name="Riya", course="BCA", semester = 4, email="Riya@gmail.com")
]

@app.get("/Students")
def get_all_students():
    return students

@app.get("/Students/count")
def no_of_students():
    count = 0
    for student in students:
        count +=1
    return f"No. of students are {count}"

@app.get("/Students/course")
def get_student_by_course(course: str | None = None):
    if course:
        result = []
        for student in students:
            if student.course.lower() == course.lower():
                result.append(student)
        return result
    return "course not found"
    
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
