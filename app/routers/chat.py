from src.embeddings.embedding_service import EmbeddingService
from src.vectorstore.qdrant_service import QdrantService
from src.retrieval.retriever import Retriever
from src.rag.rag_pipeline import MedicalRagPipeline

from app.schemas.chat import ChatRequest, ChatResponse
from fastapi import APIRouter

embedding_service = EmbeddingService()

qdrant_service = QdrantService()

retriever = Retriever(
    embedding_service=embedding_service,
    vector_store=qdrant_service
)

rag_pipeline = MedicalRagPipeline(
    retriever=retriever
)

router = APIRouter()

@router.post("/ask", response_model=ChatResponse)
def ask_question(request: ChatRequest):
    response = rag_pipeline.ask(request.question)
    return response