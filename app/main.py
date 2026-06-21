from fastapi import FastAPI

from app.routers.chat import router as chat_router
from app.routers.upload import router as upload_router
from app.routers.documents import router as documents_router

from src.vectorstore.qdrant_service import QdrantService

app = FastAPI(title="Medical RAG Chatbot")

app.include_router(chat_router, prefix="/chat", tags=["Chat"])
app.include_router(upload_router, prefix="/documents", tags=["Documents"])
app.include_router(documents_router, prefix="/documents", tags=["Documents"])


@app.on_event("startup")
def startup():

    qdrant = QdrantService()

    qdrant.create_collection()

    print("Qdrant collection ready")

@app.get("/health")
def health_check():
    return {"status": "healthy"}
