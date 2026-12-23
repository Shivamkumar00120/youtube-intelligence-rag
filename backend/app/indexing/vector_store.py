import shutil
import uuid
from pathlib import Path

from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document

from backend.app.indexing.embeddings import EmbeddingService


class FAISSVectorStore:
    """
    Create, append, save, load and search FAISS indexes.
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
            raise ValueError(
                "No documents provided for indexing."
            )

        vector_db = FAISS.from_documents(
            documents=documents,
            embedding=self.embeddings
        )

        self.save_index(vector_db, index_name)

        return vector_db

    def add_documents(
        self,
        documents: list[Document],
        index_name: str
    ) -> FAISS:
        """
        Append documents to an existing FAISS index.
        Create a new index if it does not exist.
        """

        if not documents:
            raise ValueError(
                "No documents provided for indexing."
            )

        index_path = self.store_directory / index_name

        if index_path.exists():

            vector_db = self.load_index(index_name)

            vector_db.add_documents(
                documents=documents
            )

            self.save_index(
                vector_db,
                index_name
            )

            return vector_db

        return self.create_index(
            documents=documents,
            index_name=index_name
        )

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


    def rebuild_index(
        self,
        documents: list[Document],
        index_name: str
    ) -> FAISS:
        """
        Rebuild an index from scratch using the supplied documents.
        Replaces the old index only after the new index is saved.
        """

        if not documents:
            raise ValueError(
                "No documents provided for rebuilding the index."
            )

        index_path = self.store_directory / index_name

        temporary_path = (
            self.store_directory /
            f"{index_name}_temp_{uuid.uuid4().hex}"
        )

        backup_path = (
            self.store_directory /
            f"{index_name}_backup_{uuid.uuid4().hex}"
        )

        vector_db = FAISS.from_documents(
            documents=documents,
            embedding=self.embeddings
        )

        try:
            # Save the new index separately first.
            vector_db.save_local(str(temporary_path))

            # Preserve the old index until the new one is ready.
            if index_path.exists():
                index_path.rename(backup_path)

            try:
                temporary_path.rename(index_path)

            except Exception:
                # Restore the previous index if replacement fails.
                if backup_path.exists() and not index_path.exists():
                    backup_path.rename(index_path)
                raise

            # Remove the old index after successful replacement.
            if backup_path.exists():
                shutil.rmtree(backup_path)

        finally:
            if temporary_path.exists():
                shutil.rmtree(
                    temporary_path,
                    ignore_errors=True
                )

        return vector_db

    def delete_index(self, index_name: str) -> None:
        """
        Delete a knowledge-base FAISS index directory.
        """

        index_path = self.store_directory / index_name

        if index_path.exists():
            shutil.rmtree(index_path)

