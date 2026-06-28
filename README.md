# 🧠 Second Brain AI

> **Your Personal AI Knowledge Assistant**

An **offline-first AI-powered knowledge management system** that helps users organize, search, and interact with their personal knowledge using Natural Language Processing and Retrieval-Augmented Generation (RAG).

Instead of manually searching through folders, notes, PDFs, images, or recordings, users can simply ask questions, retrieve information instantly, generate summaries, create flashcards, and build a long-term knowledge base.

---

# 📖 Table of Contents

* Overview
* Problem Statement
* Solution
* Features
* Workflow
* System Architecture
* Tech Stack
* Project Structure
* Installation
* Usage
* API Endpoints
* Future Scope
* Team Members
* License

---

# 📌 Overview

People consume information from many different sources every day, including:

* PDFs
* Research papers
* Class notes
* Books
* Images
* Audio recordings
* Videos
* Meeting notes
* Personal ideas

Most of this information becomes difficult to organize and even harder to retrieve later.

Second Brain AI solves this problem by creating a centralized AI-powered knowledge system that understands your documents and lets you interact with them using natural language.

---

# 🎯 Problem Statement

Managing personal knowledge is becoming increasingly difficult because information is spread across multiple platforms.

Traditional search systems rely on exact keywords and folder structures, making it hard to retrieve meaningful information.

Users often spend significant time searching for notes they already have instead of using that knowledge effectively.

---

# 💡 Solution

Second Brain AI transforms personal documents into an intelligent knowledge base.

The system:

* Extracts text from uploaded files
* Creates semantic embeddings
* Stores them in a vector database
* Retrieves relevant information using RAG
* Generates accurate AI responses using a local language model

Users can simply ask questions like:

> "Summarize my Machine Learning notes."

> "What were the action items from yesterday's meeting?"

> "Generate interview questions from my resume."

---

# ✨ Features

## 📂 Document Upload

Supports multiple file formats:

* PDF
* DOCX
* TXT
* Markdown
* Images
* Audio
* Video Transcripts

---

## 📄 Smart Text Extraction

Automatically extracts content using:

* PDF Parser
* OCR
* Speech-to-Text
* Document Readers

---

## 🤖 AI Chat

Chat directly with uploaded documents.

Examples:

* Explain this chapter
* Summarize this research paper
* What is the conclusion?
* Compare these two PDFs

---

## 🔍 Semantic Search

Search by meaning rather than exact keywords.

---

## 📚 AI Summaries

Generate:

* Short summaries
* Detailed summaries
* Bullet points
* Key concepts

---

## 🧠 Long-Term Memory

Remember important information.

Example:

Remember my startup idea.

Later:

Continue working on my startup idea.

---

## 📝 Flashcard Generator

Automatically generates revision flashcards.

---

## ❓ Quiz Generator

Creates MCQs and practice questions.

---

## 🏷 Smart Tagging

Automatically categorizes uploaded content.

---

## 🗺 Knowledge Graph

Visualizes relationships between ideas.

---

## 📅 Daily Dashboard

Displays:

* Recent uploads
* Pending tasks
* Frequently accessed notes
* AI recommendations

---

## 🔒 Offline-First

Runs locally without requiring an internet connection.

---

# ⚙ Workflow

```text
User Uploads Files
        │
        ▼
Document Parsing
        │
        ▼
Text Extraction
        │
        ▼
Chunking
        │
        ▼
Embedding Generation
        │
        ▼
FAISS Vector Database
        │
        ▼
Retrieve Relevant Chunks
        │
        ▼
Local LLM
        │
        ▼
AI Response
```

---

# 🏗 System Architecture

```text
                  User
                    │
                    ▼
          Upload Documents
                    │
                    ▼
        Document Processing Layer
     ┌──────────┬───────────┬──────────┐
     ▼          ▼           ▼
   PDF Parser   OCR      Speech-to-Text
     │          │           │
     └──────────┴───────────┘
                │
                ▼
         Text Extraction
                │
                ▼
          Text Chunking
                │
                ▼
      Embedding Generation
                │
                ▼
        FAISS Vector Store
                │
                ▼
        RAG Retrieval Engine
                │
                ▼
      Local Language Model
                │
                ▼
          AI Generated Answer
```

---

# 🛠 Tech Stack

## Frontend

* React
* Vite
* TypeScript
* Tailwind CSS
* Shadcn UI

## Backend

* FastAPI
* Python

## AI

* LangChain
* LlamaIndex
* Sentence Transformers

## Local LLM

* Llama.cpp
* Ollama

## Vector Database

* FAISS

## OCR

* Tesseract OCR

## Speech Recognition

* Whisper.cpp

## Database

* SQLite

## Document Parsing

* PyMuPDF
* python-docx

---

# 📂 Project Structure

```text
second-brain-ai/
│
├── README.md
├── LICENSE
├── .gitignore
├── requirements.txt
├── docker-compose.yml
├── Dockerfile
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
│   │   ├── auth/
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

# 🚀 Installation

## Clone Repository

```bash
git clone https://github.com/your-username/second-brain-ai.git
```

```bash
cd second-brain-ai
```

---

## Backend Setup

```bash
cd backend

python -m venv venv

source venv/bin/activate
```

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run FastAPI

```bash
uvicorn app.main:app --reload
```

---

## Frontend Setup

```bash
cd frontend
```

```bash
npm install
```

```bash
npm run dev
```

---

# 🚀 Usage

1. Upload your documents.
2. AI extracts the text.
3. Documents are indexed into FAISS.
4. Ask questions naturally.
5. Receive accurate AI-powered answers.
6. Generate summaries, flashcards, quizzes, and notes.

---

# 🌐 API Endpoints

| Method | Endpoint      | Description          |
| ------ | ------------- | -------------------- |
| POST   | `/upload`     | Upload documents     |
| POST   | `/chat`       | Chat with documents  |
| GET    | `/search`     | Semantic search      |
| GET    | `/notes`      | Retrieve notes       |
| POST   | `/summary`    | Generate summaries   |
| POST   | `/quiz`       | Generate quiz        |
| POST   | `/flashcards` | Generate flashcards  |
| GET    | `/history`    | Conversation history |

---

# 🔮 Future Scope

* AI Agent Automation
* Calendar Integration
* Email Integration
* Browser Extension
* Mobile Application
* Voice Assistant
* Knowledge Graph Visualization
* Cloud Synchronization
* Multi-language Support
* Team Collaboration
* AI Study Planner
* Smart Reminders

---

# 👥 Team Members

| Name              | Role                              |
| ----------------- | --------------------------------- |
| **Pooja Kumawat** | AI Backend, RAG Pipeline, FastAPI |
| **Akshitha**      | Frontend Development, UI/UX       |

---

# 🤝 Contributing

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Push to your branch.
5. Open a Merge Request.

---

# 📄 License

This project is licensed under the **MIT License**.

---

# 🙏 Acknowledgements

* FastAPI
* React
* FAISS
* LangChain
* LlamaIndex
* PyMuPDF
* Sentence Transformers
* Ollama
* Llama.cpp
* Whisper.cpp
* Tesseract OCR

---

## ⭐ Why Second Brain AI?

Second Brain AI is designed to help students, developers, researchers, and professionals build a **personal AI-powered knowledge repository** that works offline, respects privacy, and makes information retrieval effortless.

> **"Your knowledge deserves a better memory."**