from fastapi import APIRouter, HTTPException, status
from models.Student import Student
from schemas.student import StudentRegister, StudentLogin
from utils.security import hash_password, verify_password
from utils.jwt import create_access_token

router = APIRouter(prefix="/auth", tags=["Student Auth"])

# ✅ Student Registration
@router.post("/register")
async def register_student(data: StudentRegister):

    existing = await Student.find_one(Student.student_email == data.student_email)
    if existing:
        raise HTTPException(
            status_code=400,
            detail="Student already registered"
        )

    student = Student(
        university_student_id=data.university_student_id,
        student_name=data.student_name,
        student_course=data.student_course,
        student_department=data.student_department,
        student_email=data.student_email,
        student_phone_number=data.student_phone_number,
        hashed_password=hash_password(data.password),
        banner=data.banner
    )

    await student.insert()

    return {
        "message": "Student registered successfully",
        "student_id": str(student.id)
    }

# ✅ Student Login
@router.post("/login")
async def login_student(data: StudentLogin):

    student = await Student.find_one(Student.student_email == data.student_email)

    if not student or not verify_password(data.password, student.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    token = create_access_token({"student_id": str(student.id)})

    return {
        "access_token": token,
        "token_type": "bearer",
        "student": {
            "id": str(student.id),
            "name": student.student_name,
            "email": student.student_email
        }
    }
