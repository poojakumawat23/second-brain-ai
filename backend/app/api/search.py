from pathlib import Path

from fastapi import APIRouter, Query

router = APIRouter(tags=["Search"])

UPLOAD_DIR = Path("uploads")


@router.get("/search")
def search_documents(query: str = Query(..., min_length=1)):
    matches = []
    query_lower = query.lower()

    if UPLOAD_DIR.exists():
        for file_path in UPLOAD_DIR.glob("*.txt"):
            content = file_path.read_text(encoding="utf-8", errors="ignore")
            if query_lower in content.lower():
                matches.append({
                    "source": file_path.name,
                    "content": content[:500]
                })

    return {
        "results": matches or [
            {
                "source": "Search service",
                "content": "No indexed text match found yet. Upload TXT files or connect FAISS semantic search next."
            }
        ]
    }
