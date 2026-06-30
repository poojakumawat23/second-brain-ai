from fastapi import APIRouter
from pydantic import BaseModel
from app.services.rag_service import rag_service

router = APIRouter(tags=["Chat"])


class ChatRequest(BaseModel):
    question: str
    document_id: int | None = None
    language: str = "English"


@router.post("/chat")
def chat_with_documents(request: ChatRequest):
    question = request.question.strip()
    return rag_service.answer_question(
        question,
        document_id=request.document_id,
        language=request.language,
    )
