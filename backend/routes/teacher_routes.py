from fastapi import APIRouter, HTTPException, status
from models.Teacher import Teacher
from schemas.teacher import TeacherRegister, TeacherLogin
from utils.security import hash_password, verify_password
from utils.jwt import create_access_token

router = APIRouter(prefix="/teacher/auth", tags=["Teacher Auth"])

# ✅ Teacher Registration
@router.post("/register")
async def register_teacher(data: TeacherRegister):

    existing = await Teacher.find_one(Teacher.teacher_email == data.teacher_email)
    if existing:
        raise HTTPException(
            status_code=400,
            detail="Teacher already registered"
        )

    teacher = Teacher(
        university_teacher_id=data.university_teacher_id,
        teacher_name=data.teacher_name,
        teacher_email=data.teacher_email,
        teacher_phone_number=data.teacher_phone_number,
        hashed_password=hash_password(data.password),
        banner=data.banner
    )

    await teacher.insert()

    return {
        "message": "Teacher registered successfully",
        "teacher_id": str(teacher.id)
    }

# ✅ Teacher Login
@router.post("/login")
async def login_teacher(data: TeacherLogin):

    teacher = await Teacher.find_one(Teacher.teacher_email == data.teacher_email)

    if not teacher or not verify_password(data.password, teacher.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    token = create_access_token({
        "teacher_id": str(teacher.id),
        "role": "teacher"
    })

    return {
        "access_token": token,
        "token_type": "bearer",
        "teacher": {
            "id": str(teacher.id),
            "name": teacher.teacher_name,
            "email": teacher.teacher_email
        }
    }
