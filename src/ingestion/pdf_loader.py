from pathlib import Path
import fitz # PyMuPdf
from src.ingestion.schemas import Document

class PDFLoader:
    """
    Loads a PDF and converts each page into a Document object.
    """

    def __init__(self, pdf_path: str):
        self.pdf_path = Path(pdf_path)

    def load(self) -> list[Document]:

        if not self.pdf_path.exists():
            raise FileNotFoundError(
                f"PDF file not found: {self.pdf_path}"
            )

        documents = []

        pdf = fitz.open(self.pdf_path)

        try:
            for page_number in range(len(pdf)):
                page = pdf[page_number]

                page_text = page.get_text().strip()

                if not page_text:
                    continue

                document = Document(
                    page_content=page_text,
                    metadata={
                        "source": self.pdf_path.name,
                        "page": page_number + 1,
                        "document_id": self.pdf_path.stem
                    }
                )

                documents.append(document)

        finally:
            pdf.close()

        return documents
    