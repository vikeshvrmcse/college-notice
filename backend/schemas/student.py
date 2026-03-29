from pydantic import BaseModel, EmailStr, HttpUrl

class StudentRegister(BaseModel):
    university_student_id: str
    student_name: str
    student_course: str
    student_department: str
    student_email: EmailStr
    student_phone_number: str
    password: str
    banner: HttpUrl

class StudentLogin(BaseModel):
    student_email: EmailStr
    password: str
