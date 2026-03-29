from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from backend.models.Message import Message
from backend.models.Student import Student
from backend.models.Teacher import Teacher
import os

async def init_db():
    client=AsyncIOMotorClient(os.getenv("MONGO_URI"))
    await init_beanie(database=client['college_notice_db'],document_models=[Message,Student,Teacher])