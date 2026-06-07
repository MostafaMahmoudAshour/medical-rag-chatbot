from src.embeddings.embedding_service import EmbeddingService

def main():
    service = EmbeddingService()
    vector = service.embed_text("Symptos of diabetes include thirst.")

    print(f"Vector length: {len(vector)}")
    print(vector[:10])

if __name__ == "__main__":
    main()