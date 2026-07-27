from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.chat import router as chat_router
from api.insights import router as insights_router
from api.report import router as report_router
from api.admin import router as admin_router
from core.database import create_tables

app = FastAPI(title="Navelle AI API", version="1.0.0")

@app.on_event("startup")
def on_startup():
    create_tables()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat_router)
app.include_router(insights_router)
app.include_router(report_router)
app.include_router(admin_router)