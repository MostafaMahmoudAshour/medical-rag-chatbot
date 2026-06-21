from src.ingestion.pdf_loader import PDFLoader
from src.preprocessing.cleaner import TextCleaner
from src.preprocessing.chunker import DocumentChunker
from src.embeddings.embedding_service import EmbeddingService
from src.vectorstore.qdrant_service import QdrantService
from src.retrieval.retriever import Retriever
from src.rag.rag_pipeline import MedicalRagPipeline

def main():
    print("Loading services...")

    embedding_service = EmbeddingService()
    qdrant_service = QdrantService()
    qdrant_service.create_collection()

    if qdrant_service.count_documents() == 0:
        loader = PDFLoader("data/raw_pdfs/Medical_book.pdf")
        documents = loader.load()

        for doc in documents:
            doc.page_content = TextCleaner.clean(doc.page_content)

        chunker = DocumentChunker()
        chunks = chunker.chunk_documents(documents)

        embeddings = embedding_service.embed_texts(
            [chunk.page_content for chunk in chunks]
        )

        qdrant_service.insert_documents(chunks, embeddings)

    retriever = Retriever(embedding_service=embedding_service, vector_store=qdrant_service)
    rag_pipeline = MedicalRagPipeline(retriever=retriever)

    print("System is ready.")

    while True:
        question = input("\nAsk a medical question (or 'exit'): ")

        if question.lower() == "exit":
            break

        response = rag_pipeline.ask(question)

        print("\n" + "=" * 60)

        print("ANSWER:\n")
        print(response['answer'])

        print("\nSOURCES:\n")
        for source in response['sources']:
            print(f"source: {source['source']}, page: {source['page']}")

        print("=" * 60)

if __name__ == "__main__":
    main()