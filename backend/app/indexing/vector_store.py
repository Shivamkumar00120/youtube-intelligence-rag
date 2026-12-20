
from pathlib import Path

from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document

from backend.app.indexing.embeddings import EmbeddingService


class FAISSVectorStore:
    """
    Create, save, load and search FAISS indexes.
    """

    def __init__(self):

        self.embedding_service = EmbeddingService()
        self.embeddings = self.embedding_service.get_embeddings()

        project_root = Path(__file__).resolve().parents[3]

        self.store_directory = (
            project_root / "data" / "vector_store"
        )

        self.store_directory.mkdir(
            parents=True,
            exist_ok=True
        )

    def create_index(
        self,
        documents: list[Document],
        index_name: str
    ) -> FAISS:

        if not documents:
            raise ValueError("No documents provided for indexing.")

        vector_db = FAISS.from_documents(
            documents=documents,
            embedding=self.embeddings
        )

        self.save_index(vector_db, index_name)

        return vector_db

    def save_index(
        self,
        vector_db: FAISS,
        index_name: str
    ) -> str:

        index_path = self.store_directory / index_name

        index_path.mkdir(
            parents=True,
            exist_ok=True
        )

        vector_db.save_local(str(index_path))

        return str(index_path)

    def load_index(self, index_name: str) -> FAISS:

        index_path = self.store_directory / index_name

        if not index_path.exists():
            raise FileNotFoundError(
                f"FAISS index not found: {index_path}"
            )

        return FAISS.load_local(
            str(index_path),
            embeddings=self.embeddings,
            allow_dangerous_deserialization=True
        )

    def similarity_search(
        self,
        vector_db: FAISS,
        query: str,
        k: int = 4
    ) -> list[Document]:

        if k <= 0:
            raise ValueError("k must be positive.")

        return vector_db.similarity_search(
            query=query,
            k=k
        )
