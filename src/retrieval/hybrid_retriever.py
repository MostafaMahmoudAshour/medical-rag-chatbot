from src.retrieval.bm25_retriever import BM25Retriever

class HybridRetriever:
    def __init__(self, vector_retriever, document_store):
        self.vector_retriever = vector_retriever
        self.bm25 = BM25Retriever(document_store)

    def retrieve(self, query, top_k=5):
        vector_results = (self.vector_retriever.retrieve(query, top_k))
        bm25_results = self.bm25.search(query, top_k)
        combined = vector_results + bm25_results

        return combined
    
    def deduplicate(results):
        seen = set()
        unique = []

        for r in results:
            key = (
                r.payload["source"],
                r.payload["page"]
            )

            if key not in seen:
                seen.add(key)
                unique.append(r)

        return unique