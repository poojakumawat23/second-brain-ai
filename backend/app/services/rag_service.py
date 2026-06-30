import logging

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

    def answer_question(self, question: str, document_id: int | None = None) -> dict:
        """
        Searches documents semantically and queries LLM for a retrieved response.
        """
        try:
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
                scope = "current document" if document_id is not None else "uploaded document"
                return {
                    "answer": f"No relevant document passages were found in the {scope}.",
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
                "Give a short, accurate answer with the direct solution first. "
                "Use 1 to 3 short sentences. Avoid extra explanation unless it is needed for correctness.\n\n"
                "=== Context Passages ===\n"
                f"{context_str}\n\n"
                "=== Question ===\n"
                f"{question}\n\n"
                "=== Answer ==="
            )

            answer = self.llm.generate(prompt)
            if not answer:
                answer = (
                    "[Local LLM is Offline] Here is the most relevant matching "
                    "information found in your uploaded document:\n\n"
                    + "\n\n".join(
                        [
                            f"{item['source']}:\n{item['content']}"
                            for item in retrieved[:3]
                        ]
                    )
                )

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
