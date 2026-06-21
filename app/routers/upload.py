from src.services.document_processor import DocumentProcessor

from fastapi import APIRouter
from fastapi import UploadFile
from fastapi import File
import os


processor = DocumentProcessor()

router = APIRouter()

@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    # save PDF
    SAVE_DIR = "data/raw_pdfs"
    os.makedirs(SAVE_DIR, exist_ok=True)

    file_path = os.path.join(SAVE_DIR, file.filename)

    with open(file_path, "wb") as f:
        content = await file.read()
        f.write(content)

    stats = processor.process_pdf(file_path)
    
    return {
        "message": "File processed successfully",
        "filename": file.filename,
        "pages": stats["pages"],
        "chunks": stats["chunks"]
    }



