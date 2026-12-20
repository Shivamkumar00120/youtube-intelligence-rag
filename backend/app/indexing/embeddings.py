
from langchain_huggingface import HuggingFaceEmbeddings

from backend.app.core.config import settings


class EmbeddingService:
    """
    Generate local embeddings using Sentence Transformers.
    """

    def __init__(self):

        self.model = HuggingFaceEmbeddings(
            model_name=settings.embedding_model,

            model_kwargs={
                "device": "cpu"
            },

            encode_kwargs={
                "normalize_embeddings": True,
                "batch_size": 32
            }
        )

    def get_embeddings(self):

        return self.model

    def embed_query(self, text: str):

        return self.model.embed_query(text)

    def embed_documents(self, texts: list[str]):

        return self.model.embed_documents(texts)
