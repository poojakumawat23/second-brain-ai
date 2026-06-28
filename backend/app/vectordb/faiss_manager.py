import logging
import numpy as np

logger = logging.getLogger(__name__)

class FAISSManager:
    """
    Local vector store for semantic search.
    Uses FAISS if available; falls back to pure NumPy cosine/L2 distance search otherwise.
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
            logger.warning(f"Could not initialize FAISS: {e}. Falling back to NumPy-based lookup.")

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
            query_vector_reshaped = np.array([query_vector])
            distances, indices = self.index.search(query_vector_reshaped, top_k)
            
            results = []
            for index in indices[0]:
                if 0 <= index < len(self.chunks):
                    results.append(self.chunks[index])
            return results
        else:
            # Fallback distance search using NumPy L2 distance
            scores = []
            for idx, emb in enumerate(self.embeddings):
                emb_vector = np.array(emb).astype("float32")
                dist = np.linalg.norm(emb_vector - query_vector)
                scores.append((dist, idx))
                
            # Sort by distance ascending (closer matches first)
            scores.sort(key=lambda x: x[0])
            return [self.chunks[idx] for dist, idx in scores[:top_k]]