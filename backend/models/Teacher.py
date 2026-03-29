# models/teacher.py
from beanie import Document
from pydantic import Field, HttpUrl, EmailStr
from datetime import datetime
from typing import Optional

class Teacher(Document):
    university_teacher_id: str
    teacher_name: str
    teacher_email: EmailStr
    teacher_phone_number: str
    hashed_password: str
    cloudinary_id: Optional[str] = None
    banner: HttpUrl = Field(..., description="Teacher image url")
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Settings:
        name = "teachers_model"
