from src.ingestion.pdf_loader import PDFLoader
from src.preprocessing.cleaner import TextCleaner
from src.preprocessing.chunker import DocumentChunker
from src.embeddings.embedding_service import EmbeddingService
from src.vectorstore.qdrant_service import QdrantService


class DocumentProcessor:

    def __init__(self):

        self.chunker = DocumentChunker()

        self.embedding_service = EmbeddingService()

        self.qdrant_service = QdrantService()

        self.qdrant_service.create_collection()

        self.all_chunks = []

    def process_pdf( self, pdf_path: str):
        # l. load pages
        loader = PDFLoader(pdf_path)
        documents = loader.load()

        # 2. Clean Text
        for doc in documents:
            doc.page_content = TextCleaner.clean(doc.page_content)

        # 3. Chunk documents
        chunks = self.chunker.chunk_documents(documents)
        self.all_chunks.extend(chunks)

        # 4. Create Embeddings
        embeddings = self.embedding_service.embed_texts([chunk.page_content for chunk in chunks])

        # store in qdrant
        self.qdrant_service.insert_documents(chunks, embeddings)

        # show some statistics
        return {
            "pages": len(documents),
            "chunks": len(chunks)
        }