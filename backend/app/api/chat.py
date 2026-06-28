from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(tags=["Chat"])


class ChatRequest(BaseModel):
    question: str


@router.post("/chat")
def chat_with_documents(request: ChatRequest):
    return {
        "answer": (
            "The backend received your question: "
            f"{request.question}. Connect the RAG service here to generate "
            "answers from uploaded document chunks."
        ),
        "sources": []
    }
