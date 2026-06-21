from sentence_transformers import SentenceTransformer
from src.utils.model_registry import embedding_model


class EmbeddingService:

    def __init__(self):
        self.model = embedding_model

    def embed_text(self, text: str):

        return self.model.encode(text).tolist()

    def embed_texts(self, texts: list[str]):

        return self.model.encode(texts).tolist()