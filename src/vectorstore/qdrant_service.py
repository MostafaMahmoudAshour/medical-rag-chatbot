from qdrant_client import QdrantClient
from qdrant_client.models import Distance
from qdrant_client.models import VectorParams
from qdrant_client.models import PointStruct
import uuid

class QdrantService:
    def __init__(self, collection_name: str = "medical_documents"):
        self.collection_name = collection_name
        self.client = QdrantClient(path="data/qdrant_db")

    def create_collection(self, vector_size: int = 384):
        collections = self.client.get_collections()

        existing = [c.name for c in collections.collections]

        if self.collection_name not in existing:
            self.client.create_collection(
                collection_name = self.collection_name,
                vectors_config=VectorParams(size = vector_size, distance=Distance.COSINE)
            )

    def insert_documents(self, documents, embeddings):
        points = []
        
        for idx, (doc, vector) in enumerate(zip(documents, embeddings)):
            points.append(
                PointStruct(id=str(uuid.uuid4()), vector=vector, payload={"text": doc.page_content, **doc.metadata})
            )
        
        self.client.upsert(collection_name=self.collection_name, points=points)

    def search(self,query_vector,limit=5):
        results = self.client.query_points(
            collection_name=self.collection_name,
            query=query_vector,
            limit=limit,
            with_payload=True
        )

        return results.points
    
    def count_documents(self):
        count = self.client.count(
            collection_name=self.collection_name,
            exact=True
        )

        return count.count