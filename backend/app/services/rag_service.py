import logging
from app.embeddings.embedding_model import EmbeddingModel
from app.vectordb.faiss_manager import FAISSManager
from app.llm.local_llm import LocalLLM
from app.database.sqlite import get_connection

logger = logging.getLogger(__name__)

class RAGService:
    """
    RAG service linking Document DB storage, Embeddings, FAISS indexing, and local LLM.
    """

    def __init__(self):
        self.embedding_model = EmbeddingModel()
        self.vector_store = FAISSManager(dimension=self.embedding_model.embedding_dimension())
        self.llm = LocalLLM()
        self.initialized = False

    def init_index_from_db(self):
        """
        Retrieves all text chunks stored in SQLite and indexes them into the vector database on startup.
        """
        if self.initialized:
            return
        
        try:
            logger.info("Initializing FAISS vector store from SQLite database...")
            conn = get_connection()
            cursor = conn.cursor()
            
            # Fetch all chunks joined with document filenames to maintain context
            cursor.execute("""
                SELECT chunks.content, documents.filename 
                FROM chunks 
                JOIN documents ON chunks.document_id = documents.id
            """)
            rows = cursor.fetchall()
            conn.close()

            if rows:
                chunks_data = []
                texts_to_embed = []
                for content, filename in rows:
                    chunks_data.append({"content": content, "source": filename})
                    texts_to_embed.append(content)
                
                logger.info(f"Generating embeddings for {len(chunks_data)} chunks from SQLite...")
                embeddings = self.embedding_model.encode(texts_to_embed)
                self.vector_store.add_chunks(chunks_data, embeddings)
                logger.info("Semantic index populated successfully.")
            else:
                logger.info("SQLite database has no chunks to index yet.")
                
            self.initialized = True
        except Exception as e:
            logger.error(f"Failed to populate FAISS index from DB: {e}")

    def add_document_chunks(self, document_id: int, filename: str, chunks: list[str]):
        """
        Adds newly uploaded document chunks into the active vector index.
        """
        if not chunks:
            return
        
        try:
            if not self.initialized:
                self.init_index_from_db()

            logger.info(f"Adding new document chunks for {filename} to index...")
            embeddings = self.embedding_model.encode(chunks)
            chunk_metadata = [{"content": chunk, "source": filename} for chunk in chunks]
            
            self.vector_store.add_chunks(chunk_metadata, embeddings)
            logger.info(f"Successfully added {len(chunks)} chunks for {filename} to vector store.")
        except Exception as e:
            logger.error(f"Error adding chunks to FAISS index: {e}")

    def answer_question(self, question: str) -> dict:
        """
        Searches documents semantically and queries LLM for a retrieved response.
        """
        if not self.initialized:
            self.init_index_from_db()

        try:
            # 1. Embed query
            query_embeddings = self.embedding_model.encode(question)
            query_embedding = query_embeddings[0]

            # 2. Retrieve top-k semantic matches (e.g., top 5)
            retrieved = self.vector_store.search(query_embedding, top_k=5)
            
            if not retrieved:
                return {
                    "answer": "No relevant document passages were found in your knowledge base. Please upload documents first.",
                    "sources": []
                }

            # 3. Format RAG prompt
            context_blocks = []
            sources = set()
            for item in retrieved:
                context_blocks.append(f"Document: {item['source']}\nPassage: {item['content']}")
                sources.add(item['source'])
            
            context_str = "\n\n".join(context_blocks)
            
            prompt = (
                f"You are Second Brain AI, a helpful personal knowledge assistant.\n"
                f"Use the following retrieved document passages to answer the user's question.\n"
                f"Be precise, clear, and direct. If you cannot find the answer in the context passages, "
                f"answer using your general knowledge but note that it wasn't directly found in the files.\n\n"
                f"=== Context Passages ===\n"
                f"{context_str}\n\n"
                f"=== Question ===\n"
                f"{question}\n\n"
                f"=== Answer ==="
            )

            # 4. Generate with local Ollama
            answer = self.llm.generate(prompt)

            # Fallback to local passage display if Ollama is not running/available
            if not answer:
                answer = (
                    "🤖 **[Local LLM is Offline]** Here is the most relevant matching information found in your uploaded documents:\n\n"
                    + "\n\n".join([f"📄 **{item['source']}**:\n> {item['content']}" for item in retrieved[:3]])
                )

            return {
                "answer": answer,
                "sources": list(sources)
            }
            
        except Exception as e:
            logger.error(f"Error answering question: {e}")
            return {
                "answer": f"An error occurred while answering your question: {str(e)}",
                "sources": []
            }

# Global instance
rag_service = RAGService()
