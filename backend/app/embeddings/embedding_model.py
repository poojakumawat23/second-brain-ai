import logging
import numpy as np

logger = logging.getLogger(__name__)

class EmbeddingModel:
    """
    Hybrid offline CPU embedding model.
    Attempts to use sentence-transformers (all-MiniLM-L6-v2) for semantic retrieval.
    Falls back to sklearn HashingVectorizer or a custom numpy hash-based vectorizer if needed.
    """

    def __init__(self):
        self.dimension = 384
        self.model = None
        
        try:
            from sentence_transformers import SentenceTransformer
            # Load model locally
            self.model = SentenceTransformer('all-MiniLM-L6-v2')
            logger.info("Sentence-Transformers model (all-MiniLM-L6-v2) loaded successfully.")
        except Exception as e:
            logger.warning(f"Could not load sentence-transformers: {e}. Falling back to HashingVectorizer.")
            try:
                from sklearn.feature_extraction.text import HashingVectorizer
                self.model = HashingVectorizer(
                    n_features=self.dimension,
                    alternate_sign=False,
                    norm="l2"
                )
                logger.info("sklearn HashingVectorizer initialized as fallback.")
            except Exception:
                logger.warning("sklearn not found. Using a custom deterministic hashing vectorizer.")
                self.model = "custom"

    def encode(self, texts):
        if isinstance(texts, str):
            texts = [texts]

        if self.model is None:
            # Random fallback
            return np.random.randn(len(texts), self.dimension).astype("float32")

        if isinstance(self.model, str) and self.model == "custom":
            # Deterministic word-hashing embedding
            vectors = []
            for text in texts:
                vec = np.zeros(self.dimension, dtype=np.float32)
                words = text.lower().split()
                for w in words:
                    h = hash(w) % self.dimension
                    vec[h] += 1.0
                norm = np.linalg.norm(vec)
                if norm > 0:
                    vec /= norm
                vectors.append(vec)
            return np.array(vectors).astype("float32")

        if hasattr(self.model, "encode"):
            # sentence-transformers
            return self.model.encode(texts, convert_to_numpy=True).astype("float32")
        else:
            # sklearn HashingVectorizer
            vectors = self.model.transform(texts)
            return vectors.toarray().astype("float32")

    def embedding_dimension(self):
        return self.dimension