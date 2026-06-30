from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, Field
from typing import Optional

app = FastAPI()

# Định nghĩa dữ liệu nhận từ Request Body
class StudentRegister(BaseModel):
    full_name: str = Field(..., min_length=3)
    email: EmailStr
    age: int = Field(..., ge=15, le=60)
    phone: str = Field(..., pattern=r"^\d{10,11}$")
    course: str
    note: Optional[str] = Field(None, max_length=200)

@app.post("/students/register")
def register_student(student: StudentRegister):

    return {
        "message": "Đăng ký học viên thành công",
        "data": {
            "full_name": student.full_name,
            "email": student.email,
            "age": student.age,
            "phone": student.phone,
            "course": student.course,
            "note": student.note
        }
    }