import os
import shutil

from fastapi import APIRouter, UploadFile, File

from app.parser.parser_factory import extract_text

router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)

UPLOAD_DIR = "uploads"


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    # Create uploads directory if it doesn't exist
    os.makedirs(UPLOAD_DIR, exist_ok=True)

    # Save uploaded file
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        # Extract text using the parser factory
        extracted_text = extract_text(file_path)

        return {
            "status": "Success",
            "message": "File uploaded and processed successfully.",
            "filename": file.filename,
            "file_path": file_path,
            "text_length": len(extracted_text),
            "text_preview": extracted_text[:1000]
        }

    except ValueError as error:
        return {
            "status": "Unsupported File",
            "message": str(error),
            "supported_formats": [
                "pdf",
                "txt",
                "pptx"
            ]
        }

    except Exception as error:
        return {
            "status": "Error",
            "message": f"Failed to process file: {str(error)}"
        }