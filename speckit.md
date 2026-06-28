# SPECKIT.md

# 🧠 Second Brain AI — Spec Kit

## 1. Project Title

**Second Brain AI**

---

## 2. One-Line Description

Second Brain AI is an offline-first personal knowledge assistant that helps users upload, organize, search, summarize, and chat with their documents using AI and RAG.

---

## 3. Problem Statement

Students and professionals collect information from PDFs, notes, images, audio recordings, articles, and personal ideas. Over time, this information becomes scattered and difficult to retrieve.

Traditional folder-based storage and keyword search are not enough because users may not remember exact file names or words.

Second Brain AI solves this by creating a personal AI knowledge base where users can ask natural language questions and get answers from their own uploaded content.

---

## 4. Proposed Solution

The system allows users to upload documents and notes. The backend extracts text, breaks it into chunks, generates embeddings, and stores them in a FAISS vector database.

When the user asks a question, the system retrieves the most relevant content and generates an answer using a local or lightweight LLM.

The goal is to make personal knowledge easy to store, search, and reuse.

---

## 5. Target Users

* Students
* Developers
* Researchers
* Working professionals
* Hackathon teams
* Content creators

---

## 6. Core Features

### 6.1 Document Upload

Users can upload:

* PDF files
* Text files
* Notes
* Images
* Audio files

---

### 6.2 Text Extraction

The system extracts text from uploaded content using:

* PDF parser
* OCR for images
* Speech-to-text for audio
* Basic text reader for `.txt` files

---

### 6.3 Knowledge Indexing

Extracted content is:

1. Cleaned
2. Split into chunks
3. Converted into embeddings
4. Stored in FAISS vector database

---

### 6.4 AI Chat with Knowledge Base

Users can ask questions like:

* What is this document about?
* Summarize my notes.
* Explain this topic simply.
* What are the key points?
* Generate revision questions.

---

### 6.5 Semantic Search

Users can search based on meaning, not just exact keywords.

Example:

Searching for:

```text
exam preparation
```

can return notes related to revision, important questions, summaries, and concepts.

---

### 6.6 Summarization

The AI can generate:

* Short summaries
* Detailed summaries
* Bullet-point notes
* Key takeaways

---

### 6.7 Flashcards and Quiz Generation

The system can create:

* Flashcards
* MCQs
* Short-answer questions
* Revision notes

---

### 6.8 Offline-First Support

The project is designed to work locally using:

* FAISS
* Local document storage
* Local embeddings
* Local LLM through Ollama or Llama.cpp

---

## 7. Non-Functional Requirements

### 7.1 Performance

* Upload processing should complete within a reasonable time for small and medium documents.
* Search results should be returned quickly using FAISS.

### 7.2 Privacy

* User files should be stored locally.
* The system should avoid sending private documents to external services in offline mode.

### 7.3 Usability

* Interface should be simple and beginner-friendly.
* Upload, search, and chat should be easy to access.

### 7.4 Scalability

* The system should support adding more file types later.
* Vector storage should be modular.

### 7.5 Reliability

* Invalid files should be handled safely.
* Errors should show clear messages to the user.

---

## 8. Tech Stack

### Frontend

* React
* Vite
* TypeScript
* Tailwind CSS

### Backend

* FastAPI
* Python

### AI / RAG

* Sentence Transformers
* FAISS
* LangChain or custom RAG pipeline
* Ollama or Llama.cpp

### Document Processing

* PyMuPDF
* python-docx
* Tesseract OCR
* Whisper.cpp

### Database

* SQLite

---

## 9. System Workflow

```text
User Uploads File
        ↓
File Stored Locally
        ↓
Text Extraction
        ↓
Text Cleaning
        ↓
Chunking
        ↓
Embedding Generation
        ↓
FAISS Vector Storage
        ↓
User Asks Question
        ↓
Relevant Chunks Retrieved
        ↓
LLM Generates Answer
        ↓
Answer Displayed to User
```

---

## 10. System Architecture

```text
Frontend React App
        |
        | REST API
        |
FastAPI Backend
        |
        |-------------------
        |                  |
Document Parser       RAG Pipeline
        |                  |
Text Extraction       Embeddings
        |                  |
Local Storage         FAISS Vector DB
        |                  |
        |------ Local LLM ---
                  |
              AI Response
```

---

## 11. API Specification

### 11.1 Health Check

```http
GET /
```

Response:

```json
{
  "status": "Second Brain AI backend running"
}
```

---

### 11.2 Upload File

```http
POST /upload
```

Request:

```text
file: PDF / TXT / DOCX / Image / Audio
```

Response:

```json
{
  "message": "File uploaded and indexed successfully",
  "filename": "notes.pdf"
}
```

---

### 11.3 Chat with Documents

```http
POST /chat
```

Request:

```json
{
  "question": "Summarize my notes"
}
```

Response:

```json
{
  "answer": "Your notes explain the basics of machine learning...",
  "sources": ["notes.pdf"]
}
```

---

### 11.4 Semantic Search

```http
GET /search?query=machine learning
```

Response:

```json
{
  "results": [
    {
      "source": "ml_notes.pdf",
      "content": "Machine learning is a branch of AI..."
    }
  ]
}
```

---

### 11.5 Generate Summary

```http
POST /summary
```

Request:

```json
{
  "filename": "chapter1.pdf"
}
```

Response:

```json
{
  "summary": "This chapter introduces..."
}
```

---

### 11.6 Generate Quiz

```http
POST /quiz
```

Request:

```json
{
  "topic": "Operating System"
}
```

Response:

```json
{
  "questions": [
    "What is deadlock?",
    "Explain paging.",
    "What is virtual memory?"
  ]
}
```

---

## 12. Data Flow

```text
Uploaded File
   → Extracted Text
   → Text Chunks
   → Embeddings
   → FAISS Index
   → Retrieved Context
   → LLM Prompt
   → Final Answer
```

---

## 13. Database Design

### Users Table

| Field      | Type     | Description           |
| ---------- | -------- | --------------------- |
| id         | Integer  | Primary key           |
| name       | Text     | User name             |
| email      | Text     | User email            |
| created_at | DateTime | Account creation time |

### Documents Table

| Field      | Type     | Description                  |
| ---------- | -------- | ---------------------------- |
| id         | Integer  | Primary key                  |
| filename   | Text     | Uploaded file name           |
| file_type  | Text     | PDF, TXT, DOCX, Image, Audio |
| file_path  | Text     | Local file path              |
| created_at | DateTime | Upload time                  |

### Chat History Table

| Field      | Type     | Description      |
| ---------- | -------- | ---------------- |
| id         | Integer  | Primary key      |
| question   | Text     | User question    |
| answer     | Text     | AI response      |
| source     | Text     | Related document |
| created_at | DateTime | Chat time        |

---

## 14. Project Structure

```text
second-brain-ai/
│
├── README.md
├── SPECKIT.md
├── LICENSE
├── .gitignore
├── requirements.txt
├── .env.example
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── assets/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── hooks/
│   │   ├── context/
│   │   ├── services/
│   │   ├── utils/
│   │   ├── styles/
│   │   ├── App.tsx
│   │   └── main.tsx
│   ├── package.json
│   └── vite.config.ts
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── parser/
│   │   ├── rag/
│   │   ├── vectordb/
│   │   ├── llm/
│   │   ├── speech/
│   │   ├── ocr/
│   │   ├── memory/
│   │   ├── database/
│   │   ├── utils/
│   │   └── main.py
│   │
│   ├── uploads/
│   ├── vector_store/
│   ├── database/
│   └── requirements.txt
│
├── models/
├── data/
├── docs/
├── scripts/
└── tests/
```

---

## 15. MVP Scope

The first version will include:

* File upload
* PDF/TXT text extraction
* Chunking
* Embedding generation
* FAISS vector storage
* Chat with uploaded documents
* Basic summary generation
* Simple React UI
* FastAPI backend

---

## 16. Out of Scope for MVP

These can be added later:

* Full audio/video processing
* Team collaboration
* Mobile app
* Browser extension
* Calendar integration
* Email integration
* Advanced knowledge graph
* Cloud sync

---

## 17. Work Division

| Member        | Responsibility                                        |
| ------------- | ----------------------------------------------------- |
| Pooja Kumawat | Backend, FastAPI, RAG pipeline, FAISS, AI integration |
| Akshitha      | Frontend, UI/UX, pages, upload screen, chat screen    |

---

## 18. Development Plan

### Day 1

* Finalize idea
* Create README
* Create SPECKIT
* Setup repository
* Create project structure

### Day 2

* Backend setup
* File upload API
* PDF/TXT extraction
* Basic frontend layout

### Day 3

* Chunking
* Embeddings
* FAISS storage
* Search endpoint

### Day 4

* Chat endpoint
* Summary endpoint
* Frontend integration

### Day 5

* Testing
* Bug fixing
* Documentation
* Demo preparation

---

## 19. Issues Plan

| Issue                        | Assignee         | Estimate | Due Date |
| ---------------------------- | ---------------- | -------- | -------- |
| Setup project structure      | Pooja            | 1 hour   | Day 1    |
| Create README and SPECKIT    | Pooja            | 1 hour   | Day 1    |
| Build frontend layout        | Akshitha         | 3 hours  | Day 2    |
| Create file upload API       | Pooja            | 3 hours  | Day 2    |
| Add PDF/TXT parser           | Pooja            | 3 hours  | Day 2    |
| Implement chunking           | Pooja            | 2 hours  | Day 3    |
| Add embeddings               | Pooja            | 3 hours  | Day 3    |
| Integrate FAISS              | Pooja            | 3 hours  | Day 3    |
| Build chat UI                | Akshitha         | 4 hours  | Day 4    |
| Create chat endpoint         | Pooja            | 3 hours  | Day 4    |
| Connect frontend and backend | Pooja & Akshitha | 4 hours  | Day 4    |
| Testing and documentation    | Pooja & Akshitha | 4 hours  | Day 5    |

---

## 20. Risks and Mitigation

| Risk                      | Mitigation                               |
| ------------------------- | ---------------------------------------- |
| Local LLM may be slow     | Use lightweight model                    |
| Large files may take time | Limit file size in MVP                   |
| OCR may be inaccurate     | Start with PDF/TXT first                 |
| FAISS index may reset     | Save index locally                       |
| UI integration delays     | Build backend and frontend independently |

---

## 21. Success Criteria

The project will be considered successful if:

* User can upload a PDF or TXT file.
* System extracts text correctly.
* Text is indexed into FAISS.
* User can ask questions.
* AI returns relevant answers.
* Basic UI works smoothly.
* README and SPECKIT are complete.

---

## 22. Future Enhancements

* Voice note upload
* Image OCR
* Video transcript support
* Knowledge graph
* Flashcards
* Quiz generator
* Daily learning dashboard
* Multi-language support
* Browser extension
* Mobile app
* Cloud sync

---

## 23. Final Goal

To build a privacy-focused AI assistant that helps users turn scattered information into an organized, searchable, and useful personal knowledge base.