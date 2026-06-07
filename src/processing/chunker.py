from langchain_text_splitters import RecursiveCharacterTextSplitter
from src.ingestion.schemas import Document

class DocumentChunker:
    def __init__(self, chunk_size: int = 1000, chunk_overlap: int = 250):
        self.splitter = RecursiveCharacterTextSplitter.from_tiktoken_encoder(encoding_name="gpt2", chunk_size= chunk_size, chunk_overlap=chunk_overlap)


    def chunk_document(self, documents: list[Document]) -> list[Document]:
        chunked_documents = []

        for document in documents:
            chunks = self.splitter.split_text(document.page_content)

            for chunk_index, chunk in enumerate(chunks):
                metadata = document.metadata.copy()

                metadata['chunk_id'] = chunk_index

                chunked_documents.append(Document(page_content=chunk, metadata=metadata))

        return chunked_documents