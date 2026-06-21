from qdrant_client import QdrantClient
from qdrant_client.models import Distance
from qdrant_client.models import VectorParams
from qdrant_client.models import PointStruct
import uuid

class QdrantService:
    def __init__(self, collection_name: str = "medical_documents"):
        self.collection_name = collection_name
        self.client = QdrantClient(host="localhost", port=6333)

    def create_collection(self, vector_size: int = 384):
        collections = self.client.get_collections()

        existing = [c.name for c in collections.collections]

        if self.collection_name not in existing:
            self.client.create_collection(
                collection_name = self.collection_name,
                vectors_config=VectorParams(size = vector_size, distance=Distance.COSINE)
            )

    def insert_documents(self, documents, embeddings):

        print(f"Documents: {len(documents)}")
        print(f"Embeddings: {len(embeddings)}")
        self.create_collection()
        points = []

        for doc, vector in zip(documents, embeddings):

            points.append(
                PointStruct(
                    id=str(uuid.uuid4()),
                    vector=vector,
                    payload={
                        "text": doc.page_content,
                        "source": doc.metadata["source"],
                        "document_id": doc.metadata["document_id"],
                        "page": doc.metadata["page"]
                    }
                )
            )

        print(f"Points built: {len(points)}")

        print("Starting upsert...")

        BATCH_SIZE = 100

        for i in range(0, len(points), BATCH_SIZE):

            batch = points[i:i+BATCH_SIZE]

            print(
                f"Inserting batch {i//BATCH_SIZE + 1}"
            )

            self.client.upsert(
                collection_name=self.collection_name,
                points=batch
            )

        print("Upsert finished")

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
    
    def delete_document(self, document_id: str):
        self.client.delete(
            collection_name=self.collection_name,
            points_selector={
                "filter": {
                    "must": [
                        {
                            "key": "document_id",
                            "match": {
                                "value": document_id
                            }
                        }
                    ]
                }
            }
        )


    def list_documents(self):

        points = self.client.scroll(
            collection_name=self.collection_name,
            limit=1000,
            with_payload=True
        )[0]

        docs = {}

        for p in points:

            doc_id = p.payload.get("document_id")

            if doc_id:

                docs[doc_id] = docs.get(doc_id, 0) + 1

        return [
            {
                "document_id": k,
                "chunks": v
            }
            for k, v in docs.items()
        ]
