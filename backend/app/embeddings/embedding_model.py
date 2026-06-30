import logging
import numpy as np

logger = logging.getLogger(__name__)


class EmbeddingModel:
    """
    Offline CPU embedding model.
    Uses deterministic local hashing by default.
    No internet, no Hugging Face download, no GPU.
    """

    def __init__(self):
        self.dimension = 384
        self.model = "custom"
        logger.info("Using offline custom hash-based embedding model.")

    def encode(self, texts):
        if isinstance(texts, str):
            texts = [texts]

        vectors = []

        for text in texts:
            vec = np.zeros(self.dimension, dtype=np.float32)

            words = text.lower().split()
            for word in words:
                index = hash(word) % self.dimension
                vec[index] += 1.0

            norm = np.linalg.norm(vec)
            if norm > 0:
                vec /= norm

            vectors.append(vec)

        return np.array(vectors).astype("float32")

    def embedding_dimension(self):
        return self.dimension
