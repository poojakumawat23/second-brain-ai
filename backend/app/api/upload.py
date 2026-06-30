import os
import shutil
from pathlib import Path

from fastapi import APIRouter, File, UploadFile

from app.database.sqlite import save_chunks, save_document
from app.parser.parser_factory import extract_text
from app.preprocessing.chunker import chunk_text
from app.preprocessing.cleaner import clean_text
from app.services.structured_extractor import extract_structured_data
from app.services.rag_service import rag_service

router = APIRouter(
    prefix="/documents",
    tags=["Documents"],
)

UPLOAD_DIR = "uploads"

SUPPORTED_TEXT_EXTENSIONS = {".pdf", ".txt", ".pptx"}
AUDIO_EXTENSIONS = {".mp3", ".wav", ".m4a", ".aac", ".ogg", ".flac"}
VIDEO_EXTENSIONS = {".mp4", ".mov", ".avi", ".mkv", ".webm"}


def get_file_category(extension: str) -> str:
    if extension in SUPPORTED_TEXT_EXTENSIONS:
        return "document"
    if extension in AUDIO_EXTENSIONS:
        return "audio"
    if extension in VIDEO_EXTENSIONS:
        return "video"
    return "file"


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    os.makedirs(UPLOAD_DIR, exist_ok=True)

    file_path = os.path.join(UPLOAD_DIR, file.filename)
    extension = Path(file.filename).suffix.lower()

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    base_metadata = {
        "filename": file.filename,
        "file_path": file_path,
        "extension": extension or "none",
        "content_type": file.content_type or "unknown",
        "category": get_file_category(extension),
        "size_bytes": os.path.getsize(file_path),
        "is_text_extractable": extension in SUPPORTED_TEXT_EXTENSIONS,
        "document_id": None,
        "text_length": 0,
        "chunks_created": 0,
        "text_preview": "",
        "chunks": [],
    }

    if extension not in SUPPORTED_TEXT_EXTENSIONS:
        return {
            "status": "Stored",
            "message": (
                "File uploaded and structured metadata was created. "
                "Text extraction currently supports PDF, TXT, and PPTX. "
                "Add OCR/transcription next for images, audio, and video."
            ),
            "structured_data": base_metadata,
            "supported_text_formats": sorted(SUPPORTED_TEXT_EXTENSIONS),
        }

    try:
        extracted_text = extract_text(file_path)
        cleaned_text = clean_text(extracted_text)
        chunks = chunk_text(cleaned_text)

        extracted_structured_data = extract_structured_data(cleaned_text)
        file_type = extension.lstrip(".")

        document_id = save_document(
            filename=file.filename,
            file_path=file_path,
            file_type=file_type,
            text_length=len(cleaned_text),
            chunk_count=len(chunks),
        )

        save_chunks(document_id, chunks)

        rag_service.add_document_chunks(
            document_id=document_id,
            filename=file.filename,
            chunks=chunks,
        )

        structured_data = {
            **base_metadata,
            **extracted_structured_data,
            "document_id": document_id,
            "text_length": len(cleaned_text),
            "chunks_created": len(chunks),
            "text_preview": cleaned_text[:1000],
            "chunks": chunks[:5],
        }

        return {
            "status": "Success",
            "message": "File uploaded, indexed, and converted into structured data.",
            "structured_data": structured_data,
            "supported_text_formats": sorted(SUPPORTED_TEXT_EXTENSIONS),
        }

    except Exception as error:
        return {
            "status": "Error",
            "message": f"Failed to process file: {str(error)}",
            "structured_data": base_metadata,
            "supported_text_formats": sorted(SUPPORTED_TEXT_EXTENSIONS),
        }