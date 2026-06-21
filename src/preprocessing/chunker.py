from langchain_text_splitters import RecursiveCharacterTextSplitter
from src.ingestion.schemas import Document

class DocumentChunker:
    def __init__(self, chunk_size: int = 800, chunk_overlap: int = 150):
        self.splitter = RecursiveCharacterTextSplitter(chunk_size= chunk_size, chunk_overlap=chunk_overlap)


    def chunk_documents(self, documents: list[Document]) -> list[Document]:
        chunked_documents = []

        for document in documents:
            chunks = self.splitter.split_text(document.page_content)

            for chunk_index, chunk in enumerate(chunks):
                metadata = document.metadata.copy()

                metadata['chunk_id'] = chunk_index

                chunked_documents.append(Document(page_content=chunk, metadata=metadata))

        return chunked_documents