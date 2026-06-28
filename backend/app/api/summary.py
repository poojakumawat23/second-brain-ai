from pathlib import Path

from fastapi import APIRouter
from pydantic import BaseModel

from app.parser.parser_factory import extract_text
from app.preprocessing.cleaner import clean_text

router = APIRouter(tags=["Summary"])

UPLOAD_DIR = Path("uploads")


class SummaryRequest(BaseModel):
    filename: str


@router.post("/summary")
def summarize_document(request: SummaryRequest):
    file_path = UPLOAD_DIR / request.filename

    if not file_path.exists():
        return {
            "summary": f"File '{request.filename}' was not found in backend/uploads. Upload it first, then summarize."
        }

    text = clean_text(extract_text(str(file_path)))
    preview = text[:800]

    return {
        "summary": (
            f"Summary preview for {request.filename}:\n\n"
            f"{preview if preview else 'No readable text was extracted from this file.'}"
        )
    }
