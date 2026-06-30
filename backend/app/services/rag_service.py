import logging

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
    historical uploads.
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
                }
                for chunk in chunks
            ]

            self.vector_store.add_chunks(metadata, embeddings)

            logger.info(
                f"{len(chunks)} chunks indexed successfully for {filename}"
            )

        except Exception as e:
            logger.exception(e)

    def answer_question(self, question: str):

        try:

            query_embedding = self.embedding_model.encode(question)[0]

            retrieved = self.vector_store.search(
                query_embedding,
                top_k=5,
            )

            if not retrieved:
                return {
                    "answer": "No relevant information was found in the uploaded document.",
                    "sources": [],
                }

            context = "\n\n".join(
                [
                    f"Document: {item['source']}\n{item['content']}"
                    for item in retrieved
                ]
            )

            prompt = f"""
You are Second Brain AI.

Answer ONLY using the uploaded document.

If the answer is not present in the document,
reply:

"I couldn't find this information in the uploaded document."

Context:

{context}

Question:

{question}

Answer:
"""

            answer = self.llm.generate(prompt)

            if not answer:

                answer = retrieved[0]["content"]

            return {
                "answer": answer,
                "sources": list(
                    {
                        item["source"]
                        for item in retrieved
                    }
                ),
            }

        except Exception as e:

            logger.exception(e)

            return {
                "answer": str(e),
                "sources": [],
            }


rag_service = RAGService()