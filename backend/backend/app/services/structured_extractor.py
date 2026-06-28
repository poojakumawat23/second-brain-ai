import re


def extract_structured_data(text: str):
    lines = [line.strip() for line in text.split("\n") if line.strip()]

    title = lines[0] if lines else "Untitled"

    summary = " ".join(lines[:5])

    emails = re.findall(r'[\w\.-]+@[\w\.-]+\.\w+', text)

    phones = re.findall(
        r'(?:\+91[- ]?)?[6-9]\d{9}',
        text
    )

    dates = re.findall(
        r'\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b',
        text
    )

    key_points = lines[:10]

    return {
        "title": title,
        "summary": summary,
        "emails": list(set(emails)),
        "phone_numbers": list(set(phones)),
        "dates": list(set(dates)),
        "key_points": key_points
    }