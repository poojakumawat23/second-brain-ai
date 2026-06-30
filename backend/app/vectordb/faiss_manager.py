import logging
import numpy as np

logger = logging.getLogger(__name__)


class FAISSManager:
    """
    Local vector store for semantic search.
    Uses FAISS if available; falls back to pure NumPy L2 search.
    """

    def __init__(self, dimension: int = 384):
        self.dimension = dimension
        self.chunks = []
        self.embeddings = []
        self.index = None

        try:
            import faiss

            self.index = faiss.IndexFlatL2(dimension)
            logger.info("FAISS IndexFlatL2 initialized successfully.")
        except Exception as e:
            logger.warning(
                f"Could not initialize FAISS: {e}. Falling back to NumPy search."
            )

    def clear(self):
        """
        Clear all vectors from memory.
        Called whenever a new document is uploaded.
        """

        self.chunks = []
        self.embeddings = []

        if self.index is not None:
            import faiss

            self.index = faiss.IndexFlatL2(self.dimension)

        logger.info("Vector store cleared.")

    def add_chunks(self, chunks, embeddings):
        vectors = np.array(embeddings).astype("float32")

        if self.index is not None:
            self.index.add(vectors)
        else:
            self.embeddings.extend(vectors.tolist())

        self.chunks.extend(chunks)

    def search(self, query_embedding, top_k: int = 3):
        if not self.chunks:
            return []

        query_vector = np.array(query_embedding).astype("float32")

        if self.index is not None:
            query_vector = np.array([query_vector])

            distances, indices = self.index.search(query_vector, top_k)

            results = []

            for idx in indices[0]:
                if 0 <= idx < len(self.chunks):
                    results.append(self.chunks[idx])

            return results

        scores = []

        for idx, emb in enumerate(self.embeddings):
            emb = np.array(emb).astype("float32")
            distance = np.linalg.norm(emb - query_vector)
            scores.append((distance, idx))

        scores.sort(key=lambda x: x[0])

        return [self.chunks[idx] for _, idx in scores[:top_k]]
