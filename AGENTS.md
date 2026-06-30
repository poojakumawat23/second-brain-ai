# AGENTS.md

This file provides guidance to AI agents (like Claude, Cursor, Copilot, etc.) when working with this repository.

## Project Overview

**Second Brain AI** is an offline-first, CPU-powered knowledge management assistant that transforms unstructured documents (PDF, PPTX, TXT) into structured, searchable knowledge. It uses local processing without cloud APIs.

## Repository Structure

```
second-brain-ai/
├── backend/                 # Python FastAPI backend
│   ├── app/
│   │   ├── api/            # REST API endpoints
│   │   ├── bot/            # Telegram bot for authentication
│   │   ├── database/       # SQLite database operations
│   │   ├── embeddings/     # Embedding models
│   │   ├── llm/            # Local LLM integration
│   │   ├── ocr/            # OCR for scanned documents
│   │   ├── parser/         # Document parsers (PDF, PPTX, TXT)
│   │   ├── preprocessing/  # Text cleaning and chunking
│   │   ├── schemas/        # Pydantic models
│   │   ├── services/       # Business logic
│   │   ├── speech/         # Speech processing
│   │   ├── utils/          # Utility functions
│   │   ├── vectordb/       # Vector database (FAISS)
│   │   ├── config.py       # Configuration
│   │   └── main.py         # FastAPI app entry point
│   ├── uploads/            # Uploaded files
│   ├── database/           # SQLite database files
│   └── requirements.txt    # Python dependencies
│
├── frontend/               # React + TypeScript frontend
│   ├── src/
│   │   ├── components/     # React components
│   │   ├── context/        # React context providers
│   │   ├── pages/          # Page components
│   │   ├── services/       # API service functions
│   │   ├── styles/         # CSS styles
│   │   └── utils/          # Utility functions
│   ├── package.json        # Node dependencies
│   └── vite.config.ts      # Vite configuration
│
├── README.md               # Project documentation
├── AUTHENTICATION.md       # Authentication guide
├── CONTRIBUTING.md         # Contribution guidelines
├── USER_MANUAL.md          # User documentation
├── CHANGELOG.md            # Version history
├── LICENSE                 # AGPLv3 license
└── .gitignore              # Git ignore rules
```

## Development Guidelines

### Backend (Python/FastAPI)

**Key Principles:**
- Offline-first: No cloud APIs for core functionality
- CPU-only processing: No GPU/CUDA dependencies
- Local storage: SQLite for data persistence
- Type safety: Use Pydantic models for validation

**Code Style:**
- Follow PEP 8
- Use type hints for all functions
- Write docstrings for public APIs
- Maximum line length: 100 characters
- Use meaningful variable names

**Example Pattern:**
```python
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/feature", tags=["Feature"])

class RequestModel(BaseModel):
    field: str

class ResponseModel(BaseModel):
    result: str

@router.post("/endpoint", response_model=ResponseModel)
def endpoint(request: RequestModel):
    """
    Endpoint description.
    
    Args:
        request: Request data
        
    Returns:
        Response data
    """
    try:
        # Business logic here
        return ResponseModel(result="success")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
```

### Frontend (React/TypeScript)

**Key Principles:**
- Type safety: Use TypeScript interfaces
- Component structure: Functional components with hooks
- State management: React Context for global state
- API communication: Centralized service functions

**Code Style:**
- Use TypeScript for all new code
- Functional components with hooks
- Meaningful component and variable names
- JSDoc comments for complex functions

**Example Pattern:**
```typescript
interface ComponentProps {
  data: string;
  onAction: (value: string) => void;
}

export function Component({ data, onAction }: ComponentProps) {
  const [state, setState] = useState<string>("");
  
  useEffect(() => {
    // Effect logic
  }, [data]);
  
  const handleClick = () => {
    onAction(state);
  };
  
  return (
    <div className="component">
      {/* JSX */}
    </div>
  );
}
```

## Critical Rules

### DO NOT:
- ❌ Add cloud API dependencies for core functionality
- ❌ Use GPU/CUDA dependencies
- ❌ Commit secrets or API keys
- ❌ Modify database schema without migration
- ❌ Break existing API contracts
- ❌ Remove or modify existing tests without discussion

### ALWAYS:
- ✅ Use local processing for core features
- ✅ Write tests for new features
- ✅ Update documentation for changes
- ✅ Follow existing code patterns
- ✅ Use type hints/TypeScript
- ✅ Handle errors gracefully
- ✅ Add logging for important operations

## Common Tasks

### Adding a New API Endpoint

1. Create Pydantic models in `backend/app/schemas/`
2. Implement endpoint in `backend/app/api/`
3. Register router in `backend/app/main.py`
4. Add frontend service function in `frontend/src/services/api.ts`
5. Update TypeScript types
6. Test the endpoint

### Adding a New Frontend Component

1. Create component in `frontend/src/components/`
2. Export from `frontend/src/components/index.ts`
3. Add styles to `frontend/src/styles/global.css`
4. Integrate into page component
5. Test in development server

### Adding a New Document Parser

1. Create parser in `backend/app/parser/`
2. Register in `backend/app/parser/parser_factory.py`
3. Update `SUPPORTED_TEXT_EXTENSIONS` in upload API
4. Test with sample documents

## Testing

### Backend Tests
```bash
cd backend
pytest tests/ -v
```

### Frontend Tests
```bash
cd frontend
npm test
```

## Environment Setup

### Backend
```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/macOS
pip install -r requirements.txt
copy .env.example .env  # Windows
cp .env.example .env  # Linux/macOS
uvicorn app.main:app --reload
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

## Important Notes

1. **Authentication**: Uses Telegram bot QR code authentication (see AUTHENTICATION.md)
2. **Database**: SQLite for local storage
3. **Processing**: CPU-only, no GPU required
4. **Offline**: Core functionality works without internet
5. **Privacy**: All data stored locally

## Commit Message Format

Use conventional commits:
- `feat:` - New features
- `fix:` - Bug fixes
- `docs:` - Documentation changes
- `style:` - Formatting changes
- `refactor:` - Code refactoring
- `test:` - Adding tests
- `chore:` - Maintenance tasks

Example: `feat: add OCR support for scanned PDFs`

## Questions?

Refer to:
- README.md - Project overview
- AUTHENTICATION.md - Authentication setup
- CONTRIBUTING.md - Contribution guidelines
- USER_MANUAL.md - User documentation

---

**Last Updated**: 2025
**Maintainers**: Second Brain AI Team