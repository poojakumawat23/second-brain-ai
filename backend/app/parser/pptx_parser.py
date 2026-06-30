from pptx import Presentation


def extract_pptx_text(file_path: str) -> str:
    presentation = Presentation(file_path)
    text_parts = []

    for slide_number, slide in enumerate(presentation.slides, start=1):
        text_parts.append(f"\n--- Slide {slide_number} ---")

        for shape in slide.shapes:
            if hasattr(shape, "text") and shape.text.strip():
                text_parts.append(shape.text.strip())

    return "\n".join(text_parts).strip()
