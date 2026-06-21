from src.embeddings.embedding_service import EmbeddingService
from src.vectorstore.qdrant_service import QdrantService


class Retriever:

    def __init__(self, embedding_service: EmbeddingService, vector_store: QdrantService):
        self.embedding_service = embedding_service
        self.vector_store = vector_store

    def retrieve(self, query: str, top_k: int = 5):
        query_vector = self.embedding_service.embed_text(query)

        results = self.vector_store.search(query_vector, limit=top_k)

        return results
    
    def build_context(self, results):
        contexts = []

        for result in results:
            source = result.payload.get("source", "unknown source")
            page = result.payload.get("page", "unknown page")
            text = result.payload.get("text", "")
            contexts.append(
                f"Source: {source} | Page: {page}\n{text}"
            )

        return "\n\n".join(contexts)