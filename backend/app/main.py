from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.chat import router as chat_router
from app.api.upload import router as upload_router
from app.api.auth import router as auth_router
from app.database.sqlite import init_db
from app.services.rag_service import rag_service
from app.bot.telegram_bot import init_telegram_bot

app = FastAPI(
    title="Second Brain AI Backend",
    version="1.0.0",
    description="Offline-first backend for document ingestion, local processing, and RAG.",
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register Routers
app.include_router(upload_router)
app.include_router(chat_router)
app.include_router(auth_router)


@app.on_event("startup")
def startup_event():
    print("Starting Second Brain AI Backend...")
    init_db()
    rag_service.init_index_from_db()
    init_telegram_bot()
    print("Backend Ready")


@app.get("/")
def root():
    return {
        "message": "Second Brain AI backend is running locally",
        "status": "offline-first ready",
    }
