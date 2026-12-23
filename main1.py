from fastapi import FastAPI

app = FastAPI()

#Temporary student database
students = {
    1: {"name": "Rahul", "age": 21, "course": "Python"},
    2: {"name": "Priya", "age": 22, "course": "Data Science"},
    3: {"name": "Amit", "age": 23, "course": "Machine Learning"}
}


#GET - View all students
@app.get("/students")
def get_students():
    return students


#GET - View one student
@app.get("/students/{student_id}")
def get_student(student_id: int):
    if student_id in students:
        return students[student_id]

    return {"message": "Student not found"}


#POST - Add a new student
@app.post("/students/{student_id}")
def add_student(student_id: int, name: str, age: int, course: str):
    if student_id in students:
        return {"message": "Student already exists"}

    students[student_id] = {
        "name": name,
        "age": age,
        "course": course
    }

    return {"message": "Student added successfully"}


#PUT - Update student details
@app.put("/students/{student_id}")
def update_student(student_id: int, name: str, age: int, course: str):
    if student_id not in students:
        return {"message": "Student not found"}

    students[student_id] = {
        "name": name,
        "age": age,
        "course": course
    }

    return {"message": "Student updated successfully"}


#DELETE - Remove a student
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    if student_id not in students:
        return {"message": "Student not found"}

    del students[student_id]

    return {"message": "Student deleted successfully"}