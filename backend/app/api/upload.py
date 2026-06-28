import os
import shutil

from fastapi import APIRouter, UploadFile, File

from app.parser.parser_factory import extract_text
from app.preprocessing.cleaner import clean_text
from app.preprocessing.chunker import chunk_text

router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)

UPLOAD_DIR = "uploads"


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    os.makedirs(UPLOAD_DIR, exist_ok=True)

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        extracted_text = extract_text(file_path)
        cleaned_text = clean_text(extracted_text)
        chunks = chunk_text(cleaned_text)

        return {
            "status": "Success",
            "message": "File uploaded and processed successfully.",
            "filename": file.filename,
            "file_path": file_path,
            "text_length": len(cleaned_text),
            "chunks_created": len(chunks),
            "text_preview": cleaned_text[:1000],
            "first_chunk": chunks[0] if chunks else "",
            "supported_formats": ["pdf", "txt", "pptx"]
        }

    except ValueError as error:
        return {
            "status": "Unsupported File",
            "message": str(error),
            "supported_formats": ["pdf", "txt", "pptx"]
        }

    except Exception as error:
        return {
            "status": "Error",
            "message": f"Failed to process file: {str(error)}"
        }