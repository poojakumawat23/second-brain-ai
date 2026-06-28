from sklearn.feature_extraction.text import HashingVectorizer


class EmbeddingModel:
    """
    Lightweight offline CPU embedding model using HashingVectorizer.
    No internet or external API required.
    """

    def __init__(self):
        self.dimension = 384
        self.model = HashingVectorizer(
            n_features=self.dimension,
            alternate_sign=False,
            norm="l2"
        )

    def encode(self, texts):
        if isinstance(texts, str):
            texts = [texts]

        vectors = self.model.transform(texts)
        return vectors.toarray()

    def embedding_dimension(self):
        return self.dimension