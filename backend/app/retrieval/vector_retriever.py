
from langchain_core.documents import Document

from backend.app.indexing.vector_store import FAISSVectorStore


class VectorRetriever:

    def __init__(self, index_name: str):
        self.store = FAISSVectorStore()
        self.vector_db = self.store.load_index(index_name)

    def retrieve(
        self,
        query: str,
        k: int = 5,
        fetch_k: int = 15
    ) -> list[Document]:

        return self.vector_db.max_marginal_relevance_search(
            query,
            k=k,
            fetch_k=fetch_k,
            lambda_mult=0.65
        )
