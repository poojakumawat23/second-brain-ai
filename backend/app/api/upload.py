import os
import shutil
from fastapi import APIRouter, UploadFile, File

from app.parser.pdf_parser import extract_pdf_text

router = APIRouter(prefix="/documents", tags=["Documents"])

UPLOAD_DIR = "uploads"


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    os.makedirs(UPLOAD_DIR, exist_ok=True)

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    extracted_text = ""

    if file.filename.lower().endswith(".pdf"):
        extracted_text = extract_pdf_text(file_path)

    return {
        "message": "File uploaded and processed successfully",
        "filename": file.filename,
        "file_path": file_path,
        "text_preview": extracted_text[:1000],
        "text_length": len(extracted_text)
    }