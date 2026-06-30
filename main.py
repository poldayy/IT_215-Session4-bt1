from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

class Students:
    def __init__(self, full_name, email, age, course, phone):
        self.full_name = full_name
        self.email = email
        self.age = age
        self.course = course
        self.phone = phone

students = [
    Students("Nguyen Van A", "anv@gmail.com", 20, "python", "0987654321")
]

def check_email(students, email):
    for student in students:
        if student.email == email:
            return True
    return None

class StudentCreate(BaseModel):
    full_name: str = Field(min_length=3)
    email: str = Field(pattern=r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+.[a-zA-Z0-9-.]+$")
    age: int
    course: str
    phone: str

@app.get("/students")
def get_student():
    return {
        "message": "Dữ liệu các sinh viên",
        "data": students
    }

@app.post("/students")
def create_student(student: StudentCreate):
    check = check_email(students, student.email)
    if check:
        return {
            "message": "Email đã tồn tại"
        }
    new_student = Students(student.full_name, student.email, student.age, student.course, student.phone)

    students.append(new_student)
    return {
        "message": "Đã tạo thành công dữ liệu sinh viên mới",
        "data": new_student
    }