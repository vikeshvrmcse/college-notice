from pydantic import BaseModel, HttpUrl

class NoticeCreate(BaseModel):
    title: str
    message: str
    file_notice: HttpUrl

class NoticeResponse(BaseModel):
    id: str
    title: str
    message: str
    teacher_id: str
    file_notice: HttpUrl
    created_at: str
