from src.ingestion.pdf_loader import PDFLoader
from src.preprocessing.cleaner import TextCleaner
from src.preprocessing.chunker import DocumentChunker

def main():
    loader = PDFLoader("data/raw_pdfs/Medical_book.pdf")

    documents = loader.load()

    for doc in documents:
        doc.page_content = TextCleaner.clean(doc.page_content)

    chunker = DocumentChunker()
    chunks = chunker.chunk_documents(documents)

    print(f"Pages: {len(documents)}")
    print(f"Chunks: {len(chunks)}")

    print("\nFirst chunk Metadata:")
    print(chunks[6].metadata)

    print("\nFirst chunk Text:")
    print(chunks[6].page_content[:500])


if __name__ == "__main__":
    main()