from src.ingestion.pdf_loader import PDFLoader
from src.preprocessing.cleaner import TextCleaner
from src.preprocessing.chunker import DocumentChunker

from src.embeddings.embedding_service import EmbeddingService
from src.vectorstore.qdrant_service import QdrantService


def main():

    loader = PDFLoader(
        "data/raw_pdfs/Medical_book.pdf"
    )

    documents = loader.load()

    for doc in documents:
        doc.page_content = TextCleaner.clean(
            doc.page_content
        )

    chunker = DocumentChunker()

    chunks = chunker.chunk_documents(
        documents
    )

    embedding_service = EmbeddingService()

    embeddings = embedding_service.embed_texts(
        [c.page_content for c in chunks]
    )

    qdrant = QdrantService()

    qdrant.create_collection()

    qdrant.insert_documents(
        chunks,
        embeddings
    )

    query = "What are symptoms of diabetes?"

    query_vector = embedding_service.embed_text(
        query
    )

    results = qdrant.search(
        query_vector
    )

    for result in results:

        print("=" * 80)

        print(
            result.payload["text"][:500]
        )
    
    print(f"Stored vectors: {qdrant.count_documents()}")

if __name__ == "__main__":
    main()