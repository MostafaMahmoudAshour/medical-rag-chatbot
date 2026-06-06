from src.ingestion.pdf_loader import PDFLoader


def main():
    pdf_path = "data/raw_pdfs/Medical_book.pdf"

    loader = PDFLoader(pdf_path)

    documents = loader.load()

    print("=" * 50)
    print(f"Total pages loaded: {len(documents)}")
    print("=" * 50)

    first_doc = documents[4]

    print("\nMetadata:")
    print(first_doc.metadata)

    print("\nFirst 500 characters:")
    print(first_doc.page_content[:500])


if __name__ == "__main__":
    main()