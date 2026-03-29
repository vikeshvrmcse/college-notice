from fastapi import FastAPI, Request
from backend.utils.mongo import init_db
from backend.routes import student_routes
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime
from backend.models.Message import Message
from backend.routes import teacher_routes
from backend.routes import message_routes
from dotenv import load_dotenv
import os
load_dotenv()
app = FastAPI()

@app.get("/")
def read_root():
    app_name = os.getenv("APP_NAME", "backend")
    debug_mode = os.getenv("DEBUG", "False")
    return {"app_name": app_name, "debug": debug_mode}

@app.on_event("startup")
async def startup():
    try:
        await init_db()
        print("Connection successful")
    except Exception as e:
        print("Connection unsuccessful", e)

origins = [
    "https://music-entertainment-nine.vercel.app",
    "https://waterfall-collection.vercel.app",
    "http://localhost:5173",    
    "https://symbol-tool.vercel.app"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# @app.middleware("http")
# async def track_visitor(request: Request, call_next):
#     ip = request.client.host
#     ua = request.headers.get("user-agent", "unknown")

#     visitor = await Visitor.find_one(Visitor.ip_address == ip)
#     now = datetime.utcnow()

#     if visitor:
#         visitor.last_visit = now
#         await visitor.save()
#     else:
#         visitor = Visitor(ip_address=ip, user_agent=ua)
#         await visitor.insert()

#     response = await call_next(request)
#     return response

app.include_router(student_routes.router, prefix="/students_path", tags=["Students"])
app.include_router(message_routes.router, prefix="/message_path", tags=["Message"])
app.include_router(teacher_routes.router, prefix="/teacher_path", tags=["Teachers"])