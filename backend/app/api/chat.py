from pathlib import Path

from fastapi import APIRouter
from pydantic import BaseModel

from app.parser.parser_factory import extract_text
from app.preprocessing.cleaner import clean_text

router = APIRouter(tags=["Chat"])
UPLOAD_DIR = Path("uploads")
SUPPORTED_TEXT_EXTENSIONS = {".pdf", ".txt", ".pptx"}


class ChatRequest(BaseModel):
    question: str


@router.post("/chat")
def chat_with_documents(request: ChatRequest):
    question = request.question.strip()
    documents = load_documents()

    if not documents:
        return {
            "answer": "Upload a PDF, TXT, or PPTX file first so I can answer from its extracted text.",
            "sources": []
        }

    matches = find_relevant_passages(question, documents)

    if not matches:
        return {
            "answer": (
                "I could not find a strong match in the uploaded text. Try asking with words that appear "
                "in the document, or upload a clearer PDF, TXT, or PPTX file."
            ),
            "sources": [document["source"] for document in documents]
        }

    context = "\n\n".join(match["content"] for match in matches)

    return {
        "answer": (
            f"Based on the uploaded file content, here is the most relevant information for: {question}\n\n"
            f"{context}"
        ),
        "sources": [match["source"] for match in matches]
    }


def load_documents():
    documents = []

    if not UPLOAD_DIR.exists():
        return documents

    for file_path in UPLOAD_DIR.iterdir():
        if file_path.suffix.lower() not in SUPPORTED_TEXT_EXTENSIONS:
            continue

        try:
            text = clean_text(extract_text(str(file_path)))
        except Exception:
            continue

        if text:
            documents.append({
                "source": file_path.name,
                "content": text
            })

    return documents


def find_relevant_passages(question: str, documents):
    terms = {
        term.lower()
        for term in question.replace("?", " ").replace(".", " ").split()
        if len(term) > 2
    }
    matches = []

    for document in documents:
        paragraphs = [
            paragraph.strip()
            for paragraph in document["content"].split("\n")
            if paragraph.strip()
        ]

        for paragraph in paragraphs:
            paragraph_lower = paragraph.lower()
            score = sum(1 for term in terms if term in paragraph_lower)

            if score:
                matches.append({
                    "source": document["source"],
                    "content": paragraph[:900],
                    "score": score
                })

    return sorted(matches, key=lambda match: match["score"], reverse=True)[:3]
