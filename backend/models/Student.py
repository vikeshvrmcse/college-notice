from beanie import Document
from pydantic import Field, HttpUrl, EmailStr
from datetime import datetime
from typing import Optional

class Student(Document):
    university_student_id: str
    student_name: str
    student_course: str
    student_department: str
    student_email: EmailStr
    student_phone_number: str
    hashed_password: str  
    cloudinary_id: Optional[str] = None
    banner: HttpUrl
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Settings:
        name = "students_model"
