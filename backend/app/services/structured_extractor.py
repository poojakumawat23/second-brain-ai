import re


def extract_structured_data(text: str) -> dict:
    lines = [line.strip() for line in text.splitlines() if line.strip()]

    title = lines[0] if lines else "Untitled Document"
    summary = " ".join(lines[:5])[:700]

    emails = re.findall(r"[\w\.-]+@[\w\.-]+\.\w+", text)
    phones = re.findall(r"(?:\+91[- ]?)?[6-9]\d{9}", text)
    dates = re.findall(r"\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b", text)

    key_points = [line for line in lines if len(line) > 30][:8]

    return {
        "title": title,
        "summary": summary,
        "key_points": key_points,
        "entities": {
            "emails": list(set(emails)),
            "phones": list(set(phones)),
            "dates": list(set(dates)),
        },
        "source_type": "document",
        "offline": True,
        "cpu_only": True,
    }
