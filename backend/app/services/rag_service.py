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

    def _normalize_language(self, language: str) -> str:
        normalized_language = language.strip().lower()
        if normalized_language in {"hindi", "telugu"}:
            return normalized_language
        return "english"

    def _prompt_language(self, language: str) -> str:
        normalized_language = self._normalize_language(language)
        if normalized_language == "hindi":
            return (
                "Hindi only, using Devanagari script. Do not answer in English "
                "except for file names, product names, or code terms."
            )
        if normalized_language == "telugu":
            return (
                "Telugu only, using Telugu script. Do not answer in English "
                "except for file names, product names, or code terms."
            )
        return "English only"

    def _uses_selected_language(self, answer: str, language: str) -> bool:
        normalized_language = self._normalize_language(language)
        if normalized_language == "hindi":
            return any("\u0900" <= character <= "\u097f" for character in answer)
        if normalized_language == "telugu":
            return any("\u0c00" <= character <= "\u0c7f" for character in answer)
        return True

    def _filename_answer(self, filename: str, language: str) -> str:
        pdf_name = Path(filename).stem
        normalized_language = self._normalize_language(language)
        if normalized_language == "hindi":
            return f"PDF \u0915\u093e \u0928\u093e\u092e {pdf_name} \u0939\u0948\u0964"
        if normalized_language == "telugu":
            return f"PDF \u0c2a\u0c47\u0c30\u0c41 {pdf_name}."
        return f"The PDF name is {pdf_name}."

    def _no_passage_answer(self, document_id: int | None, language: str) -> str:
        normalized_language = self._normalize_language(language)
        if normalized_language == "hindi":
            return "\u0907\u0938 \u0926\u0938\u094d\u0924\u093e\u0935\u0947\u091c\u093c \u092e\u0947\u0902 \u0938\u0902\u092c\u0902\u0927\u093f\u0924 \u091c\u093e\u0928\u0915\u093e\u0930\u0940 \u0928\u0939\u0940\u0902 \u092e\u093f\u0932\u0940\u0964"
        if normalized_language == "telugu":
            return "\u0c08 \u0c2a\u0c24\u0c4d\u0c30\u0c02\u0c32\u0c4b \u0c38\u0c02\u0c2c\u0c02\u0c27\u0c3f\u0c24 \u0c38\u0c2e\u0c3e\u0c1a\u0c3e\u0c30\u0c02 \u0c15\u0c28\u0c2c\u0c21\u0c32\u0c47\u0c26\u0c41."
        scope = "current document" if document_id is not None else "uploaded document"
        return f"No relevant document passages were found in the {scope}."

    def _offline_answer(self, language: str) -> str:
        normalized_language = self._normalize_language(language)
        if normalized_language == "hindi":
            return "\u0932\u094b\u0915\u0932 LLM \u0911\u092b\u0932\u093e\u0907\u0928 \u0939\u0948, \u0907\u0938\u0932\u093f\u090f \u092e\u0948\u0902 \u0938\u091f\u0940\u0915 \u0909\u0924\u094d\u0924\u0930 \u0928\u0939\u0940\u0902 \u0926\u0947 \u0938\u0915\u0924\u093e\u0964"
        if normalized_language == "telugu":
            return "\u0c32\u0c4b\u0c15\u0c32\u0c4d LLM \u0c06\u0c2b\u0c4d\u0c32\u0c48\u0c28\u0c4d\u0c32\u0c4b \u0c09\u0c02\u0c26\u0c3f, \u0c15\u0c3e\u0c2c\u0c1f\u0c4d\u0c1f\u0c3f \u0c28\u0c47\u0c28\u0c41 \u0c16\u0c1a\u0c4d\u0c1a\u0c3f\u0c24\u0c2e\u0c48\u0c28 \u0c38\u0c2e\u0c3e\u0c27\u0c3e\u0c28\u0c02 \u0c07\u0c35\u0c4d\u0c35\u0c32\u0c47\u0c28\u0c41."
        return "Local LLM is offline, so I cannot give an accurate answer."

    def _wrong_language_answer(self, language: str) -> str:
        normalized_language = self._normalize_language(language)
        if normalized_language == "hindi":
            return "\u092e\u0949\u0921\u0932 \u0928\u0947 \u0939\u093f\u0902\u0926\u0940 \u092e\u0947\u0902 \u0909\u0924\u094d\u0924\u0930 \u0928\u0939\u0940\u0902 \u0926\u093f\u092f\u093e, \u0907\u0938\u0932\u093f\u090f \u092e\u0948\u0902 \u0907\u0938\u0947 \u0938\u091f\u0940\u0915 \u0928\u0939\u0940\u0902 \u092e\u093e\u0928 \u0938\u0915\u0924\u093e\u0964"
        if normalized_language == "telugu":
            return "\u0c2e\u0c4b\u0c21\u0c32\u0c4d \u0c24\u0c46\u0c32\u0c41\u0c17\u0c41\u0c32\u0c4b \u0c38\u0c2e\u0c3e\u0c27\u0c3e\u0c28\u0c02 \u0c07\u0c35\u0c4d\u0c35\u0c32\u0c47\u0c26\u0c41, \u0c15\u0c3e\u0c2c\u0c1f\u0c4d\u0c1f\u0c3f \u0c26\u0c40\u0c28\u0c3f\u0c28\u0c3f \u0c16\u0c1a\u0c4d\u0c1a\u0c3f\u0c24\u0c2e\u0c48\u0c28\u0c26\u0c3f\u0c17\u0c3e \u0c1a\u0c46\u0c2a\u0c4d\u0c2a\u0c32\u0c47\u0c28\u0c41."
        return "The model did not answer in the selected language."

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
                f"Language rule: {self._prompt_language(language)}.\n"
                "Answer only if the context clearly supports it. "
                "If the context does not clearly contain the answer, say you cannot find it in the document. "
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
                answer = self._offline_answer(language)
            elif not self._uses_selected_language(answer, language):
                answer = self._wrong_language_answer(language)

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
