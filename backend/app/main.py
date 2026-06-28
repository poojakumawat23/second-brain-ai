from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.chat import router as chat_router
from app.api.search import router as search_router
from app.api.summary import router as summary_router
from app.api.upload import router as upload_router
from app.database.sqlite import init_db

app = FastAPI(
    title="Second Brain AI Backend",
    version="1.0.0",
    description="Offline-first backend for document ingestion, local processing, and RAG."
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(upload_router)
app.include_router(chat_router)
app.include_router(search_router)
app.include_router(summary_router)


@app.on_event("startup")
def startup_event():
    init_db()


@app.get("/")
def root():
    return {
        "message": "Second Brain AI backend is running locally",
        "status": "offline-first ready"
    }
