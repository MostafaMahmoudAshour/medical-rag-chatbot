from fastapi import APIRouter
from src.vectorstore.qdrant_service import QdrantService

router = APIRouter()
qdrant = QdrantService()

@router.get("/")
def get_documents():
    return qdrant.list_documents()

@router.delete("/{document_id}")
def delete_document(document_id: str):
    qdrant.delete_document(document_id)

    return {"message": f"{document_id} deleted successfully"}