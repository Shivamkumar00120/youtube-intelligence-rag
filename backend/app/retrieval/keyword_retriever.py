
from langchain_core.documents import Document
from langchain_community.retrievers import BM25Retriever


class KeywordRetriever:

    def __init__(
        self,
        documents: list[Document],
        k: int = 5
    ):
        if not documents:
            raise ValueError("BM25 requires transcript documents.")

        self.retriever = BM25Retriever.from_documents(
            documents,
            k=k
        )

    def retrieve(self, query: str) -> list[Document]:
        return self.retriever.invoke(query)
