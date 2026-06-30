from app.parser.pdf_parser import extract_pdf_text
from app.parser.txt_parser import extract_txt_text
from app.parser.pptx_parser import extract_pptx_text


def extract_text(file_path: str) -> str:
    if file_path.lower().endswith(".pdf"):
        return extract_pdf_text(file_path)

    elif file_path.lower().endswith(".txt"):
        return extract_txt_text(file_path)

    elif file_path.lower().endswith(".pptx"):
        return extract_pptx_text(file_path)

    else:
        raise ValueError("Unsupported file format")
