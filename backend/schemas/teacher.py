from pydantic import BaseModel, EmailStr, HttpUrl

class TeacherRegister(BaseModel):
    university_teacher_id: str
    teacher_name: str
    teacher_email: EmailStr
    teacher_phone_number: str
    password: str
    banner: HttpUrl

class TeacherLogin(BaseModel):
    teacher_email: EmailStr
    password: str
