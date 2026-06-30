import logging
from pathlib import Path

import numpy as np

from app.database.sqlite import get_connection
from app.embeddings.embedding_model import EmbeddingModel
from app.llm.local_llm import LocalLLM
from app.vectordb.faiss_manager import FAISSManager

logger = logging.getLogger(__name__)


class RAGService:
    """
    Offline RAG Service.

    Each uploaded document becomes the active knowledge base.
    Previous vectors are cleared from memory, while SQLite keeps
    historical uploads available for document-scoped chat.
    """

    def __init__(self):
        self.embedding_model = EmbeddingModel()
        self.vector_store = FAISSManager(
            dimension=self.embedding_model.embedding_dimension()
        )
        self.llm = LocalLLM()
        self.initialized = True

    def init_index_from_db(self):
        """
        Disabled.

        We DO NOT preload every previous document because the
        application should answer from the document the user
        uploaded most recently.
        """
        self.initialized = True

    def add_document_chunks(self, document_id: int, filename: str, chunks: list[str]):
        """
        Replace the current knowledge base with the newly uploaded document.
        """
        if not chunks:
            return

        try:
            logger.info("Clearing previous vector index...")
            self.vector_store.clear()

            logger.info("Generating embeddings...")
            embeddings = self.embedding_model.encode(chunks)
            metadata = [
                {
                    "content": chunk,
                    "source": filename,
                    "document_id": document_id,
                }
                for chunk in chunks
            ]

            self.vector_store.add_chunks(metadata, embeddings)
            logger.info("%s chunks indexed successfully for %s", len(chunks), filename)
        except Exception as e:
            logger.exception(e)

    def _search_document_chunks(
        self, question: str, document_id: int, top_k: int = 5
    ) -> list[dict]:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """
            SELECT chunks.content, documents.filename
            FROM chunks
            JOIN documents ON chunks.document_id = documents.id
            WHERE documents.id = ?
            ORDER BY chunks.chunk_index ASC
            """,
            (document_id,),
        )
        rows = cursor.fetchall()
        conn.close()

        if not rows:
            return []

        contents = [content for content, filename in rows]
        filenames = [filename for content, filename in rows]
        chunk_embeddings = self.embedding_model.encode(contents)
        query_embedding = self.embedding_model.encode(question)[0]

        scores = []
        for index, chunk_embedding in enumerate(chunk_embeddings):
            distance = np.linalg.norm(chunk_embedding - query_embedding)
            scores.append((distance, index))

        scores.sort(key=lambda item: item[0])
        return [
            {
                "content": contents[index],
                "source": filenames[index],
                "document_id": document_id,
            }
            for distance, index in scores[:top_k]
        ]

    def _get_document_filename(self, document_id: int) -> str | None:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT filename FROM documents WHERE id = ?", (document_id,))
        row = cursor.fetchone()
        conn.close()
        return row[0] if row else None

    def _is_filename_question(self, question: str) -> bool:
        normalized_question = question.lower()
        return (
            "pdf name" in normalized_question
            or "file name" in normalized_question
            or "filename" in normalized_question
            or "document name" in normalized_question
            or "what is the name" in normalized_question
            or "name of pdf" in normalized_question
            or "name of the pdf" in normalized_question
        )

    def _filename_answer(self, filename: str, language: str) -> str:
        pdf_name = Path(filename).stem
        normalized_language = self._normalize_language(language)
        if normalized_language == "hindi":
            return f"PDF का नाम {pdf_name} है।"
        if normalized_language == "telugu":
            return f"PDF పేరు {pdf_name}."
        return f"The PDF name is {pdf_name}."

    def _normalize_language(self, language: str) -> str:
        normalized_language = language.strip().lower()
        if normalized_language in {"hindi", "telugu"}:
            return normalized_language
        return "english"

    def _prompt_language(self, language: str) -> str:
        normalized_language = self._normalize_language(language)
        if normalized_language == "hindi":
            return "Hindi using Devanagari script"
        if normalized_language == "telugu":
            return "Telugu using Telugu script"
        return "English"

    def _no_passage_answer(self, document_id: int | None, language: str) -> str:
        normalized_language = self._normalize_language(language)
        if normalized_language == "hindi":
            return "इस दस्तावेज़ में संबंधित जानकारी नहीं मिली।"
        if normalized_language == "telugu":
            return "ఈ పత్రంలో సంబంధిత సమాచారం కనబడలేదు."
        scope = "current document" if document_id is not None else "uploaded document"
        return f"No relevant document passages were found in the {scope}."

    def _offline_answer(self, passage: str, language: str) -> str:
        first_sentence = passage.strip().split(".")[0].strip()
        normalized_language = self._normalize_language(language)
        if normalized_language == "hindi":
            return f"लोकल LLM ऑफलाइन है, सबसे नज़दीकी उत्तर है: {first_sentence}।"
        if normalized_language == "telugu":
            return f"లోకల్ LLM ఆఫ్‌లైన్‌లో ఉంది, దగ్గరి సమాధానం: {first_sentence}."
        return f"Local LLM is offline, but the closest match is: {first_sentence}."

    def answer_question(
        self,
        question: str,
        document_id: int | None = None,
        language: str = "English",
    ) -> dict:
        """
        Searches documents semantically and queries LLM for a retrieved response.
        """
        try:
            if document_id is not None and self._is_filename_question(question):
                filename = self._get_document_filename(document_id)
                if filename:
                    return {
                        "answer": self._filename_answer(filename, language),
                        "sources": [filename],
                    }

            if document_id is not None:
                retrieved = self._search_document_chunks(
                    question, document_id=document_id, top_k=5
                )
                scope_instruction = (
                    "Use only the passages from the selected uploaded document. "
                    "If the answer is not present in those passages, say that it was not found in the current document."
                )
            else:
                query_embedding = self.embedding_model.encode(question)[0]
                retrieved = self.vector_store.search(query_embedding, top_k=5)
                scope_instruction = (
                    "Use only the passages from the active uploaded document. "
                    "If the answer is not present in those passages, say that it was not found in the uploaded document."
                )

            if not retrieved:
                return {
                    "answer": self._no_passage_answer(document_id, language),
                    "sources": [],
                }

            context_blocks = []
            sources = set()
            for item in retrieved:
                context_blocks.append(
                    f"Document: {item['source']}\nPassage: {item['content']}"
                )
                sources.add(item["source"])

            context_str = "\n\n".join(context_blocks)
            prompt = (
                "You are Second Brain AI, a helpful personal knowledge assistant.\n"
                f"{scope_instruction}\n"
                f"Answer in {self._prompt_language(language)}.\n"
                "Give one short, accurate sentence with the direct solution only. "
                "Do not add extra explanation unless the answer would be wrong without it.\n\n"
                "=== Context Passages ===\n"
                f"{context_str}\n\n"
                "=== Question ===\n"
                f"{question}\n\n"
                "=== Answer ==="
            )

            answer = self.llm.generate(prompt)
            if not answer:
                answer = self._offline_answer(retrieved[0]["content"], language)

            return {
                "answer": answer,
                "sources": list(sources),
            }
        except Exception as e:
            logger.exception(e)
            return {
                "answer": f"An error occurred while answering your question: {str(e)}",
                "sources": [],
            }


rag_service = RAGService()
