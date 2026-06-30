from app.embeddings.embedding_model import EmbeddingModel
from app.vectordb.faiss_manager import FAISSManager

model = EmbeddingModel()

chunks = [
    "Artificial Intelligence is used to build smart systems.",
    "Machine Learning helps computers learn from data.",
    "Python is a programming language.",
]

embeddings = model.encode(chunks)

vector_store = FAISSManager(dimension=model.embedding_dimension())
vector_store.add_chunks(chunks, embeddings)

query = "What is AI?"
query_embedding = model.encode(query)[0]

results = vector_store.search(query_embedding)

print("Search Results:")
for result in results:
    print("-", result)
