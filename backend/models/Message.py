# models/notice.py
from beanie import Document
from pydantic import Field, HttpUrl
from datetime import datetime
from typing import Optional

class Notice(Document):
    title: str
    message: str
    teacher_id: str
    cloudinary_id: Optional[str] = None
    file_notice: HttpUrl = Field(..., description="Notice for students url")
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Settings:
        name = "notices_model"
