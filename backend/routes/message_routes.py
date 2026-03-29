from fastapi import APIRouter, Depends
from models.Message import Message
from schemas.notice import NoticeCreate
from utils.dependencies import get_current_teacher

router = APIRouter(prefix="/notices", tags=["Notices"])

# ✅ Teacher creates notice
@router.post("/", status_code=201)
async def create_notice(
    data: NoticeCreate,
    teacher_id: str = Depends(get_current_teacher)
):
    notice = Message(
        title=data.title,
        message=data.message,
        teacher_id=teacher_id,
        file_notice=data.file_notice
    )

    await notice.insert()

    return {
        "message": "Notice created successfully",
        "notice_id": str(notice.id)
    }

# ✅ Students fetch all notices
@router.get("/")
async def get_all_notices():
    notices = await Message.find_all().sort("-created_at").to_list()

    return [
        {
            "id": str(n.id),
            "title": n.title,
            "message": n.message,
            "teacher_id": n.teacher_id,
            "file_notice": n.file_notice,
            "created_at": n.created_at
        }
        for n in notices
    ]
