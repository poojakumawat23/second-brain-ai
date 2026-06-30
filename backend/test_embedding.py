from app.embeddings.embedding_model import EmbeddingModel


def main():
    model = EmbeddingModel()

    texts = [
        "Artificial Intelligence",
        "Machine Learning",
        "Second Brain AI is an offline knowledge assistant.",
    ]

    embeddings = model.encode(texts)

    print("Embedding Shape:", embeddings.shape)
    print("Embedding Dimension:", model.embedding_dimension())


if __name__ == "__main__":
    main()
