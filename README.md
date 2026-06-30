# 🧠 Second Brain AI – Offline Intelligent Knowledge Organizer

**Build AI that runs anywhere.**

Second Brain AI is an **offline-first, CPU-powered knowledge management assistant** that transforms unstructured documents into structured, searchable knowledge. Instead of relying on cloud services, it performs document parsing, preprocessing, structured extraction, and local storage entirely on the user's device.

The application accepts documents such as **PDF, PPTX, and TXT files**, extracts meaningful information, converts it into structured data, stores it locally, and prepares it for intelligent offline retrieval—all without requiring an internet connection.

---
#Live URL:- https://frontend-715yhrxm3-bubby19.vercel.app/

# 🚀 Problem Statement

Managing large numbers of documents is difficult because information is scattered across PDFs, presentations, and text files. Searching manually consumes time, and most AI-powered knowledge management systems depend on cloud APIs, making them unusable in environments with limited or no internet connectivity.

Second Brain AI solves this problem by creating an offline digital knowledge base that automatically extracts structured information from uploaded documents using CPU-only processing.

---

# 💡 Solution

Second Brain AI processes documents locally and converts them into structured knowledge that can be stored, searched, and reused.

The workflow includes:

* Upload local documents
* Extract document text
* Clean and preprocess content
* Split into semantic chunks
* Store document metadata and chunks in SQLite
* Generate structured JSON
* Enable offline retrieval and future knowledge search

No cloud APIs are required for the core workflow.

---

# ✨ Features

✅ Offline-first architecture

✅ CPU-only processing

✅ Local document parsing

✅ PDF support

✅ PPTX support

✅ TXT support

✅ Automatic text cleaning

✅ Intelligent document chunking

✅ SQLite local database

✅ Structured JSON generation

✅ Local document metadata storage

✅ Chunk storage for retrieval

✅ FastAPI REST API

✅ Swagger API documentation

✅ Frontend integration support

---

# 🧠 How It Works

```text
Documents (PDF / PPTX / TXT)
             │
             ▼
     Local Document Parser
             │
             ▼
      Text Preprocessing
(Cleaning + Normalization)
             │
             ▼
      Intelligent Chunking
             │
             ▼
      Structured Extraction
             │
             ▼
        SQLite Database
             │
             ▼
 Structured Knowledge Records
             │
      ├────────► JSON Output
      │
      └────────► Offline Retrieval
```

---

# 📥 Input

Supported document formats:

* PDF
* PPTX
* TXT

Example:

```
ResearchPaper.pdf
```

or

```
OperatingSystemsNotes.pptx
```

or

```
notes.txt
```

---

# 📤 Output

Example Structured JSON

```json
{
  "document_name": "ResearchPaper.pdf",
  "document_type": "PDF",
  "text_length": 12584,
  "chunks_created": 18,
  "structured_data": {
    "title": "Artificial Intelligence",
    "summary": "Introduction to AI concepts...",
    "key_points": [
      "Machine Learning",
      "Neural Networks",
      "Computer Vision"
    ]
  }
}
```

---

# 🛠️ Tech Stack

## Frontend

* React.js
* Vite
* Tailwind CSS
* JavaScript
* Fetch API

## Backend

* FastAPI
* Python

## AI Processing

* Local CPU Processing
* Offline Structured Extraction

## Document Parsing

* PyMuPDF
* python-pptx
* Built-in TXT Parser

## Preprocessing

* Custom Text Cleaner
* Document Chunking

## Database

* SQLite

## Storage

* Local File Storage

## API

* FastAPI REST API
* Swagger UI

---

# 📂 Project Structure

```text
second-brain-ai/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── upload.py
│   │   │
│   │   ├── database/
│   │   │   └── sqlite.py
│   │   │
│   │   ├── parser/
│   │   │   ├── parser_factory.py
│   │   │   ├── pdf_parser.py
│   │   │   ├── pptx_parser.py
│   │   │   └── txt_parser.py
│   │   │
│   │   ├── preprocessing/
│   │   │   ├── cleaner.py
│   │   │   └── chunker.py
│   │   │
│   │   ├── services/
│   │   │   └── structured_extractor.py
│   │   │
│   │   ├── schemas/
│   │   ├── embeddings/
│   │   ├── vectordb/
│   │   ├── llm/
│   │   ├── ocr/
│   │   ├── speech/
│   │   ├── utils/
│   │   ├── config.py
│   │   └── main.py
│   │
│   ├── uploads/
│   ├── database/
│   │   └── second_brain.db
│   └── requirements.txt
│
├── frontend/
│
├── README.md
├── CONTRIBUTING.md
├── CHANGELOG.md
├── LICENSE
├── .pre-commit-config.yaml
└── .gitignore
```
## CPU-First Runtime

Second Brain AI runs core processing locally on CPU.

- Runtime: Python + FastAPI
- AI processing: rule-based offline structured extractor
- Storage: SQLite
- GPU/CUDA: Not used
- Cloud APIs: Not used
- Internet: Not required for core upload, parsing, chunking, extraction, and storage

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://code.swecha.org/Pooja_kumawat/second-brain-ai.git
cd second-brain-ai
```

---

## Backend Setup

Create virtual environment

```bash
python -m venv venv
```

Activate

### Windows

```bash
venv\Scripts\activate
```

### Linux/macOS

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run backend

```bash
uvicorn app.main:app --reload
```

---

## Frontend

```bash
cd frontend
npm install
npm run dev
```

---

# 📸 Demo Workflow

1. Upload PDF, PPTX, or TXT document.
2. Local parser extracts document text.
3. Text is cleaned and normalized.
4. Content is divided into chunks.
5. Metadata and chunks are stored in SQLite.
6. Structured JSON is generated.
7. Knowledge becomes available for offline retrieval.

---

# 🎯 Hackathon Compatibility

## ✔ CPU-First

* Runs entirely on CPU
* No GPU required
* No CUDA

## ✔ Offline-First

* No cloud APIs
* Local processing only
* Works without internet

## ✔ Structured Output

Converts unstructured documents into structured JSON and stores them in SQLite.

## ✔ Local Storage

* SQLite database
* Local uploads
* Local knowledge storage

## ✔ Open Source

Licensed under GNU AGPL v3.0.

---

# 🚀 Future Enhancements

* Offline semantic search
* FAISS vector database
* Local embedding generation
* Knowledge graph visualization
* Flashcard generation
* Quiz generation
* OCR for scanned documents
* Audio transcription
* Local LLM integration (llama.cpp)
* Multi-document question answering
* Offline chatbot
* Progressive Web App (PWA)

## 🔐 Authentication

Second Brain AI includes a QR code authentication system powered by a Telegram bot. Users can authenticate by scanning a QR code and clicking a button in Telegram, providing a secure and user-friendly login experience without passwords.

For detailed authentication setup and usage instructions, see [AUTHENTICATION.md](AUTHENTICATION.md).

---

# 👥 Team

**Team Name:** Second Brain AI

### Members

* Pooja Kumawat
* Akshitha

---

# 📄 License

This project is licensed under the **GNU Affero General Public License v3.0 (AGPL-3.0)**.

See the **LICENSE** file for details.

---

# ⭐ Why Second Brain AI?

Second Brain AI demonstrates that intelligent document understanding does not require cloud infrastructure. By combining offline document parsing, structured knowledge extraction, SQLite storage, and CPU-first processing, it provides a practical AI-powered knowledge management solution that continues to work even when the internet is unavailable.
