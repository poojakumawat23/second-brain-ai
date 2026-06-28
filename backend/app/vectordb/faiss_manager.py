import faiss
import numpy as np


class FAISSManager:
    """
    Local FAISS vector store for semantic search.
    """

    def __init__(self, dimension: int = 384):
        self.dimension = dimension
        self.index = faiss.IndexFlatL2(dimension)
        self.chunks = []

    def add_chunks(self, chunks, embeddings):
        vectors = np.array(embeddings).astype("float32")
        self.index.add(vectors)
        self.chunks.extend(chunks)

    def search(self, query_embedding, top_k: int = 3):
        query_vector = np.array([query_embedding]).astype("float32")
        distances, indices = self.index.search(query_vector, top_k)

        results = []

        for index in indices[0]:
            if 0 <= index < len(self.chunks):
                results.append(self.chunks[index])

        return results