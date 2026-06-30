import shutil
from pathlib import Path

from fastapi import APIRouter, File, HTTPException, UploadFile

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

UPLOAD_DIR = Path("uploads")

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
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

    filename = Path(file.filename or "").name
    if not filename:
        raise HTTPException(status_code=400, detail="No file name was provided.")

    file_path = UPLOAD_DIR / filename
    extension = file_path.suffix.lower()

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    base_metadata = {
        "filename": filename,
        "file_path": str(file_path),
        "extension": extension or "none",
        "content_type": file.content_type or "unknown",
        "category": get_file_category(extension),
        "size_bytes": file_path.stat().st_size,
        "is_text_extractable": extension in SUPPORTED_TEXT_EXTENSIONS,
        "document_id": None,
        "text_length": 0,
        "chunks_created": 0,
        "text_preview": "",
        "chunks": [],
        "processing_status": "Stored",
        "processing_message": "File uploaded.",
    }

    if extension not in SUPPORTED_TEXT_EXTENSIONS:
        message = (
            "File uploaded and structured metadata was created. "
            "Text extraction currently supports PDF, TXT, and PPTX. "
            "Add OCR/transcription next for images, audio, and video."
        )
        return {
            "status": "Stored",
            "message": message,
            "structured_data": {
                **base_metadata,
                "processing_status": "Stored",
                "processing_message": message,
            },
            "supported_text_formats": sorted(SUPPORTED_TEXT_EXTENSIONS),
        }

    try:
        extracted_text = extract_text(str(file_path))
        cleaned_text = clean_text(extracted_text)

        if not cleaned_text:
            message = (
                "The PDF was uploaded, but no readable text was extracted. "
                "If this is a scanned PDF, add OCR support or upload a text-based PDF."
            )
            return {
                "status": "Error",
                "message": message,
                "structured_data": {
                    **base_metadata,
                    "processing_status": "Error",
                    "processing_message": message,
                },
                "supported_text_formats": sorted(SUPPORTED_TEXT_EXTENSIONS),
            }

        chunks = chunk_text(cleaned_text)

        extracted_structured_data = extract_structured_data(cleaned_text)
        file_type = extension.lstrip(".")

        document_id = save_document(
            filename=filename,
            file_path=str(file_path),
            file_type=file_type,
            text_length=len(cleaned_text),
            chunk_count=len(chunks),
        )

        save_chunks(document_id, chunks)

        rag_service.add_document_chunks(
            document_id=document_id,
            filename=filename,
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
            "processing_status": "Success",
            "processing_message": "Text extracted, saved, and indexed.",
        }

        return {
            "status": "Success",
            "message": "File uploaded, indexed, and converted into structured data.",
            "structured_data": structured_data,
            "supported_text_formats": sorted(SUPPORTED_TEXT_EXTENSIONS),
        }

    except Exception as error:
        message = f"Failed to process file: {str(error)}"
        return {
            "status": "Error",
            "message": message,
            "structured_data": {
                **base_metadata,
                "processing_status": "Error",
                "processing_message": message,
            },
            "supported_text_formats": sorted(SUPPORTED_TEXT_EXTENSIONS),
        }
